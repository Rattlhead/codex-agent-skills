---
name: docker-workflow
description: Планируй и выполняй работу с Docker и Compose. Проверяй среду, изолируй тестовые запуски и удаляй только подтверждённые временные ресурсы. Используй при запуске контейнеров, диагностике ресурсов и восстановлении после прерывания.
---

# Docker Workflow

Before work, identify the effective Docker context, daemon, and Compose project. Confirm scope and authority. Before a new run, check available resources and the image version and platform. Read [run setup](references/run.md) for setup, capacity, or diagnosis.

For an isolated test run, use a unique run ID and an explicit Compose project name. Label resources with project, environment, owner, purpose, and run ID. Record exact identities and dependencies in a manifest before dependent work. Prefer automatic removal and temporary storage. For test selection, time limits, and reporting, use the applicable project rules and `test-workflow`.

Before any deletion, read [cleanup and recovery](references/cleanup.md). Set up cleanup before creation. Check authority, manifest, live labels, and references. Keep working, production, backup, and unknown resources. Do not use global prune, prefix deletion, or volume removal for a shared Compose project.
