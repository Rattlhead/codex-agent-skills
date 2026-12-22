# OpenAI API rates

## Standard rates

Base Standard short-context USD input/cache-read/output prices are in [model-matrix.md](model-matrix.md); the API-key account and endpoint must support the model. Apply separately verified cache-write rates, not Codex credit rules. The matrix is not an API availability guarantee.

| Model ID | Cache write 30 min | Cache write 12 h | Checked |
| --- | ---: | ---: | --- |
| gpt-6.3-astra | 10 | 20 | 2026-12-22 |
| gpt-6.2-sol | 2.50 | 5 | 2026-12-22 |
| gpt-6.2-astra | 10 | 20 | 2026-12-22 |
| gpt-6.1-terra | 1.25 | 2.50 | 2026-12-22 |
| gpt-6-luna | 0.125 | 0.25 | 2026-12-22 |

Sources: [API pricing](https://developers.openai.com/api/docs/pricing), [6.2 Astra model](https://developers.openai.com/api/docs/models/gpt-6.2-astra). For older model IDs verify the cache-write retention and rates before using them. Unknown is not zero.

For the five models in the cache-write table, requests with more than 272,000 input tokens use ×2 for all input and cache rates and ×1.5 for output across the full request. Checked 2026-12-22.
The [cache-write rate](https://developers.openai.com/api/docs/guides/prompt-caching#pricing) replaces the ordinary input rate for those tokens.

For GPT-6.3 Astra, Fast costs ×2 and Batch costs ×0.5 of the Standard rates for the same context length. GPT-6.3 Astra lacks Ultrafast support. [GPT-6.3 Astra model card](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

For other models, tiers, or endpoint surcharges, use the applicable API rate group. The Codex speed table does not apply to API billing.

## GPT-6.3 Astra audio and video

The Responses API counts approximately 600 context tokens per minute of audio and bills 1,200 input tokens per minute (20 per second). At the Standard short-context rate, a minute of uncached audio input costs $0.0096. The billable count already includes the audio multiplier. Apply the relevant input or cache rate. [Audio understanding](https://developers.openai.com/api/docs/guides/audio-understanding) · [API pricing](https://developers.openai.com/api/docs/pricing)

For video, price sampled frames as image input and processed soundtrack as audio. Include repeated reads and any replayed input, using the applicable cache rate for cache hits. Video understanding has no separate per-call fee. [Video understanding](https://developers.openai.com/api/docs/guides/tools-video-understanding)

## Forecast

For API rates with separate cache-write prices, split input into ordinary input, cache reads, and cache writes by retention period. Charge each token once. In the formula, use only ordinary input for `T_uncached` and add `T_write * P_write / 1e6` for each retention period.
For API long-context pricing, select the rate for each request before you sum run costs. If a forecast can cross the threshold, price both cases. Include applicable billable tool fees.
