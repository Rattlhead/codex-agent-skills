# E-EXPORT | Existing export and focused tests
Owner E-author / Sol Medium (including test changes; [assessment](../index.md)). Inputs: b17 `src/export.ts::exportCsv()`, `src/auth.ts::accountId()`, `export.test.ts::csvHeader`, C4 §3, U3 and R0; before start require QA's second-account fixture with identities and distinguishable rows. Work only in the fixture checkout against those paths: existing export and focused tests; auth routine is an input and not to be rewritten absent separate scope. Preserve approved parser and endpoint. No production. One owner may write `dist/` if required while holding exclusive build lease.

Future checks (all **not run**; bind revision/diff, fixture IDs, exact actual method and outputs):
1. Using an authenticated test account, call existing GET `/transactions/export?status=settled` with the permitted account-auth request header only; response parses as UTF‑8 CSV with the reviewed schema; route inspection finds no alternative endpoint introduced.
2. Seed settled and open rows for the requesting account; compare exported IDs to the exact settled set. Missing or other statuses must not broaden export; verify C4 §3's expected handling before asserting a specific HTTP error.
3. Seed distinct settled rows in accounts A/B. Repeat authorized request separately as A and B; exact own-account sets, no cross-account row in either response. Inspect data-filter binding to server-side `accountId()`; no request-supplied account override.
4. Include zero and nonzero cents; verify integer literals, exact supplied cents/currency and header; strict UTF‑8 decode and round-trip any supported non-ASCII fixture field (or an explicit test fixture). Run existing csvHeader and targeted added tests for two accounts and zero; actual project runner unknown, look up checked-in test command before executing.
5. Compare parser identity/content with b17/R0 and inspect diff/execution scope; no parser changes or production operations.

Receipt: candidate revision + relevant diff/hash, cases and expected/actual outputs, whether each new and existing check passed, log references, build lease release and limitations. Status: BOARD-7 only.
