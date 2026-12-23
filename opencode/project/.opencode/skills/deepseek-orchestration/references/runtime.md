# OpenCode V2 runtime

Use the effective configuration and agent catalog. The package targets OpenCode V2. The bundled macOS CLI v2.6.6 exposes `debug paths config`, `debug agents`, and `run --agent --model provider/model#variant --session`; these commands do not prove a profile or variant was used in an existing session. For a symlinked install verify its target checkout and revision: updating a different clone has no effect. Avoid duplicate skill IDs in global and project config. For provider-specific controls, read the matching provider reference only when needed.

## Model binding

Agent and session model references can select a variant with `#`. The root `model` field keeps the provider and model only. The session can keep an earlier model or variant. Confirm the active setting after selection. Child profiles select their own model and variant.

Put active request fields in a provider, model, or variant `body`. OpenCode V2 preserves `agents.*.request` but the session runner does not send its values. Check the actual catalog for supported variant IDs.

## Subagents and approvals

OpenCode runs children in background child sessions. Use the actual returned session ID. On resume, inspect its state and the artifacts before starting duplicate work. When an idle report arrives, check the handoff against the acceptance criteria. The selected agent has its own effective permissions. Global rules load first and agent rules load later. The last matching rule wins. When merging the package, preserve each project's read, tool, skill and external-directory restrictions in the effective order.

## Token-efficiency boundaries

The package does not enable experimental tool hooks or install plugins for compression, prewarming or telemetry. Do not enable them by default: a hook can alter tool input and output. Use available read-only local tools explicitly when they fit the task. Observe usage from the actual runtime/provider; do not assume the OpenCode cache counters equal direct DeepSeek usage without verifying their mapping. [OpenCode V2 plugins](https://opencode.ai/docs/build/plugins/server/).

## Model resolution

For a model-resolution error, check the selected provider, model ID, variant ID and connection. Before retrying, keep the same authorized provider or obtain authorization for any required provider change.

Sources: [OpenCode variants](https://opencode.ai/docs/models/#variants), [agent request and permissions](https://opencode.ai/docs/agents/), [permission order](https://opencode.ai/docs/permissions/).

## Worker continuation

Choose one route before sending work. Inspect the actual session ID, role, state and model/variant; verify the installed tool supports continuation. A brief or planned owner label is not a live session.

1. **Same slice:** if outcome, ownership, scope, authority and actual configuration still fit, keep its ID and use the same native session. Send only changed inputs, missing facts or the failed criterion and necessary recheck.
2. **Related new slice:** only after the old work is accepted or handed back and the child is idle. Require the same project, compatible checkout and runtime, same role and permission envelope, adequate actual model/variant, settled writes/processes/resource claims, and useful bounded retained context. Compare total cost with a fresh child. Give a **new ID, outcome, scope, inputs and acceptance**; prior assignment grants no authority. Never reuse an author or an agent primed with a verdict as independent reviewer.
3. **Fresh session:** use the suitable native profile for unrelated work, review conflicts, unsafe or uncertain context, or a changed role, permission or variant. Start with the smallest clean context supported and a compact verified handoff. If verified continuation is unavailable, do not claim reuse. If context cannot be safely separated or the required tool is unavailable, identify the blocker.

Do not change a profile on an existing session by prompt. Do not assume a replacement may repeat a pending effect. Prefer native completion to polling unchanged status. Keep appropriate existing active work; do not restart it for model news.
