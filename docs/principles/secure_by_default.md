# Secure by Default

People should get security protections from first use. When a protection
limits a legitimate task, give the user an explicit, narrowly scoped way to
make an exception and explain what changes before they decide.

1. **Enable protections by default.** A user should get the protection
   without having to find and enable a setting.
2. **Scope exceptions to the task.** Relax only the protection the user needs
   to change, for the affected operation or resource.
3. **Explain consequences before the choice.** Say what access, persistence,
   or exposure changes and when the exception takes effect.

For example, if a site needs persistent storage to support a user’s task,
offer persistence for that site and explain that it can recognize return
visits. Keep storage ephemeral for other sites.

## Stored content

Treat content read from storage as untrusted. Apply validation or sanitization
at the point of use, including when rendering. Input protections applied before
saving do not replace the protections required when the data is read back.
