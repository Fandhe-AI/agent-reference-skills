# Decision Task (experimental)

Evaluates a state (a message, ticket, or serialized document) against typed questions and returns a probability per option, the selected option, a confidence, and a recommendation to act or escalate. One evaluation per question; no text is generated.

## Signature / Usage

```csharp
// Temporary: WinMLRuntime and the other wrapper types in the WinMLSamples.Runtime
// namespaces aren't in the Windows ML package yet. Copy the wrapper files from
// https://github.com/microsoft/WindowsML/tree/main/Samples/Runtime/shared/csharp
// into your project. A future update will include the C# APIs natively.
using WinMLSamples.Runtime;
using WinMLSamples.Runtime.Tasks;

// Load the decision model and create the task on a GPU target.
using WinMLRuntime runtime = WinMLRuntime.Create();
using ExecutionTarget target = runtime.CreateExecutionTarget(
    ExecutionTargetKind.Gpu, ExecutionTargetPreference.Performance);
using Model model = runtime.LoadModelFromPath(modelFolder);
using WinMLTasks tasks = WinMLTasks.Create(runtime);
using DecisionTask task = tasks.Decision.CreateDecisionTaskFromModel(target, model);

// Describe a choice question and evaluate a state against it.
DecisionOption[] options =
[
    new("billing", "A question about an invoice or payment"),
    new("technical", "A problem using the product"),
];
DecisionQuestion question = new()
{
    Kind = DecisionQuestionKind.Choice,
    Instructions = "Which team should handle this support ticket?",
    Options = options,
};
DecisionRequest request = new()
{
    State = "I was charged twice for my subscription.",
    Questions = [question],
};

// A Decider keeps the session on a thread of its own.
await using Decider decider = await Decider.CreateAsync(tasks, task);
using DecisionResult result = await decider.DecideAsync(request, CancellationToken.None);

// Closing the session reports a failure that disposing it would not.
await decider.CloseAsync();

DecisionAnswer answer = result.GetAnswer(0);
float[] probabilities = new float[options.Length];
result.GetProbabilities(0, probabilities);
```

```cpp
// Load the decision model and create the task on a GPU target.
wil::com_ptr<IWinMLModel> model;
RETURN_IF_FAILED(runtime->LoadModelFromPath(modelFolder, nullptr, model.put()));
wil::com_ptr<IWinMLDecisionTaskFactory> factory;
RETURN_IF_FAILED(tasks->QueryInterface(IID_PPV_ARGS(factory.put())));
wil::com_ptr<IWinMLDecisionTask> task;
RETURN_IF_FAILED(factory->CreateDecisionTaskFromModel(
    gpuTarget.get(), nullptr, model.get(), nullptr, task.put()));

wil::com_ptr<IWinMLDecisionSession> session;
RETURN_IF_FAILED(task->CreateSession(session.put()));

// Describe a choice question and evaluate a state against it.
const WINML_DECISION_OPTION options[] = {
    {L"billing", L"A question about an invoice or payment"},
    {L"technical", L"A problem using the product"},
};
WINML_DECISION_QUESTION question{};
question.kind = WINML_DECISION_QUESTION_KIND_CHOICE;
question.instructions = L"Which team should handle this support ticket?";
question.optionCount = ARRAYSIZE(options);
question.options = options;
const WINML_DECISION_REQUEST request{L"I was charged twice for my subscription.", 1, &question};

wil::com_ptr<IWinMLDecisionResult> result;
RETURN_IF_FAILED(session->Decide(&request, nullptr, result.put()));
WINML_DECISION_ANSWER answer{};
RETURN_IF_FAILED(result->GetAnswer(0, &answer));
float probabilities[ARRAYSIZE(options)]{};
RETURN_IF_FAILED(result->GetProbabilities(0, ARRAYSIZE(probabilities), probabilities));
RETURN_IF_FAILED(session->Close());
```

Python: call `tasks.create_decision_task(target, model)` and `session.decide(state, questions)` with `DecisionQuestion` and `DecisionOption` values.

## Options / Props

### Question kinds

| Kind | Options |
| --- | --- |
| Choice | At least one; each with a unique label and optional description. |
| Score | At least one; option `i` is level `i`, its description states the criterion. |
| Yes/no | None (model's default description of both answers) or exactly two (false, then true). |

A question can set an act threshold from 0 to 1: `ACT` when confidence reaches it, otherwise `ESCALATE`. Without a threshold, `ACT` when the model's act probability is at least 0.5.

### Answer fields

| Field | Meaning |
| --- | --- |
| `selectedOption` | Most probable option (yes/no: 1 means true). |
| `confidence` | Probability of the selected option. |
| `distributionConfidence` | One minus the normalized entropy of the distribution (1 when all on one option, 0 when uniform); not a calibrated probability. |
| `expectedScore` | Expected level for score questions. |
| `actProbability` | Model's estimate that the answer can be acted on. |
| `recommendation` | `ACT` or `ESCALATE`. |

## Notes

- **Experimental**, not supported for production use; requires Windows ML 2.9 experimental or later.
- Takes a published decision model folder (load with `LoadModelFromPath`, then `CreateDecisionTaskFromModel`); compiled for the GPU with the [CGC backend](./cgc-backend.md). Laya is the validated decision model. A CPU target returns `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`.
- The tokenizer is optional: with `nullptr` the Task uses the model's own.
- A state longer than the room a question leaves in the model's sequence is truncated at its end. Pass structured state in serialized text form.
- The first session compiles programs; set `compiledProgramDirectory` to reuse them (see [program cache](./tasks-choose-model-path.md)).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/decision (retrieved 2026-12-23; page updated 2026-11-18)

## Related

- [Task APIs overview](./tasks-overview.md)
- [Choose how a Task runs your model](./tasks-choose-model-path.md)
