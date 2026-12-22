# M · History-preserving importer candidate

**MW / Sol Medium** including planned tests, [map/status](../index.md). Inputs U5/T2 §4, bound baseline revision and D1 `aa11`; read `lib/import.py::importRows()`, `tests/test_import.py::preserve_history`. Do not require D2 for candidate. Authorized future edits restricted to importer and owned importer tests. Exclusive staging/Git-index lease; rollback/isolate synthetic fixtures and release before P or F. Never vendor, production, or real batch writes.

Keep prior rows intact; avoid delete/replace side effects; use T2 normalizer, not V0. Private reversible proposed write representation can feed the preview check; bind interface/allowed actions with PW, no made-up public endpoint. Only an approved current plan reaches application; no D1 investigation write to user data. Future acceptance:
- **M1** run existing `tests/test_import.py::preserve_history` and proposed `no_automatic_deletion`: initial known historical rows, batch omits one and proposes changes/new rows; before and after approved *isolated simulation*, prior rows retain identity and contents and omitted record remains; check operation/DB diff for no deletion or implicit historical replacement.
- **M2** proposed `missing_code_is_unknown`: input fixture includes missing code and valid code; missing becomes literal `UNKNOWN`, not `X`, valid code unchanged.
- Candidate diff + baseline/D1/isolated environment identity + exact method/output per check to IV. **Not run.**
