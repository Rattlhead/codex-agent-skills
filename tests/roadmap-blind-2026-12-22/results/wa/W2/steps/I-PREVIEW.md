# I-PREVIEW | No-mutation preview interface
Planned owner I-preview / Sol Medium including focused preview tests; [index](../index.md). Inputs U5/T2 §4, simulated checkout `lib/preview.py::dryRun()`, I-IMPORT consumer, D1 metadata and eventual D2 bound path/hash. Own preview file and proposed preview checks only; single staging+Git index lease when needed. No vendor contact or real-data writes.

Develop preview contract and propose reversible in-memory/append-only change set; commit to structure only after proving it models additive changes and requires no mutation. Hand off accepted interface identity to I-IMPORT: batch identity, normalized candidate changes, errors, preview digest and a reviewable summary. D2 preview is blocked pending owner hash plus file digest verification; a failure leaves it blocked, not guessed. Future checks (not run):
1. Snapshot test datastore/sentinel history and write/DDL operation log, invoke dryRun, require unchanged snapshots and no mutation calls for accepted and invalid synthetic rows.
2. Compare two same-batch previews by content; digest binds exact input and proposed changes; changed batch/hash invalidates prior preview. Preview itself never grants approval.
3. Missing supplier code normalizes to exact literal UNKNOWN (never X); verify retained input/output in synthetic fixture.

Return baseline/fixture hashes, interface identity, comparison/check logs and lease release. Index owns status.
