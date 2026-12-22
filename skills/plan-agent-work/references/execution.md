# Execution, evidence, and recovery

Use this reference only within the authorization selected in SKILL.md.

## Maintain one state source

Find the canonical package and status authority, normally the index. Do not make a second manual queue.
Use single-writer ownership for status. Workers submit receipts to that writer.
Derive views from the selected authority or link to it; do not hand-sync a second status.
In delegate mode, assign plan-file updates to existing workers within their roles. Do not start bookkeeping workers.
Assign non-overlapping files or serialize shared-file edits.

Write the output artifact, record its evidence receipt in the step file, then mark completion in the selected status authority only after accepting the necessary proof. Batch safe independent writes; keep this order.
After a write or reply failure, examine the actual artifacts, receipts, and selected status authority. Repair incomplete updates without invented proof or blind repetition of external actions. Status alone cannot prove completion.

When work is ready, use its executor/context map.
Before dispatch, validate the affected assignment and current manager/router conditions.
Do not rebuild all assignments or load owner investigations into director context.
Record actual starts separately from planned owner labels. In delegate mode, keep production and integration with workers.

Use project labels that distinguish waiting, in progress, review, done, blocked, and cancelled.
A ready task has all prerequisites. A done task has accepted output and necessary proof.
For blocked tasks, state the blocker and affected scope. Continue unblocked authorized work.
Do not interpret timeouts, lost responses, or exhausted budgets as completion.

Task state is separate from check outcome. Record checks as success, failure, not run, or unknown. Do not translate unknown into success.

## Accept evidence at the right scope

For code, use relevant project checks and route focused bug reproduction and regression evidence through the installed `code-verification` skill when applicable. Select TDD from user requirements, project rules, and risk.
Do not make new tests mandatory for every trivial document edit.
For UI work, validate the actual flow: initial state, action, and expected visible result. Static inspection alone is insufficient.
For research, examine source content as evidence for claims. Titles and search snippets alone are insufficient. Record access date, revision or branch, and archived or unsupported status when material to the claim.
For other artifacts, use the contract's reproducible content or visual checks.

Bind evidence to actual content, inputs, environment, and criteria. Include relevant dirty changes or a content hash.
A commit identifier alone is insufficient. Use valid evidence while relevant content and conditions remain unchanged.
Run affected checks again after relevant changes, for named unresolved risks, or under project rules.
A new stage alone does not justify unchanged checks.

After separate branches join, do the planned integration task and end-to-end flow checks.
Component success does not prove system success. Report remaining limits explicitly.

## Local milestone commits

Use selected checkpoints only in existing Git repositories with local-commit authorization.
After acceptance of a significant coherent step, slice, or related group, make one scoped commit.
First update its evidence receipt and status. For roadmaps, use step receipts and the selected status authority; otherwise use existing brief or status.
Do not make plan files for a commit. Do not commit every command or small edit, or make empty commits.
This procedure grants no repository-initialization permission. Do not probe Git for unrelated non-Git tasks.
Keep PLAN ONLY and REVIEW limits; planning alone grants no permission to commit user work.
A local commit grants no push, publication, broader source-change, or new-repository permission.

The director manages acceptance. An authorized existing executor or integration owner performs Git operations.
The designated status writer updates the existing plan or status. Do not start bookkeeping workers.
Assign one owner to the shared Git index; serialize access.
Include only the authorized accepted slice and its related tracked plan/status changes. Keep unrelated staged and dirty work.
Before commit, examine staged content. Do not use automatic `git add .`, destructive reset or stash, amend, or hook bypass.
Do not weaken acceptance criteria to obtain a commit.

Keep hooks active. After failure, timeout, or lost reply, examine actual status and HEAD before another attempt or success claim.
Do not make a completed commit again. Use valid accepted evidence while content and relevant inputs remain unchanged.
If hooks change files, validate affected content and inputs again before another attempt or checkpoint acceptance.

Return a compact receipt with full commit SHA, covered step/slice IDs, and check results.
On its next necessary update, the status writer adds the checkpoint reference to existing status authority.
Do not make a separate commit only to record its own SHA. A commit cannot contain its own final hash.
Keep roadmap receipts in step files and write status only to the selected authority. Otherwise use existing brief or status.
The SHA identifies the checkpoint. It does not prove current content or acceptance when dirty work remains.

## Diagnose and recover

After failure, examine actual state before another attempt. A lost reply does not imply a lost result.
Find outputs and examine pending actions before overwriting work or causing external effects again.

Find whether the premise, dependency, approach, implementation, or integration caused failure. Replan only the affected portion.
Keep mandatory acceptance. Do not weaken criteria to pass a check.

Set a reachable exit criterion and justified retry bound from task risk, resources, and evidence. Do not use universal attempt counts.
Try again only after changed conditions or evidence of transient failure.
If blocked, state the impact and necessary action or input.

## Resume checkpoint

Store large intermediate outputs as artifacts. Use the existing index, not a second checkpoint record. The next-action entry references existing step/state, authorization, owner/binding, contract, evidence, decisions, blockers and readiness fields; add only otherwise unrecorded recovery data such as pending native handles, active resources or what to verify.

Save necessary native API and tool state through the environment's supported mechanism.
A prose checkpoint cannot restore a runtime, session, or pending call. On resume, examine their actual status before continuation.
If state is unavailable, state the recovery limit. Rebuild only safe state within the active mode.

On resume, restore recorded mode and authorization subject to later user instructions and current permissions. Check the index, relevant status in its selected authority, target step, current source/content bindings, original-slice and native state, pending effects, and prerequisites. On changed input or dirty content, trace affected binders and consuming criteria; retain unaffected receipts, IDs and owners. Inaccessible or conflicting critical scope/evidence blocks dependent work only. Verify pending effects natively. If the prior action is still pending, do not resubmit; retry only after confirmed non-execution or a safe idempotent recovery within scope. Never infer completion. For accepted work, preserve one status writer and the order artifact → receipt → completion.
Before worker continuation, apply the manager's original-slice reuse rules. Planned labels and stale IDs do not prove live executors.
In PLAN ONLY, update authorized plan files. Describe future execution checks and starts without performing them.

## Evaluate the method

With available data, examine outcome quality, elapsed time, retries, tokens, and cost for all participants and tools.
Include coordination and integration. Mark unavailable measurements unknown, not zero. Do not claim measured savings without comparison data.
When comparing versions, use comparable starting conditions and task types. Separate tuning cases from held-out evaluation cases. Use independent runs when needed to support a stability claim.
Use observed failures or costs to adjust the next relevant step. Do not add universal process.
