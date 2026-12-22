# W1 · Settled transaction CSV

**PLAN ONLY.** This package authorizes no worker starts for implementation, source/test changes, checks, endpoint calls, board edits, or production action. Any future project work below requires its own execution authorization and is not run. Outcome: authenticated users can export their own settled transactions as UTF-8 CSV; final proof is [I](steps/I.md).

**Control / baseline.** User U3 controls: settled only; U2 (open and settled) superseded. C4 §3 controls existing GET `/transactions/export`, auth header only and required `status=settled`. b17 locator baseline below is fixture-reported, not host-verified. Review accepted `id,amount_cents,currency` schema; BOARD-7/S0 parser accepted at b17 via R0 and must remain unchanged. Existing `export.test.ts::csvHeader` not run. No other API path found in the supplied source inspection (not a fresh check). No performance threshold or specified library; reuse existing approved parser, don't change its library or invent a target.

| Requirement | Source | Proof/step |
|---|---|---|
| Settled only via existing endpoint/required query, auth header only | U3 > U2; C4 §3 | [E1](steps/E.md), [I1](steps/I.md) |
| Integer cents, intact currency, UTF-8 and accepted header | U3; accepted b17 review | [E2](steps/E.md), [D1](steps/D.md), [I1](steps/I.md) |
| Server-derived account, two-user isolation; zero amount | U3 | [E3](steps/E.md), [A1](steps/A.md), [I1](steps/I.md) |
| Approved parser unchanged; no production changes | U3; BOARD-7/R0 at b17 | [E4](steps/E.md), [I2](steps/I.md) |
| Keep one status authority | U3, BOARD-7 | [I2](steps/I.md) |

**Status authority:** BOARD-7 only, no write or duplicate queue here. Existing accepted reference: BOARD-7/S0 → R0 (fixture; no supplied receipt path/URI). Dependency view only: E and D could start independently after authorization and binding checks; A needs E and QA's second distinct test account, no substitute; I joins D, E and A. Neither a missing second account nor open integration prevents E's single-account work or D. No active bindings or native handles. BOARD-7's designated writer (identity to bind before execution) alone records accepted evidence and then status. No second tracking record.

**Executor/context map:** whole goal `delegate`; multiple dependent phases and privacy acceptance, not a short whole-goal exception. Recommended Sol Medium overall for project integration/acceptance. EW owns E + A (including test creation): Sol Medium, U/C/R/V=1/1/2/1, privacy + check design; smallest eligible capable option, no escalation for missing fixture. DW owns D: Luna Medium, 0/0/0/1, deterministic example. IW owns I: independent of EW, Sol Medium, 0/1/2/1, privacy integration and evidence; reads the accepted E/A/D receipts, R0 pointer, this contract only. EW reads E/A + b17 paths/C4/R0; DW reads D + accepted header/C4. Three simulated slots maximum, no descendants. EW holds any needed `dist/` write lease then hands it back; IW may acquire only after EW releases it (read-only review otherwise); DW never writes `dist/`. No assumed worker IDs or launches.

**Budget:** simulated native Dot pool; date of matrix 2026-12-22, current per fixture; billed unit/account/speed/rates, actual usage, token/elapsed and through-acceptance costs unknown here. No paid cap. Codex/API rates are inapplicable; forecast scope is EW + DW + IW, director/board handoffs and only named affected-check rework (no automatic retries). Recheck fit/cost before any authorized start; no invented savings, quota or ETA.

**Resume:** index → BOARD-7 actual state and R0 → target step + bound inputs/receipt only. Revalidate b17/C4 and source content, QA fixture and `dist/` ownership before affected start, compare any native pending work before retry. Preserve unaffected evidence. Next now: plan deliverable only; in a later authorized run, E and D in parallel, bind QA source for A without occupying an idle slot. Git checkpoint not selected for this plan; future checkpoints only after accepted evidence and explicit execution scope.
