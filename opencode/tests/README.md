# OpenCode branch verification

From the repository root:

```sh
python3 opencode/tests/check_package.py
python3 tests/skill-rule-regressions/check_results.py
```

The first command checks native package layout, internal links, configuration, variant profiles, permission ordering and rate-table structure. It does not validate live parser behavior, provider access, pricing freshness, or agent decisions. The second checks inherited saved Codex traces; it does not execute OpenCode.

For a separate blinded review, give the evaluator the native instructions and [cases](cases.md), without the [expected behaviors](oracle.md). Collect the decision, decisive requirement and locator, proposed check/evidence and limitations per case; compare results separately against the oracle. This is instruction review, not a live OpenCode tool run.

A runtime check needs a separately authorized first call, an isolated fixture project, known effective permissions and exact OpenCode version. Do not use `--auto`, log private reasoning, or pass real secrets. Confirm actual skill-load event and manager model/variant, tool dispatch/result and child session ID. Reconfirm that eligible idle reuse stays on the same child session with a new slice ID, or report that capability unsupported. A static package pass does not substitute for any of those observations.
