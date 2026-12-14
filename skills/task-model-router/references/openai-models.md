# OpenAI model selection

Checked 2026-12-14. Use [Codex model guidance](https://learn.chatgpt.com/docs/models), [model selection](https://learn.chatgpt.com/docs/model-selection), and the [GPT-6.3 Astra release](https://openai.com/index/introducing-gpt-6-3-astra/) as initial evidence of fit. Prefer comparable accepted local results to general benchmarks.

| Model | Initial fit | Limits and selection notes |
| --- | --- | --- |
| GPT-6 Luna | Focused extraction, classification, repeatable edits, and direct checks | Use for bounded work with clear criteria. Avoid broad diagnosis without evidence of fit. |
| GPT-6.1 Terra | Image interpretation, screenshots, browser and desktop work, and routine writing | Use when visual or computer work dominates and the runtime supplies tools. Confirm that it can handle the required reasoning. |
| GPT-6.2 Sol | General coding, writing, analysis, and coordination | Start here for ordinary mixed work. Escalate for demonstrated reasoning gaps or required features. |
| GPT-6.3 Astra | Cross-component diagnosis, difficult engineering, design, research, and sustained multi-stage reasoning | Candidate for source audio or video where the runtime supports it. Standard and Fast are available on supported surfaces. Ultrafast is unavailable. |
| GPT-6.2 Astra | Demanding work when 6.3 is unavailable or a concrete requirement favors 6.2 | Consider Ultrafast on eligible surfaces when latency matters. Use verified task results for compatibility or quality exceptions. |

Check the actual surface before selection. Codex defaults to 272,000 tokens for 6.3 Astra and 500,000 for 6.2 Sol. It supports up to 872,000 for either model through `model_context_window`. The [6.3 Astra API model](https://developers.openai.com/api/docs/models/gpt-6.3-astra) has a 1,050,000-token context window and a 922,000-token input limit. Do not copy API limits into a client or worker estimate.

The Responses API accepts audio input and offers a video understanding tool for 6.3 Astra. Check media access in the target session before assigning it. If needed, use authorized transcripts or frames only when they preserve the acceptance criteria. [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) is a separate Responses API beta. It requires the hosted clock and a 24-hour deadline setting. Omit fixed reasoning effort. The API mode does not support multi-agent. Use the actual client or worker schema for its controls.

Prefer 6.3 Astra for demanding work when both Astra versions qualify and no evidence favors 6.2. Compare expected total cost and time through acceptance. Equal unit rates can yield different total costs. The included allowance is a separate comparison. Prefer 6.2 Sol to 6.1 Sol when both fit and no evidence favors 6.1. Use older models only for an explicit request or a documented availability, compatibility, or quality reason allowed by current policy.
