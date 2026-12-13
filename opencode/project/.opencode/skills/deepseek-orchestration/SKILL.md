---
name: deepseek-orchestration
description: Координируй работу DeepSeek в OpenCode V2. Выбирай исполнителя по сложности и стоимости. Проверяй результаты.
---

# OpenCode V2 orchestration

Check the goal, authority, acceptance criteria, active model, tools and profiles. For PLAN ONLY, limit work to the requested plan. Work directly on short, self-contained goals within your capability. For substantial work, assign one owner per result. Keep dependent steps together. Track inputs, status, checks and next action in one plan. Keep one shared contract with requirements, invariants and edge cases.

| Need | Agent |
| --- | --- |
| Mechanical work with a direct check | `deepseek-flash-low-worker` |
| Ordinary implementation or analysis | `deepseek-flash-worker` |
| Difficult work that benefits from more Flash reasoning | `deepseek-flash-max-worker` |
| Requirements or comparable results give a specific reason to choose Pro | `deepseek-pro-worker` |
| Independent review of supplied local artifacts | `deepseek-reviewer` |
| Nontrivial choice inside existing authority | `deepseek-decision` |

Prefer Flash when sufficient. Use Flash for images. Diagnose failures before retry. Increase effort only for a reasoning gap. For missing facts, tools or access, make a permitted check or report the blocker. Include parent, children, checks and rework in cost and time through acceptance.

Consult only the relevant reference for [direct API estimates](references/rates.md), [sessions, permissions or configuration](references/runtime.md) or [effort, model comparisons or provider errors](references/deepseek.md).

Start the selected profile with `subagent`. Assume a fresh context. State the slice ID, goal, allowed paths and actions, critical constraints, acceptance checks and deliverable. For other inputs, give accessible paths and sections or short excerpts. Omit full history. Child permissions are separate. Never delegate to bypass approval.

Continue independent work while children run. Reuse the returned session ID only for the same owner, role, slice, scope and authority. Send only changes and missing context. For a new model or variant, start the target profile with a short handoff. On resume, check session and artifact state before repeating work.

Resolve reported conflicts with the contract before acceptance review. Check idle reports against the criteria. Run required checks. Reuse other evidence unless changes, failures or gaps require a new check. Keep handoffs brief and in English. Use the user's language for deliverables unless specified otherwise. Child advice cannot grant consent. Check the approval rule and current authority before asking. Resolve uncertainty with permitted reads.

For significant changes with Git authority, assign one authorized Git owner (the primary for direct work). Verify baseline content before edits. Commit only missing, accepted baseline changes. After acceptance, commit only the assigned result. Preserve unrelated work, including staged changes. Verify each required SHA before dependent work.
