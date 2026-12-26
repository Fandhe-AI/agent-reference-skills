---
source: https://developer.apple.com/documentation/sirievaluations/siriservice
---

# SiriService and SiriExpectationEvaluator

Runs a scenario through Siri and grades what Siri did.

## Signature / Usage

```swift
enum SiriService
static func run(scenario: SiriScenario) async throws -> SiriScenarioSubject

struct SiriExpectationEvaluator
init()
nonisolated(nonsending) func metrics(subject: SiriScenarioSubject, input: SiriScenario) async throws -> [Metric]

struct SiriScenarioSubject
var value: SiriScenarioSubject.ScenarioReport { get }
let siriTranscript: SiriTranscript
```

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

## Notes

- Minimum OS: iOS / iPadOS / macOS / visionOS 27.3.
- `run(scenario:)` works only in a UI test target, on an OS build the Xcode supports. If it can't start it throws; if a run stops partway, completed turns are graded.
- Pass the `sample` that `subject(from:)` receives to `run(scenario:)`; the evaluator throws for a subject run from any other scenario.
- If cleanup in `subject(from:)` fails, record it with `Issue.record` instead of throwing: a throwing `subject(from:)` discards the run.
- Call `computeSiriMetrics(into:)` from `aggregateMetrics(using:)` to show Siri's metrics as summary cards.
- Every non-Apple app a scenario names must be installed and signed by the same team; the test target needs no entitlements of its own.
- An evaluation runs your intents as Siri does for a person, including requests to Private Cloud Compute.
- Source: https://developer.apple.com/documentation/sirievaluations/siriservice (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/siriexpectationevaluator (fetched 2026-12-26)
- Source: https://developer.apple.com/documentation/sirievaluations/siriscenariosubject (fetched 2026-12-26)

## Related

- [SiriTranscript](./siri-transcript.md)
- [Scenarios](./scenarios.md)
