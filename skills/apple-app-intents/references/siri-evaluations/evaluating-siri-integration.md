---
source: https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri
---

# Evaluating your app’s integration with Siri

Create conversations to confirm that Siri runs the correct intents from your app, with the parameter values you expect.

## Signature / Usage

Define an evaluation type that conforms to `Evaluation` (Evaluations framework):

```swift
struct QuizExampleEvaluation: Evaluation {
    // The title of the evaluation's report in Xcode.
    let name: String

    // The scenarios to run.
    let dataset: SiriScenarioLoader

    // Grades each scenario against its expectations.
    var evaluators: Evaluators {
        SiriExpectationEvaluator()
    }

    // Runs one scenario through Siri and returns what Siri did.
    func subject(from sample: SiriScenario) async throws -> SiriScenarioSubject {
        try await SiriService.run(scenario: sample)
    }

    // Adds the standard Siri metrics to the report.
    func aggregateMetrics(using aggregator: inout MetricsAggregator) {
        Self.computeSiriMetrics(into: &aggregator)
    }
}
```

Attach it to a Swift Testing test with `.evaluates`:

```swift
@Test(.evaluates(QuizExampleEvaluation(name: "Create a history quiz reminder",
                                       dataset: dataset)))
func createsHistoryQuizReminder() async throws {
    let result = EvaluationContext.current.result
    #expect(result.aggregateValue(.mean(of: .intentsAllPass)) == 1)
}
```

## Notes

- Minimum OS: iOS / iPadOS / macOS / visionOS 27.3. The declarations also list Mac Catalyst, but the availability list gives no Mac Catalyst version.
- Framework import: `SiriEvaluations`; works with the `Evaluations` and `Swift Testing` frameworks.
- Prerequisite: at least one app intent marked callable by Siri with the `tool` trait on its `@AppIntent` macro.
- Evaluations run only in a UI testing target. Starting in Xcode 27.3 you can write UI tests with Swift Testing.
- They don't run in Simulator; you need a physical device with Siri turned on and set up. In iOS and visionOS turn on Developer Mode, then Enable UI Automation in Settings > Developer.
- The app must be installed on the test device and signed by the same development team as the test target.
- Siri performs your intents for real, so use a dedicated test device and fictional data.
- A device runs one scenario at a time: put all evaluation tests in one `.serialized` suite, or turn off parallel testing in the test plan.
- Reset app state inside `subject(from:)` before `run(scenario:)`, for example with a test-only intent.
- `intentsAllPass` passes a scenario only when every `Calls` expectation holds; the mean covers only scenarios that contain a `Calls` expectation. A scenario that can't run has no metrics and doesn't lower the mean.
- Results appear in the Report navigator under Evaluations.
- The framework page notes that the Siri AI developer preview is available on platforms and devices that support Apple Intelligence, and that during the preview the App Intents API and Siri functionality may change. See [Siri AI Developer Preview](../siri-ai-preview/siri-ai-developer-preview.md).
- Source: https://developer.apple.com/documentation/sirievaluations/evaluating-your-apps-integration-with-siri (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations (fetched 2026-12-26)

## Related

- [Scenarios](./scenarios.md)
- [Expectations](./expectations.md)
- [Running and grading](./running-and-grading.md)
- [ToolIntent](../siri-ai-preview/toolintent.md)
