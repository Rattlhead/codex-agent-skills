# Codex subagent capabilities

## Subagent availability

Observation date: **2026-12-02**. Source: the `collaboration.spawn_agent` schema in the observed runtime.
Before each assignment, use the actual tool schema and account access. This table records permitted overrides, not successful launches.

| Model ID or group | Override in observed runtime | Reasoning effort | Automatic selection |
| --- | --- | --- | --- |
| `gpt-6.2-sol`, `gpt-6.2-astra` | Available | low, medium, high, xhigh, max, ultra | Candidates |
| `gpt-6.1-terra`, `gpt-6.1-sol`, `gpt-6-astra` | Available | low, medium, high, xhigh, max, ultra | Terra: candidate. Sol and Astra: fallback |
| `gpt-6-luna` | Available | low, medium, high, xhigh, max | Candidate |
| `gpt-6-sol`, `gpt-5.6-sol`, `gpt-5.6-terra` | Available | low, medium, high, xhigh, max, ultra | Explicit request only |
| `gpt-5.6-luna` | Available | low, medium, high, xhigh, max | Explicit request only |
| Other model IDs | Not listed | Unverified | Require current tool evidence |

If the actual schema lists permitted model IDs or efforts, keep those limits.
If it does not list them, find other applicable evidence of support in the actual tool and environment.
A parameter with type `string` alone does not prove support for a model ID or effort.
A price table or chat picker does not show tool access or account access.
User policy does not include older generations in automatic selection. This exclusion does not mean technical unavailability.
For a subsequent explicit model request, keep the user's choice. Make sure that the requested model is available.

## Inheritance and follow-up

If override support is unknown, use supported inheritance. Record the limitation.
Where `fork_turns` exists, a full `"all"` fork inherits settings and cannot use overrides.
For overrides, use supported `"none"` or numeric forks. Give the worker sufficient context.
Make sure that the tool has the parameters necessary for a proposed change to a follow-up configuration.
