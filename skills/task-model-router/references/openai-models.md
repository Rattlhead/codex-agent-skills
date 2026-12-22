# OpenAI model selection

For model fit, cost and effort use the canonical [model matrix](model-matrix.md). Prefer comparable accepted local results to general benchmarks. This page holds conditional context, media and sustained-work details.

Check the actual surface before selection. Codex defaults to 272,000 tokens for 6.3 Astra and 500,000 for 6.2 Sol. It supports up to 872,000 for either model through `model_context_window`. The [6.3 Astra API model](https://developers.openai.com/api/docs/models/gpt-6.3-astra) has a 1,050,000-token context window and a 922,000-token input limit. Do not copy API limits into a client or worker estimate.

The Responses API accepts audio input and offers a video understanding tool for 6.3 Astra. Check media access in the target session before assigning it. If needed, use authorized transcripts or frames only when they preserve the acceptance criteria. [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) is a separate Responses API beta. It requires the hosted clock and a 24-hour deadline setting. Omit fixed reasoning effort. The API mode does not support multi-agent. Use the actual client or worker schema for its controls.

Prefer 6.3 Astra for demanding work when both Astra versions qualify and no evidence favors 6.2. Compare expected total cost and time through acceptance. Equal unit rates can yield different total costs. The included allowance is a separate comparison. Prefer 6.2 Sol to 6.1 Sol when both fit and no evidence favors 6.1. Apply the router's eligibility, total-cost, and deadline rules to older models. Do not override them here.
