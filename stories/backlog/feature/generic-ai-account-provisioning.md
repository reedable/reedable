# Make AI account provisioning reusable across projects

## Summary

Extract the reusable parts of Xaga's AI account provisioning guidance so a
human operator can onboard an assistant account for other projects. Keep the
signing-key ceremony outside the assistant's workflow.

## Requirements

- Distinguish initial account bootstrapping from operator-guided onboarding
  after the account and its shell are available. Identify which settings,
  paths, and access permissions each project must supply.
- Keep key generation, private key transfer and backup, passphrase entry,
  and key unlocking under human control. Assistant-facing instructions must
  never request, read, copy, or log private key material or passphrases.
- Limit assistant-side signing checks to verifying that signing works under
  the provisioned AI account. If signing requires operator intervention,
  pause and ask the operator to handle it outside the session.
- Decide where the portable guidance should live and whether any post-ceremony
  checks belong in a skill before beginning implementation.

## Compliance

Provisioning instructions must leave signing keys and passphrases under
human control. Review the published guidance to verify that assistant
steps cover only signing verification and defer credential handling to
the operator.

## References

- [Current AI account provisioning guidance](../../../docs/onboarding/index.md)
