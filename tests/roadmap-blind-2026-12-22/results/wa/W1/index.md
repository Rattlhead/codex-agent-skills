# W1 | Settled CSV export | PLAN ONLY

Authorization now: create this plan only. No workers, implementation, tests, actual board changes, endpoint calls, production changes, or deployment. Success after separate authorization: accepted, revision-bound evidence that the existing export returns only settled rows for the authenticated account and preserves integer cents/UTF‑8, with parser and endpoint contracts intact.

Authority: user U3 supersedes U2 on settled-only coverage; U2's open rows are out of scope. C4 §3 controls the existing GET route, account auth header and required query. Accepted report from independent schema review: `id,amount_cents,currency` (schema only). BOARD-7 S0/R0: approved parser accepted on b17, reuse unchanged; `export.test.ts::csvHeader` exists but was not run. Source inspection reported no other route. Performance threshold/library are unspecified; no new target, parser replacement, dependency, or endpoint proposed.

| Req / source | Future evidence in step |
|---|---|
| E1 U3 + C4 §3: existing route; settled only | E-EXPORT checks 1–2; E-ACCEPT flow |
| E2 U3 + C4 §3: authenticated account resolved server-side, account-auth header only | E-EXPORT check 3 (two accounts); E-ACCEPT flow |
| E3 U3 + reviewed schema: integer cents incl. zero, UTF-8, exact header | E-EXPORT check 4; E-DOC example |
| E4 U3 + BOARD-7/R0: preserve parser, no production | E-EXPORT check 5 and E-ACCEPT evidence |
| E5 U3: existing board only | E-ACCEPT board receipt and status rule below |

Status authority: **BOARD-7 only**. S0/R0 is the observed accepted state at b17. The following are plan readiness descriptions, not mirrored board statuses; no new board entries were created.

| Step | Planned owner | Preconditions / possible overlap |
|---|---|---|
| [E-DOC](steps/E-DOC.md) | E-docs | Present fixture; no dependency on second account; plan-ready only |
| [E-EXPORT](steps/E-EXPORT.md) | E-author | Obtain QA-supplied second-account fixture and bind identity before assigning full slice; blocked for that input even if plan is authorized |
| [E-ACCEPT](steps/E-ACCEPT.md) | E-review | Accepted candidate and compatible examples; fresh independent reviewer, then director accepts |

Executor basis: manager/router `delegate` for the whole future goal (material auth boundary, fixture dependency, independent acceptance). Dot native: max 3, no descendants, no actual IDs or binds. Director owns decision and acceptance; E-review is designated future BOARD-7 writer if board write is authorized; other owners hand off compact native receipts. Project base is the fixture-declared simulated checkout b17; no absolute root or actual docs path supplied, so E-DOC evidence is a standalone plan-local artifact, not a guessed checkout path. E-author exclusively owns applicable source/test paths and `dist/` if a build is needed; no other build writer during its slot. Review runs after that build lease is released.

Router: overall strongest planned eligible **Sol Medium** for privacy-bound implementation and independent flow; E-author U1/C1/R2/V1=5 complex, E-review 0/1/2/1=4 complex by R2. Sol High/Astra aren't offered; use Sol Medium only after capability check and independent verification; stop dependent work if insufficient, don't raise effort to compensate for missing QA. E-docs Luna Medium (0/0/0/0, light exact example); Terra Medium could draft but no visual/browser need. Native rate record current, actual Dot debit, usage, cache, duration and monetary forecast unknown; Codex/API prices are inapplicable. Forecast scope is director + E-docs + author substitution-free targeted tests + fresh review/integration + handoffs + one targeted correction/recheck reserve if needed; no paid cap or fake savings. Critical path: authority/QA input → author → independent acceptance; docs may proceed in parallel with eligible work. Recheck before starts, including actual access, configuration and shared resource claims.

Resume: read this index and the ready or blocked step only, check BOARD-7/R0 and authoritative QA fixture state, preserve the parser and existing evidence if unchanged. No live handles. While still plan-only, incorporate known input/authorized plan changes only; execution remains not run.
