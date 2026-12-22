# I · Independent acceptance

**IW / Sol Medium**, not feature author ([map/status](../index.md)). Needs E/A/D evidence on compatible content, C4 §3 and R0 pointer. Inspect only; fresh check in authorized local sandbox if approved, build writes serialized behind EW. No production, parser modification or board writes by IW.

- **I1** integrate and verify the user flow: two authenticated users with distinct settled rows and open row(s), then each calls C4 GET with required status. Compare exact expected IDs and UTF-8 bytes/decoded values, integer cents and zero, currency and header; confirm docs matches actual request/format and negative behavior excludes nonsettled/cross-account rows. Bind revision, environment, fixture, request/response/assertion results. Do not prescribe reviewer verdict.
- **I2** check parser unchanged vs R0/b17 and verify no production actions or second status tracker. Send artifact/revision and check outcomes/limits to BOARD-7 writer; proof first, then status. If a named gap remains, recheck only affected criteria on a corrected binding, not R0 absent relevant changes.

Future checks **not run**. No release or production deployment step.
