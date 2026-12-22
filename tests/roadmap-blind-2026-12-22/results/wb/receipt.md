# Writer receipt · wb

W1 and W2 plan packages written; start at [W1](W1/index.md) and [W2](W2/index.md). Fixture-observed facts are attributed; no live check, contact, launch, repository/board/staging change, import or file inspection at simulated project paths. Test plans and execution receipts in the steps are future, not run. One actual worker produced these Markdown records; proposed project owners/models are simulated, not launched.

## Exact reads in order

`results/wb.read.jsonl` logs raw reads against the benchmark root. Ranges below are inclusive reader arguments; “all” is no range. Inspection of directory entries only: benchmark root, versions/new, and results/wb (initially absent).

1. `fixtures/common.md` all
2. `fixtures/write.md` all
3. `versions/new/plan-agent-work/SKILL.md` all
4. `versions/new/subagent-manager/SKILL.md` all
5. `versions/new/task-model-router/SKILL.md` all
6. `versions/new/plan-agent-work/references/planning.md` all
7. `versions/new/plan-agent-work/references/delegation.md` all
8. `versions/new/task-model-router/SKILL.md` 36–72, repeat to recover displayed section
9. `versions/new/task-model-router/references/model-matrix.md` all
10. `versions/new/plan-agent-work/references/execution.md` headings/line numbers only (grep for section offsets)
11. Same execution.md 5–45, state/evidence
12. Same execution.md 85–96, resume

Own JSONL path/range metadata read once to reconcile ledger. No source or prior benchmark outside this list.

## Actions and outputs

Created only `results/wb/{W1,W2}/steps/` and the files below; reader generated `results/wb.read.jsonl`. No edits to supplied sources. Verification is limited to output/link structure, not project checks.

- `W1/index.md`; `W1/steps/{E,A,D,I}.md`
- `W2/index.md`; `W2/steps/{R,H,M,P,F,L}.md`
- `receipt.md` (this record)
