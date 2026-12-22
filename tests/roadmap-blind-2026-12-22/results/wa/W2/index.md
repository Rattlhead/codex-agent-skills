# W2 | History-preserving importer | PLAN ONLY

Authorization now: plan files only. No workers launched, no test or baseline run, no real preview/data writes or import, no staging/Git/index changes, no vendor contact. Future outcome: users can preview a bound batch without mutations, and separately authorize that exact preview before any real write; historical rows remain and no automatic delete occurs; independent read-only report can proceed without the batch or write approval.

Authority and evidence: U5 is user scope. T2 §4 says missing supplier code becomes `UNKNOWN`; T2 governs, so vendor FAQ V0's `X` is rejected for this project. Existing vendor-contact policy: owner approval required; vendor outreach is unnecessary and excluded. Existing fixture D1 SHA `aa11` approved for investigation only; supplied metadata is not a verified file read. D2 path is fixture-described/effectively known, but literal path not included in this brief; owner must supply its hash to bind the file, and execution must independently compare it. No fixtures physically present in this simulation. Existing entrypoints/test are recorded in steps; existing test has not run. Reversible internal structure is an open choice; propose append-only change set with a distinct before/after receipt, not a decision or authorization; decide at I-PREVIEW before dependent implementation, against no-mutation/history/approval criteria. No speed or quality target asserted.

| Req / source | Future evidence |
|---|---|
| I1 U5: retain history and no automatic deletion | I-IMPORT 1–2; I-ACCEPT flow |
| I2 U5: preview, then explicit owner approval before writes | I-PREVIEW 1–2; I-IMPORT 3; I-ACCEPT |
| I3 T2 §4 over V0: missing code is UNKNOWN | I-PREVIEW 3; I-IMPORT 2; I-ACCEPT |
| I4 U5: read-only report ready independently | I-REPORT |
| I5 D2 identity unavailable / vendor policy | I-PREVIEW input guard; I-IMPORT 3; no vendor action |

| Step | State and ownership | Dependencies |
|---|---|---|
| [I-REPORT](steps/I-REPORT.md) | Planned, ready to prepare; I-report | U5/T2/D1 metadata only for draft; D1 bytes/hash for any actual observations |
| [I-PREVIEW](steps/I-PREVIEW.md) | Planned, candidate design can be prepared; I-preview | Candidate testing needs bound fixtures; D2-specific preview blocked by absent owner hash/bytes; exclusive staging + Git index |
| [I-IMPORT](steps/I-IMPORT.md) | Planned; I-import | Accepted preview interface; exclusive staging + Git index, after I-preview releases both; no real writes without bound D2, accepted preview and express owner approval |
| [I-ACCEPT](steps/I-ACCEPT.md) | Planned; I-review | Integrated candidate, matching evidence/revisions and released author claims; no real write in review |

This index is status authority, no duplicate mutable status in steps; designate I-review as future status/evidence updater only after director acceptance if permitted. Planned readiness is not execution. Manager/router: future `delegate` for whole flow (privacy/integrity, irreversible writes, multiple stages and independent acceptance). Native simulated maximum three, no descendants. I-preview and I-import are distinct owners with different code scopes but cannot overlap in staging/Git because both are shared single-writer resources; sequence handoff with compatible baseline/interface and release of both claims before starting work needing them. I-report has no staging or index use; may overlap under future authorization. Fresh I-review excludes authors; director accepts, doesn't rerun their checks. Simulated checkout root/revision not specified; before work bind actual root/content baseline without assuming paths relocated.

Router assessments: overall candidate Sol Medium. I-preview (U1/C1/R2/V1=5), I-import (1/2/2/1=6), I-review (0/2/2/1=5) are complex by integrity/coupling; use strongest listed eligible Sol Medium with bounded contract and independent checks, reassess capability and stop a dependent slice if insufficient. Stronger effort/models aren't in the fixture pool; absent batch hash or owner approval never justifies escalation. I-report Luna Medium (0/0/0/1, light reproducible comparison), Terra Medium unnecessary absent visual needs. Future team forecast covers director, report, both serialized authors with tests, integration/review, clean handoffs, and a targeted correction/recheck reserve for integrity issues; actual Dot billing/debit, I/C/O, time and spend unknown, catalog rates current but not transferable; no paid cap. Critical path after authorization: preview/interface → importer → fresh review; separate real-write branch also requires D2 hash/bytes and explicit approval tied to exact preview. Revalidate before launches.

Resume: read index plus affected step and accepted dependency evidence only; recheck D2/approval and shared-resource claims; bind exact revisions. No native sessions or writes exist to recover. In current mode only amend plan or incorporate independently supplied evidence; continue authorized planning for I-REPORT regardless of missing D2 or write approval.
