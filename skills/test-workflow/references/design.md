# Test Design and Groups

## Design

1. Define the behavior and the condition that makes the test fail. Give each test a stable ID that identifies the scenario. Give parameter cases distinct IDs.
2. Set up known inputs. Control time, seeds, and dependencies when they affect the result. Give concurrent tests separate data and resources, or limit concurrency for a shared resource. Clean up the resources that the test owns.
3. Use the entry point that exercises the contract under test. Assert a result or state change that a caller can observe. Include the expected and actual values in the failure when this is safe. Check a relevant error or boundary when it changes the expected behavior.
4. For a regression, verify that the test detects the defect when a safe reproduction is possible. Then verify the fix. Follow the project instructions for the model and effort recommendation when you create or change a test.

## Groups

Group tests by scope, required resources, and expected elapsed time. State which behavior each group covers, what it needs, and how to select it with the runner. Measure time on the relevant local or CI environment, including shared setup and cleanup. Use the slow end of the observed range to plan the group.

Keep tests that need a service, browser, device, special data, or exclusive access in a group that accounts for that cost. Preserve project names and selectors. Verify that a new selector includes the intended cases and that the required suite still includes them.

For a new or changed group, record its selector, scope, expected environment and elapsed time, and the startup, test, group, and cleanup limits that apply. Use the existing configuration or project instructions.

Bazel is one example of a runner that can express expected resource use and a timeout separately. [Bazel test encyclopedia](https://bazel.build/reference/test-encyclopedia)
