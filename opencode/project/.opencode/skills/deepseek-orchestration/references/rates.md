# Direct DeepSeek API rates

Checked 2026-12-11. USD per million tokens. Source: [DeepSeek Models & Pricing](https://api-docs.deepseek.com/quick_start/pricing/).

| API model | Period | Cache hit input | Cache miss input | Output |
| --- | --- | ---: | ---: | ---: |
| `deepseek-flash` | Off-peak | 0.003 | 0.15 | 0.60 |
| `deepseek-flash` | Peak | 0.006 | 0.30 | 1.20 |
| `deepseek-v4-pro` | Off-peak | 0.022 | 0.66 | 1.98 |
| `deepseek-v4-pro` | Peak | 0.044 | 1.32 | 3.96 |

Peak hours are 01:00–04:00 and 06:00–10:00 UTC on weekdays except Chinese public holidays. Other times use off-peak rates. If timing or cache use is unknown, use a range or budget at peak with no cache hits.

For each billed call: `USD=(hit_tokens*hit_rate + miss_tokens*miss_rate + billed_output_tokens*output_rate)/1000000`. For Chat Completions, use `usage.prompt_cache_hit_tokens`, `usage.prompt_cache_miss_tokens`, and `usage.completion_tokens` where available. Include billed reasoning in output once. Sum every participant's calls. Add separately billed tools only when used. Server-side search and fetch in model requests bill their returned context as model tokens. Standalone Search and Fetch API calls have a separate per-call rate. Recheck a rate group if it is missing, more than 30 days old, or its price or billing conditions change.

Use the actual provider's rates for OpenCode Go, Console, gateways and self-hosted runtimes. Direct API prices do not price those services. The [OpenCode provider catalog](https://models.opencode.ai/providers/deepseek/) lists model IDs, while the actual account determines access. Direct Flash supports images. Direct Pro requires text input.
