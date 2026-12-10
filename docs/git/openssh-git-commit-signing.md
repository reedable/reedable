# Sign Git commits with post-quantum OpenSSH keys

Use an OpenSSH `mldsa44-ed25519` signing key to sign Git commits with a
hybrid ML-DSA-44 and Ed25519 signature. This guide covers per-repository
setup and verification on developer machines and in CI.

## Check the tools

Use Git 2.34 or later and OpenSSH 10.6 or later on the machines that sign
or verify commits. Check that your OpenSSH build lists the hybrid algorithm.
If multiple versions are installed, run these checks with the `ssh` binary
from the same installation as the `ssh-keygen` you intend Git to use.

```sh
git --version
ssh -V
ssh -Q sig | grep -x ssh-mldsa44-ed25519
```

OpenSSH 10.6 uses a new algorithm name. Generate a fresh key if you
previously used the experimental hybrid key type. [OpenSSH release notes](https://www.openssh.org/releasenotes.html) · [Git SSH signing documentation](https://git-scm.com/docs/git-config#Documentation/git-config.txt-gpgformat)

## Set up a signing key

Run the Git commands from the repository you want to configure. Choose a
passphrase when prompted, and choose an unused filename if the example key
path already exists.

```sh
mkdir -p -m 700 "$HOME/.ssh"
ssh-keygen -t mldsa44-ed25519 -f "$HOME/.ssh/id_git_mldsa44_ed25519"
git config --local gpg.format ssh
git config --local user.signingkey "$HOME/.ssh/id_git_mldsa44_ed25519"
git config --local commit.gpgsign true
```

If the default `ssh-keygen` is older, use the absolute path to the newer
binary in the key-generation command and set that same path in each
signing or verifying checkout.

```sh
git config --local gpg.ssh.program /absolute/path/to/ssh-keygen
```

Git now signs new commits by default in this repository. Keep the private
key in your signing account and share the file ending in `.pub` with verifiers.

## Configure verification

An allowed signers file maps identities to trusted public keys. For a local
test with your own key, substitute your signing identity for
`you@example.com`. Use a new filename if the example file already exists.

```sh
signers_file="$HOME/.ssh/git-mldsa-allowed-signers"
printf '%s %s\n' 'you@example.com' "$(cat "$HOME/.ssh/id_git_mldsa44_ed25519.pub")" > "$signers_file"
git config --local gpg.ssh.allowedSignersFile "$signers_file"
```

On another machine or in CI, obtain the approved public keys and their
identities from a trusted source. Configure the allowed signers file in the
verifying checkout with an absolute path. For CI that checks proposed changes,
provide the file from protected configuration so the changes under review
cannot edit the list of trusted signers. [Git allowed signers documentation](https://git-scm.com/docs/git-config#Documentation/git-config.txt-gpgsshallowedSignersFile)

After creating a signed commit, verify it with:

```sh
git verify-commit HEAD
```

To test the whole setup without adding a commit to your working repository,
repeat the Git configuration in a fresh scratch repository. Set a Git name
and email there if needed, then run:

```sh
git commit --allow-empty -S -m 'Verify OpenSSH commit signing'
git verify-commit HEAD
```
