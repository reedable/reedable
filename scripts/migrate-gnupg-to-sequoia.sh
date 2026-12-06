#!/usr/bin/env bash
# Bulk-import a GnuPG keyring into the active Sequoia stores.
set -euo pipefail

usage() {
    cat <<'EOF'
Usage: bash migrate-gnupg-to-sequoia.sh /absolute/path/to/report-directory

Uses your current GnuPG home, including GNUPGHOME if set, and the stores
used by your normal sq commands. The destination holds migration reports
and recovery files. If it already exists, you can abort or add a new run
without overwriting previous reports. Choose a location outside repositories
and synced folders, and separate from Sequoia's data directories.
Secret keys already present in Sequoia are skipped. Public certificates
are refreshed so updates such as revocations can be imported.
Run in an interactive terminal for GnuPG passphrase prompts.
EOF
}

if [[ ${1:-} == --help ]]; then
    usage
    exit 0
fi
if [[ $# != 1 || $1 != /* ]]; then
    usage >&2
    exit 2
fi

for command in gpg gpgconf sq; do
    command -v "$command" >/dev/null || {
        printf 'Missing required command: %s\n' "$command" >&2
        exit 2
    }
done

destination=$1
source_home=$(gpgconf --list-dirs homedir)
source_home=$(cd -- "$source_home" && pwd -P)
destination_parent=$(cd -- "$(dirname -- "$destination")" && pwd -P)
destination="$destination_parent/$(basename -- "$destination")"
umask 077
if [[ -d "$destination" ]]; then
    destination=$(cd -- "$destination" && pwd -P)
fi
case "$destination/" in
    "${source_home%/}/"*)
        printf 'Choose a destination outside your GnuPG home.\n' >&2
        exit 2
        ;;
esac
# Resolve existing ancestors even when sq has yet to create a store.
physical_path() {
    local path=$1 parent
    if [[ -d "$path" ]]; then
        (cd -- "$path" && pwd -P)
    else
        parent=$(physical_path "$(dirname -- "$path")") || return
        printf '%s/%s\n' "${parent%/}" "$(basename -- "$path")"
    fi
}

sequoia_paths=$(LC_ALL=C sq config inspect paths)
store_paths=$(awk '
    /^ - (certificate store|key store)$/ {
        getline
        if (sub(/^   - /, "") && /^\//) print
    }
' <<< "$sequoia_paths")
if [[ $(awk 'NF { count++ } END { print count + 0 }' <<< "$store_paths") != 2 ]]; then
    printf 'Could not determine both active Sequoia store paths.\n' >&2
    exit 2
fi

while IFS= read -r store; do
    store=$(physical_path "$store")
    if [[ "$destination/" == "${store%/}/"* || "$store/" == "${destination%/}/"* ]]; then
        printf 'Choose a reports directory separate from the Sequoia store: %s\n' "$store" >&2
        exit 2
    fi
done <<< "$store_paths"

if [[ -e "$destination" || -L "$destination" ]]; then
    if [[ ! -d "$destination" ]]; then
        printf 'Destination exists and is not a directory: %s\n' "$destination" >&2
        exit 2
    fi
    printf 'Destination already exists: %s\n' "$destination" >&2
    printf 'Abort or merge? [a/m, default: abort] ' >&2
    read -r choice || choice=
    case "$choice" in
        m|M|merge)
            destination=$(mktemp -d "${destination%/}/run.XXXXXXXX")
            ;;
        *)
            printf 'Migration aborted before export or import.\n' >&2
            exit 1
            ;;
    esac
else
    mkdir -- "$destination"
fi

secret_export="$destination/secret-transfer.pgp"
cleanup() {
    rm -f -- "$secret_export"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

gpg --with-colons --with-subkey-fingerprint --list-secret-keys \
    > "$destination/gnupg-secret-inventory.txt"
gpg --export-ownertrust > "$destination/gnupg-ownertrust.txt"
if [[ -d "$source_home/openpgp-revocs.d" ]]; then
    cp -R -- "$source_home/openpgp-revocs.d" "$destination/gnupg-revocations"
fi

printf 'Exporting and importing public certificates.\n'
gpg --export > "$destination/public-certificates.pgp"
if [[ -s "$destination/public-certificates.pgp" ]]; then
    sq cert import "$destination/public-certificates.pgp"
fi

# On secret listings, field 15 is empty for local keys, '#' for stubs,
# or a token serial number. Normalize local availability to '+'.
secret_keys="$destination/gnupg-secret-fingerprints.txt"
awk -F: '
    $1 == "sec" || $1 == "ssb" { availability = $15; pending = $1; next }
    $1 == "fpr" && pending != "" {
        if (pending == "sec") primary = $10
        print $10, (availability == "" ? "+" : availability), primary
        pending = ""
    }
' "$destination/gnupg-secret-inventory.txt" > "$secret_keys"

# sq's listing identifies each primary key and subkey on a separate line.
# Verify that its own block has an available softkeys backend entry.
existing_keys=$(LC_ALL=C sq key list)
missing_primaries=$(awk '
    FILENAME == "-" {
        if ($1 == "-" && $2 ~ /^[[:xdigit:]]+$/ && (length($2) == 40 || length($2) == 64))
            fingerprint = toupper($2)
        if ($1 == "-" && $2 ~ /^@softkeys\// && $3 == "available," && fingerprint != "")
            imported[fingerprint] = 1
        next
    }
    $2 == "+" && !imported[toupper($1)] && !selected[$3]++ { print $3 }
' - "$secret_keys" <<< "$existing_keys")

if [[ -n "$missing_primaries" ]]; then
    export_keys=()
    while IFS= read -r fingerprint; do
        export_keys+=("$fingerprint")
    done <<< "$missing_primaries"
    printf 'Exporting %s key(s) with missing secret material. GnuPG may prompt for passphrases.\n' "${#export_keys[@]}"
    gpg --export-secret-keys -- "${export_keys[@]}" > "$secret_export"
    if [[ ! -s "$secret_export" ]]; then
        printf 'GnuPG produced an empty secret export despite listing local keys.\n' >&2
        exit 1
    fi
    sq key import "$secret_export"
    cleanup
else
    printf 'No missing local secret keys to import.\n'
fi

sq key list > "$destination/sequoia-keys.txt"
sq cert list --gossip > "$destination/sequoia-certificates.txt"
awk '$2 != "+" { print }' "$destination/gnupg-secret-fingerprints.txt" \
    > "$destination/nonlocal-secret-keys.txt"

printf '\nReview the migration reports in %s\n' "$destination"
printf 'To list keys in the active Sequoia store: sq key list\n'
if [[ -s "$destination/nonlocal-secret-keys.txt" ]]; then
    printf 'Review nonlocal-secret-keys.txt for card-backed, offline, or unavailable material.\n'
fi
