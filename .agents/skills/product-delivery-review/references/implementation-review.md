# Implementation, code review and security review

Choose the relevant section for the change. A copy edit usually needs a direct comparison. A change to durable state, data access, or a public release needs evidence at the affected boundary.

## Implement a change

1. Establish the approved behavior and locate the normal entry point. Trace who calls it, what is read and written, and what a retry can repeat. For an existing defect, capture a baseline failure where feasible.
2. Keep the patch focused and preserve existing contracts and supported data. Where relevant, verify the first run, upgrade from existing data, interruption between writes and acknowledgement, and repeated or concurrent calls. Choose rollback or staged migration when an operation can fail partway and leave consequential state.
3. Choose the smallest check that can detect the failure. Use independent expected results. Report each check actually executed, its result and the exact candidate or working tree. Flag manual or live confirmation separately. An advisory Developer proposes the patch and checks until an authorized executor supplies results.

## Review a change

- Start from the approved outcome and the candidate diff. Follow the normal path through affected callers and durable state. Inspect changed contracts, compatibility and tests where they could affect the result. A test that asserts only a successful response gives limited evidence about data writes.
- Report material findings first. For each, include a file or symbol, triggering condition, concrete consequence, severity, and a focused correction or regression check. Label a code inference and an observed failure distinctly. If the evidence is missing, name the smallest artifact or check that would resolve it. A known requirement failure is sufficient to recommend holding a candidate while its cause is investigated.
- Report no material findings within the reviewed scope when warranted, with checks and limits. When a public instruction sends users through the changed critical path, compare it with the same candidate used for acceptance, including its confirmation and recovery steps. The parent can arrange independent review when the risk calls for it.

## Review security and privacy

- Follow the changed data flow. At each relevant boundary identify the actor or service, the action, the resource, its destination and what persists. Check whether permissions match the intended action and resource. Review access revocation, retention and deletion when the change affects them. Look for secrets or personal values in logs, error output, telemetry and generated assets using sanitized evidence. When a dependency changes, assess what it can access and how its version or provenance is established.
- For an external publication, verify the exact candidate and destination. For Git include the candidate diff, staged and untracked files included in delivery, and the history being published. For screenshots and attachments inspect visible content and metadata. Repeat the check if outbound content changes. Report the affected category and path with the value redacted. When a release decision is requested, report Ready for the reviewed scope, Hold for a confirmed blocking issue, or Pending evidence for an unverified material boundary. State the evidence that would change the recommendation and who owns it.
- If a credential was exposed, recommend revocation or rotation and scope assessment. Removing a value from a current file does not establish that it was removed from previously published history or downstream copies. Keep remediation and any external action with the authorized owner.

**Example.** A retry-safe importer accepts an upload, writes one record per business key and confirms success. If the write can finish before the client receives confirmation, the Developer proposes a regression for retrying the same input. A Code Reviewer checks the invariant through the normal entry point and verifies that the check can detect duplicates. If the patch also changes the published error report, the Security & Privacy Reviewer checks which fields leave the system and the exact artifact intended for sharing.
