# OpenCode skill compatibility inventory

Revision inspected: `f27ee98` (shared content), branch `~/Documents/Codex/2026-10-04/new-chat/outputs/codex-agent-skills-opencode-deepseek`. Static/read-only inspection of nine `skills/*/SKILL.md`; references checked only where they encode runtime/model assumptions. No commands from inspected content were run, no secrets read, no API calls or edits.

## Classification

| Skill | Category | Runtime-sensitive locations / finding |
|---|---|---|
| `plan-agent-work` | Requires explicit native route | `SKILL.md:29–32,46–50,57–59`: expects named manager/router, actual environment, worker launch and execution mode. `47–49` correctly says missing dependency makes plan provisional and blocks dependent execution. Resolve names to the active OpenCode skill/tool catalog, not Codex workers. |
| `root-cause-audit` | Safe universal | `SKILL.md:33–35` says discover only necessary skills and coordinate as needed; no Codex-specific control. Keep the actual environment's permission/tool boundary. |
| `subagent-manager` | Requires explicit native route | `SKILL.md:19–32,35–51`: discovers other skills and requires router/worker launches, owns execution mode and acceptance. Must bind “worker” operations to OpenCode-native subagent/tools and use available schema; do not assume Dot or Codex launch ability. If unavailable, its own blocker rules apply. |
| `task-model-router` | Requires explicit native route | `SKILL.md:12–16,35–54,56–67,71–99`: provider-specific pricing and worker schema. `54` explicitly limits Codex subagent controls to Codex and directs Dot to its native tool, but OpenCode needs its own route/schema; Codex credits/rates must not be assumed for DeepSeek/API. See `references/codex-subagents.md` only on Codex route; do not use for OpenCode. |
| `comprehensive-audit` | Requires explicit native route | `SKILL.md:21,46,51,67–70,84–85,90`: discovery of plan/router/code-verification/manager by installed catalog name; map to actual OpenCode skill catalog and tools. Verification method itself remains domain-specific/universal. |
| `autonomous-decision-agent` | Requires explicit native route | `SKILL.md:19–21,26–28,37–46`: requires a read-only decision child via current manager and explicit authority preflight. Use only OpenCode's actual worker mechanism; do not substitute tool-less text roleplay. |
| `agent-instructions-audit` | Safe universal | `SKILL.md:25–34,44–57,70–75`: explicitly follows actual runtime discovery rules, keeps permissions governing audit, and delegation optional. `71–72` are skill-name lookups; resolve against active catalog if needed. |
| `test-workflow` | Safe universal | `SKILL.md:8–17`: relies on project runner/configuration, not a named provider. Use existing OpenCode/project shell tools and report evidence limits; no special native route required. |
| `task-token-retrospective` | Requires explicit native route | `SKILL.md:28–41,76,85–100`: token counters and task-model-router are runtime-dependent. Use actual OpenCode/provider counters only if available; keep unknown otherwise, and resolve router via active catalog. |

No `SKILL.md` is unconditionally Codex-only. Codex-specific references/controls are conditional, not universal requirements. The primary adaptation risk is discovery and delegation: global skills can be present while their assumed manager/router/worker interface is absent or from another checkout.

## Current global OpenCode skill paths

Observed `~/.config/opencode/skills`:
- `subagent-manager` → `/Users/rattlhead/github/codex-agent-skills/skills/subagent-manager`
- `task-model-router` → `/Users/rattlhead/github/codex-agent-skills/skills/task-model-router`
- Other seven names are also present (six old-checkout symlinks plus `test-workflow` as a real directory); `deepseek-orchestration` is a separate symlink, not a duplicate manager/router.

Therefore the current global directory exposes **one manager name and one router name**, both resolving to the old global checkout, not two same-named entries per skill. The inspected branch's copies are not currently the targets. A branch-local/project skill directory or newly added same-name skill could shadow/duplicate these depending on OpenCode discovery precedence; precedence was not tested here. Avoid loading both versions: make one canonical route explicit and verify which file OpenCode actually resolves before relying on branch-specific behavior.
