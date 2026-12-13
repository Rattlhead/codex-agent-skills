# Local checkpoint execution

In the existing brief or status, record its owner, exact scope, trigger, required acceptance, and existing local-commit authority.
Use an authorized existing executor or integration owner. In `delegate`, assign Git work; the manager does not commit.
Do not start a bookkeeping worker. Serialize shared Git-index access. Do not request approval again for checkpoints already within authorization.

A worker completion report does not prove manager acceptance.
Release a checkpoint only after manager acceptance of its outputs and checks, unless an explicit preauthorized mechanism covers that decision.
Use a same-slice follow-up for a planned post-acceptance commit where necessary.
The worker's original scope and permissions must cover the checkpoint. Do not expand its permissions or domain.

For an authorized commit assignment in a shared checkout, adapt this wording:

> If changes from another owner overlap the assigned paths or prevent a scoped commit, stop the affected work and report it. Keep unrelated changes. Before the commit, examine its scope. After the commit, examine the status of the assigned paths.

Find the actual `plan-agent-work` installation. Load only `Local milestone commits` in its `references/execution.md`.
Do not load the full planning workflow or make a roadmap for a commit. Without a roadmap, use existing brief or status.
If unavailable, use a validated existing project checkpoint procedure.
If no procedure is available, report the checkpoint blocked. Also block it if authority or an eligible owner is missing.
Continue independent work within authorization.
Do not invent authority or silently install a skill. Keep the Git procedure in one place.
