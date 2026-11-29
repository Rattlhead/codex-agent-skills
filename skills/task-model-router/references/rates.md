# Model rate reference

## Codex credits

Unit: Standard purchased credits per 1M tokens.
Source: [official token rates](https://learn.chatgpt.com/docs/pricing#token-rates).
Each date applies only to the values in that model and payment-mode group.

| Model ID | Input | Cached input | Output | Checked |
| --- | ---: | ---: | ---: | --- |
| gpt-6.2-sol | 50 | 2.5 | 250 | 2026-11-29 |
| gpt-6.2-astra | 200 | 10 | 1000 | 2026-11-29 |
| gpt-6-luna | 2.5 | 0.25 | 12.5 | 2026-11-29 |
| gpt-6.1-terra | 25 | 1.25 | 125 | 2026-11-29 |
| gpt-6.1-sol | 50 | 2.5 | 250 | 2026-11-29 |
| gpt-6-sol | 50 | 5 | 250 | 2026-11-29 |
| gpt-6-astra | 250 | 25 | 1250 | 2026-11-29 |

Source: [official speed multipliers and promotion dates](https://learn.chatgpt.com/docs/pricing#speed-multipliers) and [speed eligibility](https://learn.chatgpt.com/docs/agent-configuration/speed).

| Model group | Speed | Purchased credits / eligible PAYG | Included allowance | Checked |
| --- | --- | ---: | ---: | --- |
| All listed models | Standard | ×1 | ×1 | 2026-11-29 |
| GPT-6.2 Astra and Sol | Fast | ×2 | ×2 | 2026-11-29 |
| GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Astra, GPT-6 Sol, and GPT-6 Luna | Fast | ×2 | ×2.5 | 2026-11-29 |
| GPT-6.2 Astra and Sol | Ultrafast | ×3 through 2027-02-28, then ×6 from 2027-03-01 (Pacific time) | ×6 | 2026-11-29 |
| GPT-6 Astra and GPT-6.1 Sol | Ultrafast | ×6 | ×8 | 2026-11-29 |

Use a speed only when the tool and account support it. The promotion applies to eligible overages and eligible Enterprise PAYG. Verify the applicable rate at the scheduled transition.
Purchased-credit rates do not measure included subscription usage. Codex credit billing has no separate cache-write charge.
For Enterprise USD, use the [Enterprise rate card](https://help.openai.com/en/articles/20001415-chatgpt-rate-card-enterprise-token-based-pricing) and agreement. For API USD, use [official API rates](https://developers.openai.com/api/docs/pricing).

## GPT-6.2 API rates

Unit: USD per 1M tokens, Standard speed, short context.
Sources: [OpenAI API pricing](https://developers.openai.com/api/docs/pricing), [Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol), and [Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra).

| Model ID | Input | Cache read | Cache write 30 min | Cache write 12 h | Output | Checked |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| gpt-6.2-sol | 2 | 0.10 | 2.50 | 5 | 10 | 2026-11-29 |
| gpt-6.2-astra | 8 | 0.40 | 10 | 20 | 40 | 2026-11-29 |

For either model, requests with more than 272K input tokens use ×2 for all input and cache rates and ×1.5 for output across the full request. Checked 2026-11-29.
The [cache-write rate](https://developers.openai.com/api/docs/guides/prompt-caching#pricing) replaces the ordinary input rate for those tokens.
For other models, tiers, or endpoint surcharges, use the applicable API rate group. The Codex speed table does not apply to API billing.
