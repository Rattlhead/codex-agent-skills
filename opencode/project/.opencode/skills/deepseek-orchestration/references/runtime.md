# OpenCode V2 and direct DeepSeek

Use the current OpenCode agent catalog and effective configuration. The package uses the direct `deepseek` provider, model IDs `deepseek-flash` and `deepseek-v4-pro`, and Chat Completions request fields. Other endpoints and gateways can expose different IDs, variant controls, and prices. Verify the provider and model before any paid run.

## Reasoning and selection

- The direct API enables thinking with `high` by default. In Chat Completions, `thinking.type` enables or disables it. `reasoning_effort` selects `low`, `high`, or `max`. The API maps `minimal` to `low`, `medium` and `xhigh` to `high`, and `ultra` to `max`.
- The package declares `ds-low`, `ds-high`, and `ds-max` Flash variants. Pro has `ds-high`. These IDs are local to the package. Agent model references select them with `#`. The root `model` field keeps the provider and model only. The session can keep an earlier model or variant, so confirm the active setting after selection. Child profiles select their own model and variant.
- Put active request fields in a provider, model, or variant `body`. OpenCode V2 preserves `agents.*.request` but the session runner does not send its values. Avoid assuming that a Codex effort name is a variant in your OpenCode catalog.
- Prefer comparable successful runs over benchmark extrapolation. Compare the same task and checks, provider, tools, context, effort, token mix, elapsed time and retries. Flash and Pro are alternatives with different capabilities. For example, Flash accepts images and earlier V4.1 Flash led V4 Pro on DeepSWE in DeepSeek's published comparison.

## Subagents and approvals

OpenCode runs children in background child sessions. Use the actual returned session ID. On resume, inspect its state and the artifacts before starting duplicate work. When an idle report arrives, check the handoff against the acceptance criteria. The selected agent has its own effective permissions. Global rules load first and agent rules load later. The last matching rule wins. When merging the package, preserve each project's read, tool, skill and external-directory restrictions in the effective order.

## Provider failures

For a model-resolution error, check the selected provider, model ID, variant ID and connection. Before retrying, keep the same authorized provider or obtain authorization for any required provider change. For an HTTP 429 concurrency error, reduce parallel calls and retry only under current limits. For a Chat Completions 400 about missing `reasoning_content`, verify the client's provider integration preserves the required reasoning state across tool rounds. Reproduce in a minimal authorized session. Do not copy private reasoning into project records or replace protocol state with an agent summary.

Sources: [OpenCode variants](https://opencode.ai/docs/models/#variants), [agent request and permissions](https://opencode.ai/docs/agents/), [permission order](https://opencode.ai/docs/permissions/), [DeepSeek Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode/), [API limits](https://api-docs.deepseek.com/quick_start/rate_limit/), [DeepSeek evaluation](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash#evaluation-results).
