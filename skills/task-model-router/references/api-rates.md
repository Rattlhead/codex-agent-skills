# OpenAI API rates

## GPT-6.2 Standard

Unit: USD per 1M tokens, Standard speed, short context.
Sources: [OpenAI API pricing](https://developers.openai.com/api/docs/pricing), [Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol), and [Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra).

| Model ID | Input | Cache read | Cache write 30 min | Cache write 12 h | Output | Checked |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| gpt-6.2-sol | 2 | 0.10 | 2.50 | 5 | 10 | 2026-12-02 |
| gpt-6.2-astra | 8 | 0.40 | 10 | 20 | 40 | 2026-12-02 |

For either model, requests with more than 272K input tokens use ×2 for all input and cache rates and ×1.5 for output across the full request. Checked 2026-12-02.
The [cache-write rate](https://developers.openai.com/api/docs/guides/prompt-caching#pricing) replaces the ordinary input rate for those tokens.
For other models, tiers, or endpoint surcharges, use the applicable API rate group. The Codex speed table does not apply to API billing.

## Forecast

For API rates with separate cache-write prices, split input into ordinary input, cache reads, and cache writes by retention period. Charge each token once. In the formula, use only ordinary input for `T_uncached` and add `T_write * P_write / 1e6` for each retention period.
For API long-context pricing, select the rate for each request before you sum run costs. If a forecast can cross the threshold, price both cases. Include applicable billable tool fees.
