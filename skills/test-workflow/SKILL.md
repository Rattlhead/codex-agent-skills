---
name: test-workflow
description: Создавать и изменять тесты, группы тестов, средства запуска, лимиты времени и отчёты. Применять для управляемого запуска с видимым ходом и сохранённой диагностикой. Для обычного запуска готового набора используй команду проекта.
---

# Test Workflow

Read the project test instructions and the applicable runner configuration first. Use the runner and conventions that the project already uses.

- If you add or change a test or a test group, read [design.md](references/design.md).
- If you set or change time limits, progress, failure reports, or test execution controls, read [execution.md](references/execution.md).

Select the smallest group that can verify the requested behavior. Run broader checks when the change affects shared behavior or when the project requires them.

Use a finite time budget. Show the current work, the last completed test, and failures at the best level that the runner can verify. Keep the console output short. Save diagnostic details from the same run.

Give the command, the result, the elapsed time, and the paths to relevant reports. Give any limit on the evidence.
