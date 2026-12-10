# AI assistant provisioning — Git signing

> **NOTE:**
> Start in the AI assistant's shell (`su - alpha`, substituting the actual account name for `alpha`).

**Step 1:** Open [GitHub email settings](https://github.com/settings/emails) on the account receiving the key. Add the AI assistant's email and follow the verification link sent to that address.

**Step 2:** Export the public key.

In the command below, substitute:

- `AI_ASSISTANT_PRIMARY_FINGERPRINT`: the AI assistant's primary key fingerprint.

```
gpg --armor --export 'AI_ASSISTANT_PRIMARY_FINGERPRINT'
```

**Step 3:** Copy the output. Open [GitHub GPG keys](https://github.com/settings/keys), choose **New GPG key**, paste the public key, and click **Add GPG key**.

**Step 4:** Configure the Git identity.

In the command below, substitute:

- `Alpha`: the AI assistant's name.

```
git config --global user.name 'Alpha'
```

In the command below, substitute:

- `foo+alpha@example.com`: the AI assistant's verified GitHub email.

```
git config --global user.email 'foo+alpha@example.com'
```

**Step 5:** Configure Git signing.

```
gpg --list-secret-keys --with-subkey-fingerprint
git config --global gpg.format openpgp
```

In the command below, substitute:

- `SIGNING_SUBKEY_FINGERPRINT`: the AI assistant's signing subkey fingerprint (under `ssb`); keep the trailing `!`.

```
git config --global user.signingkey 'SIGNING_SUBKEY_FINGERPRINT!'
```

```
git config --global commit.gpgsign true
```

**Step 6:** Create and verify a signed test commit. Enter the passphrase when prompted.

**WARNING:** Any staged changes will be included in this commit.

```
git -C "$HOME/Development/xaga" worktree add -b develop "$HOME/Development/xaga/develop" main
cd "$HOME/Development/xaga/develop"
git commit --allow-empty -m 'Verify commit signing'
git verify-commit HEAD
```

**Step 7:** Push the commit to your development branch. Open the commit on GitHub and check that it shows **Verified**.

**Step 8:** Enable the shared Git hooks for this account. Use the linked
`reedable/main` checkout created during
[account provisioning](1__ai-assistant-provisioning--account.md).
Set the hook path to the absolute path to `git-hooks/` in that checkout.

```sh
git config --global core.hooksPath "$HOME/Development/reedable/main/git-hooks"
```

Run `git config --show-origin --get core.hooksPath` from a repository to check the
effective path. Existing repositories and future clones use the account setting
by default. A repository can override it through its own Git configuration.
Pull updates in the `reedable/main` worktree to update the hooks.

Before a push, the shared hook checks the signatures of commits you are
introducing to the destination. It uses your Git signature verification
settings. If the hook reports an unsigned commit, recreate that commit with a
valid signature and retry the push.
