# Worker continuation and reuse

Choose one route before a task-bearing message. A follow-up cannot grant access, change the manager role, or bypass scope, budgets, or review.

| Situation | Route |
| --- | --- |
| The original result, contract, criteria, scope, role, ownership, permissions, and source identities still apply | Continue the original slice on the same worker. Keep its ID. Send current revisions, changed inputs, or the failed criterion and required recheck only. |
| The old slice has been accepted or explicitly handed back, and the new slice needs useful, bounded context already held by that idle worker | Reuse only if all checks below pass. Send a **new** slice ID, scope, outcome, and acceptance criteria. The prior assignment gives no authority over the new result. |
| Different project, material context or authority change, conflicting ownership, review conflict, configuration change unsupported by follow-up, or uncertain fit | Start a focused fresh worker with a short verified handoff. Preserve the original ID if the work is still the same slice. |

A **related new slice** must meet all five conditions:

- Same project, compatible checkout/runtime, same role and permission envelope. Name current source and fixture revisions; no unrelated context.
- Prior writes, processes, and resource claims are settled. Assign explicit new ownership and writable paths.
- Retained context covers a real dependency or avoids relearning. Use the router to compare total cost through acceptance, including stale or large context; idle alone is not a reason.
- Actual model and effort remain sufficient and economical. If follow-up cannot set the required configuration, start fresh. Do not restart adequate active work for a newer model.
- Independence remains intact. For required review, exclude the result's author and workers primed with a proposed verdict. Give criteria and evidence, not conclusions.

Example: Reuse an importer author for related, non-independent importer validation. Use a fresh reviewer for independent acceptance, or a cheaper fresh worker for unrelated extraction.

For a fresh worker, use no inherited turns (or the smallest supported clean/filtered fork) and send the compact assignment with required decisions, constraints, and references. Use broader inheritance only when necessary, authorized for the worker, and free of unrelated or restricted material and any suggested review verdict. If no supported launch can isolate the assignment safely, record a blocker. Verify the selected environment and worker access to required tools and inputs; do not assume inheritance provides them. For reuse, send only the delta. Wait for native completion or act on a relevant blocker; do not poll unchanged status.
