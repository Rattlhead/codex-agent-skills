# Worker continuation

Before a follow-up or task-bearing message, make sure these original assignment properties are unchanged:

- Stable slice ID, result contract, and acceptance criteria.
- Scope, project, checkout, and role.
- Permissions and ownership.
- Identity and purpose of source artifacts and fixtures.

Their revisions may change within the original scope.
Before continuation, give the worker the current revisions and relevant changes.

If a property differs or is uncertain, start a new worker with a short validated handoff.
Do not change domain or outcome through follow-up or `send_message`.
Diagnosis, implementation, and verification belong to one slice only when its original scope and permissions include them.

Use follow-up for completion, corrections, missing facts, or the original acceptance criteria.
Use a new worker for an independent result, another subsystem, or independent review, even in the same repository or file.
Ordinary in-slice changes do not prevent reuse; material contract, branch, or context changes do.
Idle or completed workers remain bound to their original slices.

Route each new worker through the router. Supply a short validated handoff, not another worker's full history.
If follow-up cannot change configuration, start a new worker for a necessary model or effort change. Keep the slice.
Use native waits without repeated unchanged-status requests. Manage independent management tasks and unblocked worker work; report meaningful changes.
