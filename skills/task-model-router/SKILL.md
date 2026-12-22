---
name: task-model-router
description: Подбирай минимально достаточную модель и усилие по сложности, возможностям и полному бюджету до приёмки. Используй для выбора модели, бюджета или делегирования, а не для запуска отдельного агента-оценщика.
---

# Task Model Router

Route each slice by its result, acceptance criteria, and total cost. Keep explicit user choices, quality requirements, and budgets. Report unavailable requested configurations instead of silently substituting. A recommendation does not change the current model, account, credentials, global defaults, or tariff.

## Verified prices

Start with the [model and budget matrix](references/model-matrix.md), the single table for model fit and base rates. Read only applicable details: [Codex speed rules](references/rates.md), [API billing rules](references/api-rates.md), or the Enterprise agreement and rate card. Use [modality and context notes](references/openai-models.md) only when these features affect eligibility.

Identify the actual runtime, billing mode, date, and speed. Keep Codex purchased credits, included allowance, API USD, Enterprise USD, and Dot limits separate. Codex rates do not measure Dot usage. If no applicable measured price or usage is available, write `unknown`, not zero; do not convert another surface's units.

Reuse each applicable verified rate or multiplier group while its check date is no more than 30 days old, unless a known change takes effect, the user reports a change, an official source changes, or the payment mode changes. Refresh only affected, missing, undated, or stale groups from official sources. Date a group only after validating all its values; split partially verified groups. Use one current rate record across workers. If the installed reference is read-only, keep a dated assessment record and report the limitation.

## Classify the work

Score the actual slice, not the project or worker's title. Decide what result and check are required before scoring. This is a local rubric, not a benchmark.

| Axis | 0 | 1 | 2 |
| --- | --- | --- | --- |
| U: uncertainty | Procedure, inputs, and expected result are known | Bounded alternatives or a known contract with a localized unknown | Several plausible causes, a novel solution, or materially different interpretations despite bounded discovery |
| C: coupling | One isolated outcome, no state or contract change | Known dependencies under stable contracts | Interacting state transitions, concurrency, or cross-component invariant changes |
| R: error impact | Easy-to-reverse local result | Material but contained impact and known recovery | Data or money integrity, access/privacy, irreversible side effect, or difficult recovery |
| V: verification gap | Reliable existing check or direct comparison | Need a targeted test, fixture, or limited human judgment | Hard-to-reproduce behavior, indirect evidence, or conflicting evidence with no simple reliable check |

Use `S=U+C+R+V`. **Light**: `S<=2` and no axis is 2. **Ordinary**: remaining `S<=4` with `C,R<2`. **Complex**: all other cases. **Exceptional**: a strong eligible configuration has a demonstrated capability gap or failed acceptance for a reasoning reason; the score alone is not enough.

Missing authority, source data, tools, or acceptance evidence can block a slice. Record the exact gap, do not score the absence as a reason to buy stronger reasoning, and continue unrelated eligible work. Split cheap extraction, scripted changes, and visible checks from a separate consequential decision or independent verification when the interface is stable. Preserve dependencies and do not split tightly coupled work merely to get a lower score.

## Select who does the work

Before full research, start from `execution_mode=delegate`. One manager assigns work, owns the shared contract, coordinates integration, and accepts evidence. Workers execute and integrate. Nested delegation requires an explicit assigned role and slice.

Select `execution_mode=primary_only` only after confirming all conditions for the whole goal:

- The primary can perform every necessary slice. Compare requirements with capability evidence and observed failures.
  A known gap in even one slice requires delegation without a failed attempt. Model names, raw rates, and unknowns alone cannot prove a gap.
- The goal is short and self-contained. Expected context is bounded.
  Delegate if research, artifacts, dependencies, or verification require substantial context. Do not invent numerical thresholds.
- There is no substantive stage sequence. A long connected chain requires delegation. Keep it with one worker where scope and permissions permit.
  Inspection, a small patch, and a focused check can support one short local correction.
  Never separate a pending substep from a delegated goal to claim this exception.
- No mandatory separate review, explicit agent request, or other delegation requirement applies.

Use bounded discovery if uncertain; if the exception remains unconfirmed, keep `delegate`. Never start a worker just to route the task. After confirming eligibility, choose optional delegation only when its total cost advantage is supported; otherwise the primary completes and verifies the short goal. Record material cost uncertainty.

In `delegate`, actually start sufficient permitted workers. If a required launch is blocked, stop dependent work; continue independent authorized work within the assigned role. Do not substitute the manager for a blocked worker, change the global model, or expand authority. Reassess when requirements change.

## Find permitted configurations

Filter models and efforts by required modality, tools, account availability, permissions, context, and acceptance. Verify the actual runtime's worker schema and permitted overrides. A model listing is not a successful launch. Use [Codex subagent controls](references/codex-subagents.md) only for Codex; on Dot use its live native tool and keep the main configuration unchanged.

Use these starting candidates when the matrix and runtime support them. Consider the cheapest eligible model first; no model is restricted to one domain. Compare capable candidates by total cost, not the task label alone.

| Slice | First candidate and effort | Move up only when |
| --- | --- | --- |
| Light: extraction, classification, exact replacements, repetitive code edits with a deterministic check | Luna low (medium for modest judgment) | Inputs or acceptance require more than a bounded procedure |
| Visual-first: screenshots, browser checks, layout comparisons, image labeling | Terra low/medium if it has the tools; include focused UI/code fixes when bounded | Substantial development or cross-system diagnosis dominates |
| Ordinary: localized implementation, focused tests, debugging with a known contract | Consider Terra medium for bounded nonvisual code as well as UI, or Luna for deterministic edits; choose Sol low/medium if the cheaper candidate cannot meet acceptance | Multiple interacting states, conflicting evidence, or a stronger capability is required |
| Complex or consequential: migrations, multi-component diagnosis, financial integrity, access rules | Sol high if sufficient; Astra medium/high when evidence or a capability requirement rules out a cheaper configuration | The remaining gap is demonstrated; add independent review when required rather than duplicating the whole task |

For code or tool work use at least `low`; only select supported efforts. Higher effort addresses a depth barrier, not missing evidence or access. Use `xhigh`, `max`, `ultra`, or `persistent` only for a demonstrated need; verify mode support, billing, and any delegation constraints. Effort and billing speed are separate.

Reuse an eligible worker under the manager's continuation rules only if its actual configuration and retained context help the next assignment. Compare warm continuation against a short fresh handoff. Do not raise primary effort because workers run.

## Calculate the forecast

Record date, unit, account, payment mode, speed, and rates for eligible configurations. Split runs by billing mode. Use `unknown` or a supported range for missing inputs, and state the decision impact. Do not invent availability, success probabilities, costs, or savings.

Estimate noncached input, cached input, and billed output separately for the primary and all workers, including descendants.
If input includes cached tokens, use `T_uncached=total_input−T_cached`. Otherwise use the noncached count directly.
Count billed reasoning once in billed output.
Include context transfers, review, integration, and a limited retry reserve. Record assumptions, gaps, and the basis for the reserve.
Do not apply a universal percentage.
With rates per million, use:

`C_run=(T_uncached*P_input + T_cached*P_cached + T_billed_output*P_output)/1e6`

Apply the model, mode, and date speed multiplier only if the base rate excludes speed.
Codex credits have no separate cache-write charge. For API USD, apply the API reference's cache and context rules.
Sum all runs through acceptance, including parallel cost and prior in-scope spend. Keep unknown amounts unknown. Estimate elapsed time on the critical path, including tools, review, and rework.

Exclude options that cannot meet acceptance, access, budget, or mandatory deadlines.
Choose the lowest supported total cost subject to user priorities. Estimate tokens, time, and rework from comparable accepted results, or use a bounded profile and note uncertainty. Equal unit prices do not imply equal task or included-allowance cost.
If candidates have comparable supported total cost and acceptance fit, choose the newer eligible model in the same family (e.g., 6.2 Sol over 6.1 Sol). Prefer an older fit for explicit instructions, availability, required capabilities, deadline, better verified acceptance, or a real budget advantage. For merely overlapping or unknown ranges, prefer stronger evidence or useful time savings; do not invent a tie or measured savings.
Output limits and numerical forecasts do not enforce cost limits.

## Use the forecast before each start

Record class, decisive axes, mode, actual or requested configuration, cost basis, reserve, and acceptance. Before a new or repeated start, confirm required facts and check the remaining work and team forecast against budget and quality requirements. After failure or overrun, record the reason and revise before further starts. A forecast overrun alone is not a new approval requirement.

For a strict user cap, record the unit, accounting scope, reserve, and remaining budget.
Before paid starts, make sure that shared accounting and enforcement can keep the work within that cap.
Per-agent counters and goal token budgets might not include the whole team.
Without shared accounting and enforcement, do not give an assurance of an exact monetary cap.
If you cannot show mandatory cap compliance, stop dependent paid starts until that condition changes.

## Accept and reselect

Use comparable accepted results, not universal rankings. After failure, distinguish insufficient depth or capability from an unclear contract, broken tools or tests, and missing environment. Increase effort for depth or change model for capability; normally change one parameter. Do not retry a proven insufficient configuration or repeat accepted work. Include prior spend, handoff, remaining work, and checks in the updated forecast. Stay within scope and stop dependent paid starts if a sufficient option exceeds a strict cap; ask only for the necessary change.

When giving advice, state the model, effort, role, and decisive reason; give cost basis only if relevant. Do not announce recommendations before routine work. Include model/effort for a roadmap and its steps or for a test being created or changed. Distinguish requested from actually used configuration.
