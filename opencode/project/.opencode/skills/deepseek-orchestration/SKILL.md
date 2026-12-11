---
name: deepseek-orchestration
description: Координируй работу в OpenCode V2 с DeepSeek. Выбирай исполнителя по сложности и стоимости, проверяй результаты и продолжай по сохранённому состоянию.
---

# OpenCode V2 orchestration

Identify the goal, permitted actions, acceptance evidence, and available agent profiles. Use the actual parent session model and available tools. For a short self-contained goal within primary capability, work directly. For substantial work, split by result, dependencies, and ownership. Keep one current plan with step status, inputs, checks, and the next ready action. PLAN ONLY permits planning within the requested scope.

| Need | Agent |
| --- | --- |
| Mechanical work with a direct check | `deepseek-flash-low-worker` |
| Ordinary implementation or analysis | `deepseek-flash-worker` |
| Difficult work that benefits from more Flash reasoning | `deepseek-flash-max-worker` |
| Requirements or comparable results give a specific reason to choose Pro | `deepseek-pro-worker` |
| Independent review of supplied local artifacts | `deepseek-reviewer` |
| Nontrivial choice inside existing authority | `deepseek-decision` |

Start with Flash when it meets the requirements. Use Flash for image inputs. Before a retry, find the cause. Choose more reasoning for a reasoning gap and Pro only with a specific basis. Missing facts, tools or access need a permitted check or an explicit blocker. Compare time and cost through acceptance, including the parent, children, checks and rework. Use [rates](references/rates.md) only for direct API estimates. Read [OpenCode runtime guidance](references/runtime.md) for session, permission, or configuration questions. Read [Direct DeepSeek](references/deepseek.md) for effort mapping, model comparison, or provider errors.

Start the configured agent with OpenCode's `subagent` tool. Give the goal, slice ID, inputs, file boundaries, permissions, acceptance check and deliverable. Expect a fresh context. Keep the returned session ID for the same slice, owner and scope. If the required model or variant changes, start the target profile with a short handoff. Accept idle reports against the criteria. Continue independent work while a child runs. Child permissions are separate from the parent's permissions. Do not delegate to bypass approvals.

Use the smallest relevant evidence to accept the result. An approval from a reviewer or a decision child cannot replace human consent. Before asking the user, find the actual requirement for consent and compare it with current authority. Read-only evidence can resolve uncertainty without executing a disputed action.

For significant changes in an authorized Git repository, verify the baseline content before the change. Commit accepted baseline changes if they are missing from that revision. After acceptance, make the scoped result commit. In delegated work, assign both operations to the authorized Git owner when needed. In direct work, the primary owns both. Preserve other work and wait for the checked SHA before dependent work. On resume, inspect actual state before repeating an operation.
