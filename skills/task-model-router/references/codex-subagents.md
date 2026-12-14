# Codex subagent capabilities

## Subagent availability

Observation date: **2026-12-14**. Source: `list_agent_models` in the observed runtime.
Before each assignment, use the actual tool schema, override permissions, and account access. This table records listed overrides. Actual launches are unverified.

| Model ID or group | Override in observed runtime | Reasoning effort | Automatic selection |
| --- | --- | --- | --- |
| `gpt-6.3-astra` | Listed | low, medium, high, xhigh, max, ultra, persistent | Candidate |
| `gpt-6.2-sol` | Listed | low, medium, high, xhigh, max, ultra | Candidate |
| `gpt-6.2-astra` | Listed | low, medium, high, xhigh, max, ultra | Fallback or demonstrated fit |
| `gpt-6.1-terra`, `gpt-6.1-sol`, `gpt-6-astra` | Listed | low, medium, high, xhigh, max, ultra | Terra: candidate. Sol and Astra: fallback |
| `gpt-6-luna` | Listed | low, medium, high, xhigh, max | Candidate |
| `gpt-6-sol` | Listed | low, medium, high, xhigh, max, ultra | Explicit request only |
| `gpt-5.6-luna` | Listed | low, medium, high, xhigh, max | Explicit request only |
| Other model IDs | Not listed | Unverified | Require current tool evidence |

If the actual schema lists permitted model IDs or efforts, keep those limits.
If it does not list them, find other applicable evidence of support in the actual tool and environment.
A parameter with type `string` alone does not prove support for a model ID or effort.
A price table or chat picker does not show tool access or account access.
User policy does not include older generations in automatic selection. This exclusion does not mean technical unavailability.
For a subsequent explicit model request, keep the user's choice. Make sure that the requested model is available.

## Inheritance and follow-up

If overrides are unavailable or disallowed, use supported inheritance only when it meets the requirements. Record the limitation.
Query the live override catalog when available. Model listing alone does not grant media access, tools, or permission to use a mode that can start more agents.
Where `fork_turns` exists, a full `"all"` fork inherits settings and cannot use overrides.
For overrides, use supported `"none"` or numeric forks. Give the worker sufficient context.
Make sure that the tool has the parameters necessary for a proposed change to a follow-up configuration.
