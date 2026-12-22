# P · Read-only preview and approval binding candidate

**PW / Sol Medium** including planned tests, [map/status](../index.md). Bind U5/T2 §4, D1 `aa11`, baseline and `lib/preview.py::dryRun()`. Inputs/outputs align with MW's stable internal write-plan boundary, check final compatibility at F. Exclusive staging/Git-index lease after MW; preview module and explicitly owned non-overlapping preview tests only (test locator not supplied; agree before edits). No user data writes, deployment or vendor. D2 preview later needs H; candidate uses isolation/D1.

- **P1** proposed `preview_does_not_write`: start with known rows; dry-run shows exact proposed changes and `UNKNOWN` where required; operation trace records no writes and before/after full fixture snapshot equal. Persist only authorized report/receipt separate from import data. Bind preview identity to batch hash, candidate revision and relevant baseline state.
- **P2** proposed `approval_fails_closed`: absent, denied, stale, or wrong batch/preview approval does not reach write path; DB unchanged. Changed batch/preview/state invalidates prior authorization and requires fresh preview/decision. Only exact explicit owner approval can permit proposed writes; not obtained by executing a test.
- Evidence: before/after and write trace, owner-gate simulation result, preview identity, exact revision/D1/fixture. **Not run.**
