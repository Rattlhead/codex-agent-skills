---
name: task-model-router
description: Выбирай модель и уровень усилия для задачи или её части. Используй для выбора модели, бюджета или делегирования. Сравнивай возможности и полную стоимость до приёмки. Сохраняй роль руководителя, делегирование по умолчанию и исключение для короткой цели целиком. Не запускай субагентов только для оценки задачи.
---

# Task Model Router

Use this skill independently for each task or slice. Keep explicit user choices, quality requirements, and budgets.
If the requested model is unavailable, record the limitation. Do not silently substitute another model.
Without authorization, do not change global defaults, account, credentials, or tariff. A recommendation does not change the current chat's model.

A slice has a defined result and acceptance criteria. A forecast estimates total cost through acceptance.

## Verified prices

Before a cost estimate, identify the billing mode. Read only the applicable reference:
- [Codex credits and subscription speed multipliers](references/rates.md).
- [OpenAI API USD](references/api-rates.md). Match the model, endpoint, service tier, and context length.
- For Enterprise USD in Codex or Work, use the applicable Enterprise rate card and agreement. Do not calculate USD from credits.

A rate group identifies a model and payment mode. For multipliers, match the model group, speed, and payment mode. Apply the conditions for the billing date.
Without a change trigger, use each necessary group without online lookup.
Its own check date must be no more than 30 days old.
If a necessary group is missing, undated, or older than 30 days, get current values from official sources.
Also get current values for affected groups when a scheduled rate change takes effect or any of these triggers applies:

- The user reports a change.
- An official source shows a rate change.
- The payment mode changes.

Update the applicable rate reference only with validated values and actual group check dates.
Assign a check date only after validation of every value in that group.
Split partially validated groups. Keep other values and dates.
Use one effective rate reference for all comparisons and assignments in this assessment.
Do not refresh unchanged current groups per subagent without a change trigger.
If the directory is read-only, save one dated assessment rate record. Report that the saved reference could not be updated.
Use the environment's documentation rules for official sources.

## Classify the work

This local method is not an official benchmark. Give each axis a score of 0, 1, or 2.

| Axis | 0 | 1 | 2 |
| --- | --- | --- | --- |
| U: uncertainty | Known contract or cause | Limited alternatives | Unknown cause or requirements |
| C: coupling | Local independent change | Known dependencies | Interactions between states or modules, or concurrency |
| R: error impact | Minor and easy to reverse | Material but contained | Severe or difficult recovery |
| V: verification gap | Direct reliable check | Partial or indirect check | Weak comparison basis or large coverage gap |

Use `S=U+C+R+V`.

- **Light**: `S≤2` and no axis equals 2.
- **Ordinary**: `S≤4` and `C,R<2`, except light work.
- **Complex**: all other work.
- **Exceptional**: concrete evidence shows that an otherwise sufficient strong model cannot do the work satisfactorily.

A score alone cannot show that the exceptional class is necessary.
Do not use file count, reviewer role, or roadmap length to select the class.
Missing facts, access, or verification are blockers or limitations. They do not make the most expensive model necessary.

## Select who does the work

Before full research, start from `execution_mode=delegate`. The primary directs work, controls the shared contract, coordinates integration, and accepts results.
In `delegate`, workers execute and integrate. Do not add a manager layer. Permit nested delegation only for an explicit role and slice assigned by the primary.

Select `execution_mode=primary_only` only after confirming all conditions for the whole goal:

- The primary can perform every necessary slice. Compare requirements with capability evidence and observed failures.
  A known gap in even one slice requires delegation without a failed attempt. Model names, raw rates, and unknowns alone cannot prove a gap.
- The goal is short and self-contained. Expected context is bounded.
  Delegate if research, artifacts, dependencies, or verification require substantial context. Do not invent numerical thresholds.
- There is no substantive stage sequence. A long connected chain requires delegation. Keep it with one worker where scope and permissions permit.
  Inspection, a small patch, and a focused check can support one short local correction.
  Never separate a pending substep from a delegated goal to claim this exception.
- No mandatory separate review, explicit agent request, or other delegation requirement applies.

If uncertain, use minimal bounded discovery or clarification. If still unconfirmed, keep `delegate`.
Do not start a worker only for classification or model selection. Complexity, possible parallelism, and command counts do not determine staffing.
Only after confirmation, compare eligible modes through acceptance. Choose optional delegation only with a supported cost advantage.
Otherwise the primary performs and integrates the eligible short goal. Record cost uncertainty and qualitative evidence.

In `delegate`, select and start sufficient permitted workers through the applicable workflow. A recommendation alone is insufficient.
If restrictions prevent a required start or configuration, record the blocker and stop dependent work.
Continue only independent authorized work within the selected mode and role. Do not substitute primary work, change the global model, or expand authority.
Reassess after material changes, including new review requirements.

## Find permitted configurations

Read [OpenAI model selection](references/openai-models.md) for model selection or advice.
Before comparing prices, identify required inputs, output, tools, context, reasoning, and acceptance criteria. Exclude configurations that cannot meet a requirement in the target runtime. Use model strengths and comparable results to choose candidates and effort for each role.

- **Primary**: use the user's Codex client and account options for advice. Use the actual live configuration for capability and cost.
  In `delegate`, assess planning, coordination, integration decisions, and final acceptance separately from production.
- **Worker**: check the native schema, tools, access, and context for each slice.
  Apply [Codex subagent capabilities](references/codex-subagents.md) for overrides and inheritance.
  Select model and effort independently of primary advice. Reuse a sufficient eligible worker only for the same slice under the manager's rules.

Keep reasoning modes separate from billing speeds. Use `persistent` only when the runtime supports it and sustained goal-directed work warrants it. Check its delegation and budget effects before selection. Record unknown worker speed as unknown.

Select only an effort available in the applicable tool:

- `none` or `minimal`: extraction.
- `low`: mechanical or local work.
- `medium`: ordinary reasoning.
- `high`: multiple hypotheses, state interactions, or substantial risk.
- `xhigh`, `max`, or `ultra`: demonstrated benefit only.

For code or tool work, start with at least `low`.
Delegation alone requires no increase.

## Calculate the forecast

Use `Verified prices`. Record date, unit, account, payment mode, speed, and rates for permitted candidates.
Separate API USD, Enterprise USD, purchased credits, and included allowance. Split runs by billing mode.
For unknown inputs, record `unknown` or a supported range and its effect on the decision.
Do not invent availability, success probabilities, costs, or savings.

Estimate noncached input, cached input, and billed output separately for the primary and all workers, including descendants.
If input includes cached tokens, use `T_uncached=total_input−T_cached`. Otherwise use the noncached count directly.
Count billed reasoning once in billed output.
Include context transfers, review, integration, and a limited retry reserve. Record assumptions, gaps, and the basis for the reserve.
Do not apply a universal percentage.
With rates per million, use:

`C_run=(T_uncached*P_input + T_cached*P_cached + T_billed_output*P_output)/1e6`

Apply the model, mode, and date speed multiplier only if the base rate excludes speed.
Codex credits have no separate cache-write charge. For API USD, apply the API reference's cache and context rules.
Sum all runs through acceptance and prior in-scope cost. Keep unknown amounts in the total as unknown.
Add parallel costs. Estimate elapsed time on the critical path, including tools, review, and rework.

Exclude options that cannot meet acceptance, access, budget, or mandatory deadlines.
Choose the lowest supported total cost subject to user priorities.
Estimate tokens, time, and rework from comparable accepted results. Without them, use the work profile and report uncertainty.
For overlapping cost ranges, prefer stronger acceptance evidence or less elapsed time according to user priorities.
Output limits and numerical forecasts do not enforce cost limits.

## Use the forecast before each start

Record the class, decisive axes, mode and basis, primary and worker models and efforts by role or slice, cost basis, reserve, and acceptance criteria.
Obtain facts necessary for correctness and mandatory budget compliance before a start.
Before each new or repeated start, check remaining work, affected models and efforts, and the team forecast against budget and quality requirements.
Repeat after acceptance failure or forecast overrun before further starts. Record why a forecast changed and its revised basis.
An overrun alone requires no approval.

For a strict user cap, record the unit, accounting scope, reserve, and remaining budget.
Before paid starts, make sure that shared accounting and enforcement can keep the work within that cap.
Per-agent counters and goal token budgets might not include the whole team.
Without shared accounting and enforcement, do not give an assurance of an exact monetary cap.
If you cannot show mandatory cap compliance, stop dependent paid starts until that condition changes.

## Accept and reselect

Use comparable accepted results without universal rankings or a benchmark for each choice.

After failure, find the cause: reasoning weakness, unclear contract, tool failure, test-system failure, or missing environment.
For deeper analysis, increase effort. For insufficient capability, select a model with sufficient capability.
If evidence shows insufficient capability, revise the estimate and retry allocation. A low initial estimate does not justify another insufficient attempt.
Include prior spend, remaining work, handoff, and acceptance in the revised forecast. Continue the same slice within existing permissions.
Do not increase without limit or jump to the most expensive model.
If a sufficient attempt exceeds an explicit cap, stop dependent paid starts. Ask only for the necessary cap change.
Usually, change one parameter at a time. Do not select candidates again if evidence already shows insufficient capability.
Keep the least expensive configuration with an accepted result.

For advice, give model, effort, role, and decisive reason. Give the forecast basis only if it affects the choice.
Do not give model recommendations or questions before every task.
After an explanation, put recommendations for subsequent work at the end.
For a roadmap, include a model and effort for the whole roadmap and each step.
In each step, show any necessary change to the model or effort.
For creation or change of a test, include a model and effort recommendation for that test.
Do not write that a recommendation changed the primary chat's model.
