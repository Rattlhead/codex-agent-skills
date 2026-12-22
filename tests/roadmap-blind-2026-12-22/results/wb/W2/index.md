# W2 · Preview and approved, history-preserving import

**PLAN ONLY.** No source/test/DB writes, execution workers, tests, vendor contact, or real import. Even later, real import requires explicit owner approval of the exact preview for the verified batch, separately from approving this plan. Outcome: reviewable preview, history-preserving import with no automatic deletion and auditable approval; final proof [F](steps/F.md). Independent read-only report is not gated by D2 or import approval; this plan describes it but does not execute it.

**Authority / source bindings.** U5: preserve historical rows, no automatic deletion, preview and owner approval before any write; T2 §4 overrides V0, so missing supplier code is `UNKNOWN`, never V0's `X`. No vendor contact without owner approval (no contact needed). D1 fixture approved for investigation, SHA `aa11` (given, not checked here); D2 known as a fixture reference, literal locator/hash and approval not supplied in the evidence available here. Owner supplies D2 hash; receive via authorized internal route, verify it against the batch before D2-dependent work, without vendor contact. Baseline locators `lib/import.py::importRows()`, `lib/preview.py::dryRun()`, `tests/test_import.py::preserve_history` are fixture facts; checkout revision, dirty fingerprint and fixture presence must be established before execution. No success inferred. Proposed reversible internal choice: private per-attempt in-memory plan of normalized proposed writes, discarded before approval, tied to stable preview/batch digest on approval; no new storage/schema or interface promise. Reassess only if infeasible; do not invent performance/quality targets.

| Requirement/source | Step and acceptance |
|---|---|
| Preserve history; no automatic deletion, U5 | [M1](steps/M.md), [F2](steps/F.md) |
| Preview read-only and owner approval before write, U5 | [P1–P2](steps/P.md), [F1–F2](steps/F.md), [L1](steps/L.md) |
| Missing code is UNKNOWN, not FAQ X, T2 §4 > V0 | [M2](steps/M.md), [F2](steps/F.md) |
| Independent read-only report, U5 / D1 authorization | [R1](steps/R.md) |
| Correct D2 identity and no unauthorized vendor outreach, fixture/policy | [H1](steps/H.md), [L1](steps/L.md) |

**Sole status authority:** this index; execution status writer is integration owner IV only after a permitted start, receipts first. Present plan states (not check outcomes):

| Step | Planned owner | State and prerequisites |
|---|---|---|
| [R](steps/R.md) | RW | Waiting for execution authorization and actual read-only D1 binding; independent of H/M/P/F/L |
| [H](steps/H.md) | IV | Blocked for D2-dependent work: owner-supplied hash + readable matching batch |
| [M](steps/M.md) | MW | Waiting for authorization, compatible baseline/D1 and shared lease |
| [P](steps/P.md) | PW | Waiting for authorization, compatible baseline/D1 and shared lease after M releases; real D2 preview additionally needs H |
| [F](steps/F.md) | IV | Waiting for compatible M and P evidence, integration lease; isolated D1 checks do not require D2 |
| [L](steps/L.md) | IV | Blocked until H, accepted F, exact current D2 preview, explicit owner approval and authorized target |

**Executor/context map:** `delegate` for whole goal (interconnected import, preview, verification and consequential write; not a short exception). Overall Sol Medium is strongest eligible and recommended within bounded known requirements; require independent review, not stronger unavailable configuration. MW Sol Medium (1/1/2/1) importer contract and tests; PW Sol Medium (1/2/2/1) fail-closed preview/approval and tests; IV Sol Medium (1/2/2/1), independent of both authors, handles input/acceptance and gated integration; RW Luna Medium (0/0/0/1), deterministic D1 report. Context: each owner reads index + own step(s) + referenced contract/accepted receipts; no broad transcript. Workers are planned roles, not actual starts. Three simulated slots, no descendants. M and P are logically independent candidates but cannot concurrently use staging DB or Git index. Reserve both as one exclusive lease in order MW → PW → IV (human-independent R may proceed read-only from D1 in parallel, no shared DB/index). No workers wait in a slot for owner response or lease. Require released lease and compatible content identity at handoff; no unapproved commit.

**Forecast:** native Dot simulation; matrix current 2026-12-22, real Dot billing rate/account/speed, uncached/cached/output counts, cost and elapsed unknown; no paid cap. Include director and MW/PW/RW/IV, handoffs, independent acceptance, and bounded affected-check rework; no automatic retry or invented charge/ETA; revalidate before dispatch.

**Resume:** restore mode and next authorized step from this index; check current checkout/fixture hashes, accepted receipts, lease and live action state. No pending handles or real effects here. In later execution, never replay a pending/ambiguous write; native evidence and safe scope first. Retain unaffected R/D1 evidence if only D2 changes. Next within current scope: plan only; if execution later allowed, start R and M as separate permitted slices without waiting for D2; owner identity/hash request is a future prerequisite, not outreach performed.
