# Direct DeepSeek

Use this reference for the direct `deepseek` provider. The package uses the `deepseek-flash` and `deepseek-v4-pro` model IDs and Chat Completions request fields. Other endpoints and gateways can expose different IDs, variant controls, and prices. Verify the provider and model before any paid run.

## Reasoning and selection

- The direct API enables thinking with `high` by default. In Chat Completions, `thinking.type` enables or disables it. `reasoning_effort` selects `low`, `high`, or `max`. The API maps `minimal` to `low`, `medium` and `xhigh` to `high`, and `ultra` to `max`.
- The package declares `ds-low`, `ds-high`, and `ds-max` Flash variants. Pro has `ds-high`. These IDs are local to the package.
- Prefer comparable successful runs over benchmark extrapolation. Compare the same task and checks, provider, tools, context, effort, token mix, elapsed time and retries. Flash and Pro are alternatives with different capabilities. For example, Flash accepts images and earlier V4.1 Flash led V4 Pro on DeepSWE in DeepSeek's published comparison.

## Provider failures

For an HTTP 429 concurrency error, reduce parallel calls and retry only under current limits. For a Chat Completions 400 about missing `reasoning_content`, verify the client's provider integration preserves the required reasoning state across tool rounds. Reproduce in a minimal authorized session. Do not copy private reasoning into project records or replace protocol state with an agent summary.

Sources: [DeepSeek Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode/), [API limits](https://api-docs.deepseek.com/quick_start/rate_limit/), [DeepSeek evaluation](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash#evaluation-results).
