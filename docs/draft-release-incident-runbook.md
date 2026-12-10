# Draft release supply chain incident runbook

These are proposed response steps. Assign and test primary and backup owners
for stopping publication, approving replacements, and communicating through
an independently authenticated channel before relying on the runbook.

## Triage and containment

1. Record the report, time, suspect identifiers, and confidence. Preserve
   release records, artifact IDs and hashes, manifests, commit and tag IDs,
   build logs, tool revisions, and audit events. Keep a read-only copy outside
   the affected account. Record credential identifiers without copying secret
   values.
2. Pause affected release workflows and limit publication access. Record known
   suspect versions in the advisory. Preserve published evidence and confirm
   which controls each distribution channel offers before promising removal.
   Tell users which releases to avoid even if downloads remain available.
3. Match affected versions against package sources and versions, digests,
   source commits, build runs, platforms, cache records, and tool revisions.
   Include direct, transitive, and build-only dependencies. Distinguish
   confirmed, potentially affected, and cleared artifacts.
4. Determine whether users downloaded or ran the software and what access the
   affected process or build job had. Separate observed access from possible
   access. Keep user data and credentials out of public reports.

## Recovery and communication

1. Revoke affected credentials and sessions. Rotate credentials as needed,
   restrict affected service permissions, and review access and publication
   audit records.
2. Rebuild in a clean environment. Verify the source baseline, lockfiles, tool
   versions, and fetched artifacts independently. Avoid caches from the
   suspect period. If the usual account or pipeline is suspect, use isolated
   infrastructure and independently verified inputs and credentials.
3. Have a second authorized maintainer verify the manifest, hashes, and build
   evidence before publication. Verify an independently authenticated publisher
   signature when available.
4. Publish affected versions, platforms, and hashes through an authenticated
   advisory channel. Use an established independent channel if the usual
   account is suspect. Explain how to identify and replace affected software
   without running it, and when to preserve evidence or rotate credentials.
5. Record retained and withdrawn artifacts, uncertain versions, user notices,
   replacement approvals, and the evidence that supports closure.
