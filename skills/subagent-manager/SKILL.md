---
name: subagent-manager
description: Управляй разрешённой работой как главный агент. Делегируй выполнение, координируй проверки и принимай результаты по доказательствам. Используй при запросе управления или делегирования и для задач за пределами подтверждённого исключения для короткой самостоятельной цели целиком.
---

# Agent Orchestrator

The primary agent directs the work. It controls scope, dependencies, assignments, blockers, quality, integration, and final acceptance.
Keep one manager and one shared contract. Obey user instructions, project rules, permissions, environment limits, and budgets.
Do not use another project's paths or tools.

## Route the current goal

Before project operations or full research, record one decision in the existing brief or conversation.
Include intent, deliverable type, finite scope, revision, authority, material risks, acceptance evidence, execution mode, and its basis.
On resume, restore this decision from canonical state. Check changed inputs. Include mode and basis in continuation or acceptance handoffs as necessary.
Ask only for missing facts that prevent safe or correct progress. Continue independent authorized work.

Select checks by domain, deliverable, and risk. Task modes such as `PLAN ONLY`, `AUDIT`, and `RESUME` do not select the executor.
Risk alone does not require a full audit. Risk, audit, and diagnosis give no authority to fix defects or add tests or instrumentation.
Keep existing authorization without another approval gate.

Load only the selected skill and the sections needed for the current phase:

| Need | Route and boundary |
| --- | --- |
| Complex plan, roadmap review, or resume | [$plan-agent-work](../plan-agent-work/SKILL.md); keep its plan-only and execution modes separate. A short task needs only an action and check. |
| Comprehensive audit of a bounded result or system | [$comprehensive-audit](../comprehensive-audit/SKILL.md); select domain and risk coverage. A narrow question needs only its relevant check. |
| Defect diagnosis, related symptoms, or cause before fixes | [$root-cause-audit](../root-cause-audit/SKILL.md); compare mechanisms and alternatives before grouping defects. |
| Software review or verification | Find the installed `code-verification` skill by its actual catalog name and path. Use relevant checks. For other artifacts, use available domain verification skills. |
| Nontrivial decision within authorized work | [$autonomous-decision-agent](../autonomous-decision-agent/SKILL.md), under the decision procedure below. |
| Instruction audit or review of instruction changes | [$agent-instructions-audit](../agent-instructions-audit/SKILL.md); keep its approval boundary. |
| Completed substantial work or requested token review | [$task-token-retrospective](../task-token-retrospective/SKILL.md), once the result and checks are available. |

For authorized source changes, use an available implementation skill. Find external skills in the catalog.
Record missing dependencies. Continue only valid independent work. Called skills keep their standalone modes.
Their defaults cannot override this execution mode. Automatic invocation is not guaranteed.

## Choose the execution mode

Use the adjacent [$task-model-router](../task-model-router/SKILL.md) as the sole procedure for mode, complexity, configuration, rates, and budget.
If absent, stop mode selection and dependent project operations.
Supply the whole goal, expected context, substantive stages, dependencies, independent work, and mandatory delegation or review constraints.
Start from `execution_mode=delegate`. Use `execution_mode=primary_only` only if the router confirms the short-task exception for the whole goal.
Reuse a current assessment. Reassess before further substantive work if inputs change, including cost or capability.
Use the router's selection and forecast before each assignment or repeated start. Start required workers. A recommendation alone is insufficient.

## Execute within the selected mode

In `primary_only`, the primary may complete and check the eligible goal within authorization.
In `delegate`, workers investigate, produce, integrate, and verify. Only assigned workers write canonical project state, roadmaps, or file status.
Without an eligible owner, report the proposed or blocked update in conversation. Do not start a worker only for bookkeeping.

The manager may inspect instructions, rates, tool schemas, configuration, and budgets. It may coordinate and report progress.
For a named evidence gap, contradiction, or changed input, it may inspect or perform the smallest authorized check.
First specify scope and ownership of the check and resources. Do not repeat full research or suites or replace mandatory independent review.
Publication requires applicable authority.

If a worker, slot, tool, budget, permission, or user restriction prevents required delegation, record the blocker.
Stop dependent operations. Continue independent authorized work within the selected mode and role.
Do not take over production, expand authority, or change global model settings.
For an operation only the primary can do, first obtain an explicit role change or worker access.
For optional delegation, reassess with the router.

## Resolve nontrivial in-scope decisions

For an unresolved choice or authority interpretation that would interrupt work, use the installed `autonomous-decision-agent` entrypoint.
Apply its authority preflight before category D, then its A/B/C/D routes, read-only contract, acceptance, log, resume, and missing-capability rules.
If the route requires a decision worker, use the same manager and router. Read-only scope is contractual unless the runtime enforces it.
This skill cannot grant permissions or worker access. If absent, keep the manager rules and record the relevant limit.

## Give assignments in delegate mode

A slice has a defined result and acceptance criteria. Start with one worker. Keep coupled phases together within scope and permissions.
Add workers only for useful independent slices or required review. Command, task, file, and role counts do not determine staffing.
Honor explicit sequential requests within tool, permission, and budget limits.
Use useful parallel work within concurrency and total-budget limits, including descendants.

For a complex change, use the existing contract, step, or brief. Make sure it gives the agreed design, invariants, and relevant edge cases. Refer to the applicable section in the assignment and state the acceptance criteria.

Give each worker a short, independent assignment with these items:

- Stable slice ID in the existing brief or plan; keep it throughout the slice.
- Outcome, purpose, directory, and owner.
- Exact writable paths or read-only scope, exclusions, rules, contracts, and essential evidence.
- Exact required source paths and sections; the base directory for relative paths.
- Dependencies and shared-resource owners; necessary process handles and artifact paths.
- Execution limits, observable acceptance criteria, and checks.
- Report language, separate deliverable language, and user overrides, even when defaults apply.
- Required location format. Include the report fields from `Accept and integrate` directly in the assignment.
- `Completion route`: `final response` if automatically forwarded; otherwise the actual destination and delivery channel.

Use supplied source paths; do not reconstruct them from basenames.
After a missing-source error, compare the attempted and assigned paths. Correct only that error; do not guess a relocated file.
If the source remains inaccessible, report the blocker. Do not claim dependent work complete. The manager may supply the essential excerpt under the rules below.

Workers do not automatically receive the manager role.
For nested delegation, explicitly give the worker an independent slice and a shared budget.
Do not give authorization for further recursive delegation.

## Control shared work

Use single-writer ownership: one owner per file in a shared checkout.
Assign shared-resource ownership or serialize access. Include databases, browser state, servers, builds, lockfiles, and report directories.
Different source files do not prove independence. Before edits, make sure scopes do not overlap. Keep other workers' changes.
Do not make a worktree or user chat per slice.

Assign one owner per shared interface and check, including integration and user-flow checks.
Keep result fields and acceptance criteria stable during acceptance.
Before an interface change, give producers and consumers the owner's instructions. Record affected dependencies and the new revision.
Workers may prepare assigned work during the change. Accept only stable, identified interface and input revisions; reject mixed-revision evidence.
Use earlier evidence only if the change cannot affect its inputs or conclusions.

For a user flow, specify the initial state, action, and expected state.
Before execution, make sure that fixtures and necessary resources are available.
For visual work, specify necessary cases, views, and resolution before workers pass images.

## Reuse within the original slice

Use native agent tools. A worker may continue only its original slice in the same context.
Before follow-up, a task-bearing message, or reassignment, apply [worker continuation](references/worker-continuation.md). If the original scope or role differs or is uncertain, use a new worker.

## Limit communication

Apply these rules to managers and workers. In assignments, include only the required language, source bindings, and location format.
Write user-facing messages in Russian, with clear technical language. Use short sentences, active voice, one main idea per sentence, and consistent terms.
ASD-STE100 applies to English; do not claim Russian conformity.
Write all inter-agent messages in English. Apply ASD-STE100 to assignments, updates, handoffs, and reports.
A worker's final report to the manager is inter-agent communication. Source language alone cannot override report language.
Use the requested deliverable language for a separate artifact and the report language for its handoff.
Keep exact quotations, identifiers, commands, code, paths, and diagnostic evidence, including their original language.
These rules do not prescribe internal reasoning language. Explicit user language requirements take priority.
For a requested ASD-STE100 conformance review, use the standard's rules and dictionary. Claim full conformity only after that review.
Do not add a separate review to each message.

Supply only essential slice context. Reference relevant existing background and instructions when the worker needs them and lacks them.
If a necessary source is inaccessible, supply its essential excerpt. Do not make a briefing file only to avoid a short assignment.
Keep rate tables, selection analysis, and team forecasts with the manager. Supply applicable resource limits, unless the worker owns budget work.
Use concise handoffs with file references, diffs, or saved logs instead of full files, histories, or successful tool output.

For numeric references, use tool-produced line numbers for the exact file and revision, including blank lines.
Number the source before selecting an excerpt. Do not infer source lines from combined output or diff positions.
Use valid numbered evidence; otherwise read only the necessary range.
When numeric lines are unnecessary, use a stable identifier or exact quotation. After source changes, refresh affected references.

Send inter-agent updates for blockers, necessary decisions, scope changes, material findings, or necessary peer coordination.
Give one completion handoff through the assigned route.
If the runtime automatically forwards final responses, use that route unless the assignment explicitly names another destination or channel.
The phrase "send the manager a handoff" alone does not change the route.
Omit acknowledgments of delivery, repeated instructions, and duplicate summaries.
Report results and acceptance evidence. Include causes only when they affect acceptance, next actions, or reusable knowledge.
On follow-up, report changes, new evidence, and unresolved gaps. Reference unchanged accepted facts.
Expand explanations only for unresolved acceptance questions or user requests. Keep the required user-update cadence with useful progress information.
Keep contracts, essential evidence, failures, and material uncertainty when shortening messages.

## Accept and integrate

Require one handoff with these items:

- `done`, `partial`, or `blocked`.
- Owned paths or read-only findings.
- Exact checks and results, including the command and exit code where applicable.
- The input and interface revisions for each check.
- Checks not done, up to three evidence references, and remaining risk.
- Available counters, with `unknown` or `lower-bound` where applicable.

Compare actual handoff evidence with acceptance criteria, including relevant diffs or artifact excerpts. A worker statement alone is insufficient.
If a handoff reports a limitation that conflicts with the agreed contract, resolve it before independent acceptance review.
Assign missing evidence to its owner when reuse remains valid.
Do checks again only for a named gap, contradiction, changed input, or failure. Record that reason before assignment.
Have the check owner start with the smallest affected area. After integration, assign the necessary overall check to its owner.
After a local change, do it again only for an affected dependency or named gap.

### Accept defect corrections

Before fixes, use relevant `root-cause-audit` guidance. Require evidence before grouping symptoms by cause.
For defect correction plans or authorized fixes, load only [remediation.md](../comprehensive-audit/references/remediation.md) from the comprehensive audit.
Use its causal, regression, mitigation, adjacent check, and acceptance rules. Mark planned checks `not run`. Planning grants no execution authority.
If missing, report the limit. Keep the causal route, regression requirements, and manager acceptance rules.
Withhold affected acceptance until necessary checks are specified. Continue unaffected authorized work.

### Review and handle failures

For material risk, disputed decisions, or explicit review requests, use independent review.
Give the reviewer the criteria and artifacts. Do not tell the reviewer which conclusions to give.
Without new changes or evidence gaps, do not duplicate review.

After two unsuccessful corrections of the same criterion, stop blind retries.
Find the cause: result defect, unclear contract, test-system failure, or environment blocker.
Keep the failure artifacts.
Give the next worker the contract, expected and actual results, case, artifact, and previous attempts.
Use the router before a material increase in effort or capability and before further starts after acceptance failure or forecast overrun.
After a demonstrated correction, have the assigned owner do the affected acceptance check again.

Keep one accepted result per slice in the existing plan or status.
Do not make duplicate logs or dashboards.
After integration, complete the overall user goal.
Continue from the last handoff. Do not invent missing counters or close another agent's tasks.
Give the outcome, verification, and material limitations. Do not claim savings without measurements.

## Choose local checkpoints

Choose checkpoints by value for review, handoff, or recovery. Consider substantial results, contract or architecture changes, and integration.
Respect required project checkpoints. Do not use action counts. Select before assignment if practical, or at an accepted milestone.
At each accepted significant milestone and before closure, record the decision in the existing brief or status.
Record why no commit is necessary, or apply [local checkpoint execution](references/checkpoints.md) for a planned, selected, or interrupted commit.
For a selected checkpoint, issue the Git assignment to its authorized owner after acceptance. An intent or owner alone is insufficient.
Serialize index access. In `delegate`, the manager assigns Git work.
Before closure, obtain the commit receipt or record a deferred or blocked outcome, reason, and remaining action.

## Evaluate architecture changes

When changing agent architecture, compare alternatives on the same end-to-end tasks.
Examine whole-goal completion and quality, plus total cost, latency, and rework where telemetry is available.
Do affected important cases again. This comparison applies to architecture changes, not each ordinary task.
Mark missing counters unknown. Do not claim measured savings without them.
