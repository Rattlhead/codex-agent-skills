# OpenCode model and budget routing

## Select mode by the whole goal

Start substantial work in `delegate`. Use `primary_only` only if the **whole** goal is short, self-contained and bounded, the current primary can do and check every part, there is no substantive stage sequence, and no mandatory delegation or independent review applies. A brief remaining step does not change a delegated goal into a short one. Do not launch a worker just to classify work. Mode selection is separate from PLAN ONLY, REVIEW and RESUME.

## Fit the slice and current environment

Score uncertainty, coupling, error impact and verification gap from 0 (bounded/known) to 2 (material/high). Light: sum at most 2 and no axis at 2. Ordinary: remaining sum at most 4 with coupling and impact below 2. Otherwise complex. Exceptional needs an evidenced gap in a strong eligible configuration, not merely a score. Prefer the lowest sufficient total cost through acceptance. Confirm the actual provider, available profiles, tools, modality, variant, context and permissions. Model listing does not prove a successful launch. Missing data, authority, tools or approval do not justify stronger reasoning. Block only affected work.

| Need | Starting profile | Change only if |
| --- | --- | --- |
| Bounded extraction, classification, mechanical edits with deterministic checks | `deepseek-flash-low-worker` | The task needs judgment or deeper reasoning |
| Ordinary implementation or analysis, or visual work with required tools | `deepseek-flash-worker` | A demonstrated depth or capability gap remains |
| Difficult reasoning or multi-stage work still suited to Flash | `deepseek-flash-max-worker` | An eligible alternative has a supported acceptance/total-cost advantage |
| Text-only need with a specific capability reason or stronger comparable accepted evidence | `deepseek-pro-worker` | Pro is ineligible or a capable cheaper profile is supported |
| Independent artifact review / nontrivial in-scope decision | `deepseek-reviewer` / `deepseek-decision` | Required actions exceed read-only permission; assign checks to a permitted owner |

Actual profile mappings and permission constraints are in the installed configuration. See [direct DeepSeek details](deepseek.md) for variants, modalities and provider failures. Pro is not a universal escalation, and missing web, browser or shell access is not fixed by an effort increase. Before retrying, distinguish insufficient depth/capability from an unclear contract, broken test/tool, or missing environment. Change only what addresses the verified gap, and retain unrelated proof. Do not replace adequate active work merely for a newer model.

## Scout → Fixer

For an unclear defect where separation saves total work, separate bounded discovery from correction: assign the Scout a no-edit inspection, authorized reproduction and evidence-based handoff (revision, affected paths/symbols, failed criteria, exact check, gaps). Prefer `deepseek-flash-low-worker` only for mechanical discovery; use a capable existing profile for judgment. The low worker is not a permission-enforced read-only profile; when that boundary is required, use the read-only reviewer where its tools suffice, otherwise apply an effective project permission boundary or flag the gap. Assign the Fixer the bounded correction and verification with the lowest sufficient worker variant. Do not start extra workers for simple tasks, duplicate discovery, or reuse an author as independent reviewer. Select tests using verified project impact and current failed evidence; a missing map does not prove an unaffected area.

## Estimate before a start

Quote the actual billing surface and unit, rate date, assumptions and decision impact of missing counters. Use [direct DeepSeek rates](rates.md) only for direct API; do not price Go, Console, a gateway, Codex credits or Dot limits from that table. Account for manager, all workers, review, transfers, integration, tool context and limited retries through acceptance. Separate cached input, uncached input and billed output; count billed reasoning once. Include prior in-scope cost and compare retained-session benefits with the cost of stale or long context. Unknown is not zero. A rate or model listing is not evidence of savings.

Reassess before new/repeated starts when the task, provider, fit or forecast changes. Before a mandatory paid cap, verify shared accounting and enforcement for all participants; forecasts and per-agent counters do not enforce a team cap. If compliance cannot be demonstrated, stop affected paid starts and continue independent authorized work. Report recommended versus actually used model/variant separately.
