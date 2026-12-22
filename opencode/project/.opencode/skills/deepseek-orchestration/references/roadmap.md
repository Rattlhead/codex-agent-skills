# Native roadmap planning and recovery

## Restore authority first

- **PLAN ONLY:** create authorized plan files and future checks, all marked `not run`. No source or test changes, execution workers or execution checks. A permitted planning worker may draft plan files, not planned outputs.
- **PLAN+EXECUTE:** start only ready assignments within existing authorization. Material scope expansion needs applicable approval.
- **REVIEW:** compare the plan with the authorized outcome, baseline, dependencies and acceptance; propose corrections. Review alone grants no implementation or check execution.
- **RESUME:** restore the recorded mode and authority, subject to later instructions and actual runtime. Apply that mode's boundaries to recovery.

Choose the smallest useful route. One action and its check suffice for a short task. For complex work, use the current [native routing assessment](routing.md) and the skill's assignments and receipts rather than a second dispatch format.

## One canonical package

Use a compact index with one file per defined step. Record outcome, scope, authority, requirements and controlling source locators, accepted decisions, explicit unknowns, links to steps/owners/dependencies, status authority and next authorized action. Distinguish planned owner labels from actual session bindings. Reference one profile/variant assessment per coherent slice, including the overall recommendation and changes required for a step or its tests. Keep coupled work together, name shared-resource/interface owners, and keep mandatory independent review. Specify integration acceptance for connected branches.

For each step record stable ID, requirement or dependency, exact inputs with revision/hash or revalidation condition, ownership and permitted actions, observable output and concrete acceptance (existing/planned check, expected input/result, evidence and limitations). Detail ready steps; leave distant steps as outcome and dependency stubs until inputs are known. Do not invent paths, commands, results, permissions, model access or decisions. Block consumers of a missing critical input or authorization, not unrelated work. A proposal or baseline does not authorize choosing between material alternatives. If research must come first, define required source categories, freshness, evidence and a stop rule; report material contradictions and missing coverage before synthesis. For consequential migrations or state changes, plan safe retry conditions, intermediate checks and a feasible recovery or rollback path. Mark unknown recovery before dependent work; do not promise unverified rollback.

The index owns operational status by default. If an existing board or other authority owns it, link that authority and show only a pointer or derived view in the index. Never maintain two editable states. Keep accepted evidence with its step: **artifact → step receipt → completion at selected status authority**. One authorized status writer; in delegate mode use an existing permitted worker, not a new bookkeeping role. Record checks as `pass`, `fail`, `not run` or `unknown` separately from step status.

## Review or resume only what changed

Read the index, target step and named bound inputs/contract/receipts; workers read assigned steps and accepted dependencies. Expand only for a named gap, contradiction, or changed binding. Keep unaffected IDs, decisions, receipts and evidence. Reopen routing guidance only for changed configuration, material uncertainty, or a required new dispatch/recheck; do not repeat an unchanged assessment for read-only review or resume.

Inspect actual session/effect state, inputs, artifacts and selected status authority before replaying work. A pending or lost reply does not prove failure or completion. Do not repeat a pending action; retry only after confirmed non-execution or safe, authorized idempotent recovery. A prose checkpoint cannot restore a native session. If live state is unavailable, record the limit and rebuild only safe state. Apply [worker continuation](runtime.md#worker-continuation) before dispatch. Before marking done, bind evidence to actual content, relevant dirty changes and environment. A status label or Git SHA is not acceptance proof. Only with separate Git authority, apply a scoped accepted local checkpoint and verify its actual receipt and SHA; do not push or publish.
