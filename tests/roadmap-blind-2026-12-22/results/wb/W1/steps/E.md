# E · Existing export and owner checks

**EW / Sol Medium** (including tests; [map/status](../index.md)). Future only. Bind b17 `src/export.ts::exportCsv()`, `src/auth.ts::accountId()`, `export.test.ts::csvHeader`, C4 §3, BOARD-7/S0 R0, present fixture. Revalidate current content and resolve incompatible drift before edits. Only listed export/test paths, auth access read-only, no production or parser edits; hold exclusive `dist/` lease if needed. Precondition: separate execution authorization. Second QA account not needed here.

Update the existing export path to select settled rows for server-derived authenticated account only; use accepted CSV schema and existing approved parser. Prepare named targeted cases below (proposed test IDs, no assumed runner).

| Check | Future method and exact expectation | Evidence |
|---|---|---|
| E1 | `settledExportContract`: same account has settled and open rows → with only auth header and `status=settled`, settled row present and open absent. Missing/wrong status must not return an export of open or all rows; enforce C4 without assuming a status code. Unauthenticated request returns no transaction rows. | Request/parsed rows and test output |
| E2 | Run existing `export.test.ts::csvHeader` and planned `csvUtf8CentsAndZero`: accepted header exactly `id,amount_cents,currency`; decode bytes as UTF-8, exercise a non-ASCII supported test value in the CSV/fixture where the data contract permits and verify round trip; input of 0 cents exports numeric text `0`, not blank; nonzero integer cents and original currency code match fixture without scaling or substitution. | Raw bytes + parse/test result |
| E3 | `serverAccountSource`: inspect existing endpoint/filter chain, prove account derives from `accountId()` and is in source selection, not client override or CSV-only filtering; two-account behavioral proof deferred to A. | Revision-bound source/diff locations |
| E4 | Compare parser contents to R0/b17 and scope/diff to authorized files; no parser changes, no new API path or production effect. | Diff/revision and scoped action record |

Outputs: revision-bound implementation and targeted tests for A/I, check evidence above. Record actual environment, fixture identity, content revision/diff and result per check before BOARD-7 acceptance. All checks **not run**.
