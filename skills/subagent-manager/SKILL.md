---
name: subagent-manager
description: Управляй разрешённой работой как главный агент. Делегируй выполнение, координируй проверки и принимай результаты по доказательствам. Используй при запросе управления или делегирования и для задач за пределами подтверждённого исключения для короткой самостоятельной цели целиком.
---

# Agent Orchestrator

In `delegate`, the manager directs work, accepts results, or returns them for correction. It owns scope, priorities, dependencies, assignments, integration decisions, and final acceptance. Workers perform the work and its assigned checks.
Keep one manager and one shared contract. Obey user instructions, project rules, permissions, environment limits, and budgets. Never transfer another project's context.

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

In `primary_only`, the primary may complete and check the eligible whole goal within authorization.
In `delegate`, assign investigation, production, tests, integration, and authorized checkpoints to workers. Only assigned owners modify project state. A small outstanding step does not turn a delegated goal into a short goal.

The manager may read governing instructions, rates, tool configuration, and evidence needed for routing or acceptance. To resolve a named evidence gap, it may inspect the smallest relevant excerpt or artifact metadata. Assign execution of new checks to their owners. Do not repeat implementation, tests, or independent review yourself.

If a required worker, slot, tool, budget, or permission is missing, record the blocker and continue independent authorized work. Do not take over the affected slice, bypass a restriction, change global settings, or add a manager layer. If an operation really requires the primary to act as executor, obtain explicit authority for that role change or give the worker authorized access. Publication needs applicable authority.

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

Use one compact assignment per slice. Include these fields, not a full transcript:

- `ID / outcome`: stable slice ID and one deliverable; rationale only if it changes the work.
- `Scope`: project root and base revision; owner, exact writable paths or read-only boundary, relevant exclusions.
- `Inputs`: changed or essential source paths/sections, required fixtures, dependencies and shared-resource owners. Refer to the existing contract and instructions without pasting them.
- `Accept`: observable checks and expected results, limits or stop conditions, artifact location/format and deliverable language if applicable.
- `Return`: use the handoff below. One final via the native completion route unless an alternate destination is explicitly assigned.

For a linked follow-up, use the existing ID, baseline and only the relevant delta. Use the continuation reference before giving a reused worker a new slice.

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

## Reuse useful context

Use native agent tools. Apply [worker continuation and reuse](references/worker-continuation.md) before any new assignment or task-bearing follow-up. Continue an unchanged slice in place. An idle worker may take a related new slice only if the retained context is useful, bounded, and compatible; give it a new ID and acceptance criteria. Otherwise start a focused fresh worker. Never reuse an author for independent review of their own work.

## Limit communication

Write user-facing messages in Russian unless requested otherwise. Write inter-agent messages in concise technical English using ASD-STE100 guidance, not claimed conformance. Honor explicit language requirements for the artifact and handoff; preserve exact commands, IDs, paths, and diagnostic text.

Keep budget comparisons and full transcripts with the manager. Give workers only their limits and relevant scope or revision changes. Use links to diffs, checks, or artifacts instead of copying them. Provide a bounded excerpt only when a required source is inaccessible. For numeric source references, use tool-produced line numbers for that exact revision; otherwise use a stable identifier.

Send a mid-slice message only for a blocker, changed scope or dependency, material finding that changes a decision, or coordination needed to unblock work. Do not send acknowledgments, routine statuses, repeated instructions, successful raw logs, or a second completion report. Preserve user-requested progress cadence separately.

## Accept and integrate

Use one completion handoff:

`ID / status` (`done`, `partial`, or `blocked`) · `result + revision` (owned paths or read-only finding) · `checks` (exact command and result or exit, relevant input revision, up to three evidence references) · `remaining` (unchecked criteria, material risks, or blocker and next action).
Include actual model, effort, or usage only if required and verifiable; use `unknown` for material missing counters. On a follow-up, report only what changed and still matters. Accepted facts stay in the existing brief.

Compare actual handoff evidence with acceptance criteria, including relevant diffs or artifact excerpts. A worker statement alone is insufficient.
If a handoff reports a limitation that conflicts with the agreed contract, resolve it before independent acceptance review.
Return a correction to its eligible owner as a delta: ID, failed criterion, expected vs. actual, evidence, allowed change and required recheck. Do not paste the previous assignment.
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
Give the next worker the relevant contract, expected and actual result, failed case, and previous attempts by reference.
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
