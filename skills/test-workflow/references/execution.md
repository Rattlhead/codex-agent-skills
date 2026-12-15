# Test Execution

## Set time limits

- Set a limit for startup and readiness. Wait until the readiness check succeeds before you start tests that depend on it. If the limit expires first, report a startup timeout as an infrastructure failure and give the test counts. Set a limit for each test when the runner supports it. Check which setup and cleanup the runner includes in that limit. Bound any work that it excludes.
- Set a hard wall-clock deadline for the group. Reserve time inside it for cleanup and report collection. Stop test work when the reserve begins. Use an outer control that can enforce the deadline if the runner does not respond to cancellation. Keep the CI job cap later than the group deadline.
- Use observed durations and a margin for variation under the expected load. If there are no measurements, use a provisional limit and record elapsed time on the first run. For example, an isolated test that usually finishes in 1–2 seconds can start with a 5-second limit if the measured setup, test, and cleanup fit. Set startup and group limits from their own costs.
- If the runner can show meaningful progress, use a separate idle threshold and define its action, such as a diagnostic snapshot. Keep the original hard deadline throughout the run and any retry within it. Output and status refreshes do not move that deadline.

## Show progress and save evidence

1. Use the runner's native events or reports. Track test start and end events with the test ID and status. For a parallel run, track active IDs, last completion, and failures by worker. Track setup, test, and cleanup phase and attempt when the runner exposes them. Mark a test as failed only when the runner reports failure. On a timeout or crash, give the last known active IDs and mark the outcome as incomplete if the test result is unknown.
2. Limit console output. Flush a short progress snapshot at a bounded interval while work continues. Include elapsed time, counts, a bounded list of active test IDs with worker and phase, and the last completed test ID when available. Skip periodic updates for runs that end before the first interval. For failures, show each ID and a short cause once. If output reaches its limit, show the omitted count and the report path.
3. Use the project's run directory or a unique local path. For a managed run, save stdout, stderr, structured results, and useful artifacts as available. Flush the event history separately from the console summary. Record test ID, worker, attempt, phase, start and end times, and status as available. Protect the directory and redact sensitive data during capture. Apply the project's retention, access, and artifact size limits. Record any truncation. When asked for verbose details, use the relevant part of this run's saved evidence first.
4. If the runner has no live case events, show the best available level, such as a file, suite, or worker. Label it. If case results are available only at the end, give that limit. Prefer native features and existing project hooks. Add a wrapper or dependency only when a required capability has a demonstrated gap.

## Stop and report

On timeout, record the phase, active IDs or best available level, last completed ID, elapsed time, and which limit expired. Attribute a timeout to a test only when its own limit expired or the runner identifies it. If the group deadline expired, report other active tests as interrupted or unknown. Request cancellation if supported. Within the cleanup allowance, preserve partial reports and stop only processes owned by the run, including its child processes. Mark cleanup as unconfirmed if ownership is uncertain or if owned processes remain active. Give the paths to partial reports. Report process shutdown failure and report capture failure separately from the test result.

Keep the event log independent of the diagnostic log. If diagnostic capture fails, keep draining runner output without printing it. Preserve available events and results. Report the failed artifact and cause once. If required evidence is lost, mark acceptance incomplete even if the runner passes.

Preserve the runner's exit status through logging and report processing. If the deadline expires or the runner never starts, report the supervisor outcome and any available runner exit status. Distinguish assertion failure, timeout, cancellation, and infrastructure failure. Account for selected tests as completed, active at interruption, skipped by the runner, or not started. Count each test once. Distinguish fail-fast from a policy that continues independent tests. Report zero selected or executed tests explicitly. A successful process exit does not prove that the expected tests ran.

Use saved evidence first. Retry only when an identified transient infrastructure condition or a specific evidence gap justifies it. Limit attempts and keep the original result. A passing retry does not remove a previous failure.

## Runner examples

- Bazel can show concise progress and give the path to failed-test logs with `--test_output=summary`. Its target progress does not guarantee live case-level events. Check the effect of output options on parallel execution. [Bazel commands and options](https://bazel.build/docs/user-manual)
- Playwright Reporter has test start and end hooks. Playwright also has distinct timeout controls for a test, a fixture, and the full run. Check which work each control covers. [Playwright Reporter](https://playwright.dev/docs/api/class-reporter), [Playwright timeouts](https://playwright.dev/docs/test-timeouts)
- In MSTest, cooperative cancellation signals the test to stop. The test must handle that signal. A timeout alone does not guarantee that the work stops. [Microsoft Learn, MSTest execution and control](https://learn.microsoft.com/dotnet/core/testing/unit-testing-mstest-writing-tests-controlling-execution)
- VSTest Blame can save an execution sequence for an aborted run and collect crash or hang dumps. Use runner-specific support and account for sensitive data before you enable dumps. [Microsoft VSTest Blame documentation](https://github.com/microsoft/vstest/blob/main/docs/extensions/blame-datacollector.md)
