---
name: deepseek-orchestration
description: Координируй работу в OpenCode V2 с DeepSeek. Выбирай исполнителя по сложности и стоимости, проверяй результаты и продолжай по сохранённому состоянию.
---

# OpenCode V2 orchestration

Identify the goal, permitted actions, acceptance evidence, and available agent profiles. Use the actual parent session model and available tools. For a short self-contained goal within primary capability, work directly. For substantial work, split by result, dependencies, and ownership. Keep one current plan with step status, inputs, checks, and the next ready action. PLAN ONLY permits planning within the requested scope.

| Need | Agent |
| --- | --- |
| Bounded implementation with a direct check | `deepseek-flash-worker` |
| Work for which requirements or comparable results give a specific reason to choose Pro | `deepseek-pro-worker` |
| Independent evidence review that requires only local reads | `deepseek-reviewer` |
| Nontrivial choice inside existing authority | `deepseek-decision` |

Read [DeepSeek rates](references/rates.md) when estimating cost. Compare cost through acceptance, including the parent, children, checks and rework. Respect the user's cap. Start with Flash when it meets the requirements. A failed Flash attempt alone does not establish that Pro is suitable. Check the cause and choose Pro only with a specific basis. Direct DeepSeek Pro does not accept images. Missing access, tools or facts need a permitted check or an explicit blocker.

Start the configured agent with OpenCode's `subagent` tool. Give the goal, slice ID, inputs, file boundaries, permissions, acceptance check and deliverable. Expect a fresh context. Keep the returned session ID and use it only for the same slice, owner and scope. Use the returned idle reports to assess the result. Continue independent work while a child runs. Child permissions are separate from the parent's permissions. Do not delegate to bypass approvals.

Use the smallest relevant evidence to accept the result. An approval from a reviewer or a decision child cannot replace human consent. Before asking the user, find the actual requirement for consent and compare it with current authority. Read-only evidence can resolve uncertainty without executing a disputed action.

For significant changes in an authorized Git repository, verify the baseline content before the change. Commit accepted baseline changes if they are missing from that revision. After acceptance, make the scoped result commit. In delegated work, assign both operations to the authorized Git owner when needed. In direct work, the primary owns both. Preserve other work and wait for the checked SHA before dependent work. On resume, inspect actual state before repeating an operation.
