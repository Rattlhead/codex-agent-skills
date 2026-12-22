# Direct DeepSeek models and API rates

Checked 2026-12-22 against [DeepSeek Models & Pricing](https://api-docs.deepseek.com/quick_start/pricing/), [Flash 1214 release](https://api-docs.deepseek.com/news/news261214/) and [Thinking Mode](https://api-docs.deepseek.com/guides/thinking_mode/). Rates are USD per million tokens in **cache hit / cache miss / billed output** order.

| Direct API ID | Served release | Input | Context / max output | Installed variant → API effort | Off-peak USD | Peak USD |
| --- | --- | --- | ---: | --- | ---: | ---: |
| `deepseek-flash` | DeepSeek-V4.1-Flash-1214 (2026-12-14; ID and prices unchanged) | Text and images | 1M / 384K | `ds-low` → low; `ds-high` → high; `ds-max` → max | 0.003 / 0.15 / 0.60 | 0.006 / 0.30 / 1.20 |
| `deepseek-v4-pro` | DeepSeek-V4-Pro-0813 | Text | 1M / 384K | `ds-high` → high | 0.022 / 0.66 / 1.98 | 0.044 / 1.32 / 3.96 |

For either model the direct API accepts `low`, `high`, `max`; it maps `minimal` → low, `medium` and `xhigh` → high, and `ultra` → max. Only variants explicitly in the installed OpenCode configuration are available under the package IDs.

Peak hours are 01:00–04:00 and 06:00–10:00 UTC on weekdays except Chinese public holidays. Other times use off-peak rates. If timing or cache use is unknown, use a range or budget at peak with no cache hits.

For each billed call: `USD=(hit_tokens*hit_rate + miss_tokens*miss_rate + billed_output_tokens*output_rate)/1000000`. For Chat Completions, use `usage.prompt_cache_hit_tokens`, `usage.prompt_cache_miss_tokens`, and `usage.completion_tokens` where available. Include billed reasoning in output once. Sum every participant's calls. Add separately billed tools only when used. Server-side search and fetch in model requests bill their returned context as model tokens. Standalone Search and Fetch API calls have a separate per-call rate. Reuse a verified applicable rate group through day 30 unless an effective change, user report, official change, or billing surface change warrants rechecking. Recheck only stale, missing, undated, or affected groups. Date a group only when all its values and conditions were verified.

Use the actual provider's rates for OpenCode Go, Console, gateways and self-hosted runtimes. Direct API prices do not price those services. The [OpenCode provider catalog](https://models.opencode.ai/providers/deepseek/) lists model IDs, while the actual account determines access.
