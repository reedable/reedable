# Least Visibility

**Start with the narrowest visibility. Expose code, data, or capabilities only
when a demonstrated need requires it, and only to the audience that needs it.**

- **Identify who needs access and why.** Expose the smallest interface or
  subset of data that supports that use. Keep implementation details and
  unrelated data within their owning boundary.
- **Check the effective reach.** An export, re-export, API response, or
  permission can expose something beyond its original boundary. Recheck
  who can reach it whenever it moves or its access path changes.
- **Treat wider visibility as a commitment.** More callers can depend on
  exposed behavior, and more recipients can access exposed data. Keep access
  narrow until its purpose is clear and review it when that purpose changes.

For example, if a view only needs an item count, return the count. The
records used to compute it can stay with the component that owns them.
