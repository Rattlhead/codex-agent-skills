# Direct DeepSeek

Use this reference for the direct `deepseek` provider. The [model and rates matrix](rates.md) lists model IDs, installed variants, supported inputs, context, maximum output and direct prices. Verify the provider and model before any paid run: gateways can expose different IDs, limits, variant controls and prices.

The vendor reports improved long-running coding and parallel tool use in Flash 1214 compared with its predecessor. That does not establish that Flash beats Pro on every task. Prefer comparable accepted work with the same tools, criteria, context, effort, token mix, elapsed time and retries.

## Reasoning and selection

The direct API enables thinking with `high` by default. In Chat Completions, `thinking.type` enables or disables it; `reasoning_effort` selects a supported level. Local `ds-*` variants are not separate model IDs or tariffs. Confirmation of actual variant use requires runtime evidence.

## Cache accounting

Direct DeepSeek context caching is automatic and prefix-based. Use the actual response `usage.prompt_cache_hit_tokens` and `usage.prompt_cache_miss_tokens`; if unavailable, report unknown rather than estimating hits from local token counts. Compare equivalent accepted work, not isolated cache ratios. Do not send cache-warming requests or add OpenAI-specific cache controls. [Context caching](https://api-docs.deepseek.com/guides/kv_cache/) · [Chat Completions usage](https://api-docs.deepseek.com/api/create-chat-completion/).

## Provider failures

For HTTP 429 due to concurrency, reduce parallel calls and retry only under current limits and budget. With thinking and tools, the Chat Completions client must preserve the complete required `reasoning_content` on tool follow-up rounds. A 400 about missing reasoning content is a protocol/client issue to verify in a minimal authorized session, not evidence that stronger reasoning is needed. Do not expose or copy private reasoning into project records, or substitute a summary for protocol state.

Sources: [Flash 1214 release](https://api-docs.deepseek.com/news/news261214/) · [Models & pricing](https://api-docs.deepseek.com/quick_start/pricing/) · [Thinking mode](https://api-docs.deepseek.com/guides/thinking_mode/) · [API limits](https://api-docs.deepseek.com/quick_start/rate_limit/).
