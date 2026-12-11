# OpenCode V2 runtime

Use the effective configuration and agent catalog. The package targets OpenCode V2. For provider-specific controls, read the matching provider reference only when needed.

## Model binding

Agent and session model references can select a variant with `#`. The root `model` field keeps the provider and model only. The session can keep an earlier model or variant. Confirm the active setting after selection. Child profiles select their own model and variant.

Put active request fields in a provider, model, or variant `body`. OpenCode V2 preserves `agents.*.request` but the session runner does not send its values. Check the actual catalog for supported variant IDs.

## Subagents and approvals

OpenCode runs children in background child sessions. Use the actual returned session ID. On resume, inspect its state and the artifacts before starting duplicate work. When an idle report arrives, check the handoff against the acceptance criteria. The selected agent has its own effective permissions. Global rules load first and agent rules load later. The last matching rule wins. When merging the package, preserve each project's read, tool, skill and external-directory restrictions in the effective order.

## Model resolution

For a model-resolution error, check the selected provider, model ID, variant ID and connection. Before retrying, keep the same authorized provider or obtain authorization for any required provider change.

Sources: [OpenCode variants](https://opencode.ai/docs/models/#variants), [agent request and permissions](https://opencode.ai/docs/agents/), [permission order](https://opencode.ai/docs/permissions/).
