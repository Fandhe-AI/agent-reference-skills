# Reinforcement Fine-Tuning (RFT) with a grader

Fine-tune a reasoning model using a programmable grader that scores each candidate response, instead of fixed correct answers; the model is optimized toward high-scoring outputs.

> **Shut down (December 15, 2026):** the self-serve fine-tuning API and the Fine-tuning dashboard tab are no longer available. `/v1/fine_tuning/jobs` (and subpaths) returns HTTP 410, so jobs can't be created or looked up and job history is gone. Existing fine-tuned models (list them with `GET /v1/models`) keep serving inference until their base model shuts down. The procedure below is kept as historical reference. Source: https://developers.openai.com/api/docs/deprecations (retrieved 2026-12-23).

```jsonl
{"messages":[{"role":"user","content":"Do you have a dedicated security team?"}],"compliant":"yes","explanation":"A dedicated security team follows strict protocols for handling incidents."}
{"messages":[{"role":"user","content":"Have you undergone third-party security audits or penetration testing in the last 12 months?"}],"compliant":"needs review","explanation":"The policy does not explicitly mention undergoing third-party security audits or penetration testing."}
```

```bash
curl https://api.openai.com/v1/fine_tuning/jobs \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
  "training_file": "file-2STiufDaGXWCnT6XUBUEHW",
  "validation_file": "file-4TcgH85ej7dFCjZ1kThCYb",
  "model": "o4-mini-2025-04-16",
  "method": {
    "type": "reinforcement",
    "reinforcement": {
      "grader": {
        "type": "multi",
        "graders": {
          "explanation": {
            "name": "Explanation text grader",
            "type": "score_model",
            "input": [
              {"role": "user", "type": "message", "content": "Score 0-1 how well the model answer matches the reference.\nReference: {{item.explanation}}\nModel Answer: {{sample.output_json.explanation}}"}
            ],
            "model": "gpt-4o-2024-08-06"
          },
          "compliant": {
            "name": "compliant",
            "type": "string_check",
            "reference": "{{item.compliant}}",
            "operation": "eq",
            "input": "{{sample.output_json.compliant}}"
          }
        },
        "calculate_output": "0.5 * compliant + 0.5 * explanation"
      },
      "response_format": {
        "type": "json_schema",
        "json_schema": {
          "name": "security_assistant",
          "strict": true,
          "schema": {
            "type": "object",
            "properties": {
              "compliant": {"type": "string"},
              "explanation": {"type": "string"}
            },
            "required": ["compliant", "explanation"],
            "additionalProperties": false
          }
        }
      },
      "hyperparameters": {"reasoning_effort": "medium"}
    }
  }
}'
```

```bash
# Use the fine-tuned model (RFT only supports o4-mini-2025-04-16 as the base)
curl https://api.openai.com/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "ft:o4-mini-2025-04-16:openai::BTz2REMH",
    "input": "What is 4+4?"
  }'
```

## Notes

- This is an OpenAI LLM-evaluation/fine-tuning example; unrelated to a JS/TS test runner's `evals`.
- RFT currently supports only `o4-mini-2025-04-16` as the base model. Unlike SFT, a `grader` assigns a numeric reward instead of matching a fixed correct answer.
- Base-model shutdown (deprecations page (https://developers.openai.com/api/docs/deprecations)): `o4-mini-2025-04-16` and `ft-o4-mini-2025-04-16` were scheduled to shut down on October 23, 2026 (date passed as of 2026-11-14; still listed on the deprecations page fetched 2026-11-14). The official RFT guide this example comes from is no longer published as of 2026-11-14.
- Source: https://developers.openai.com/api/docs/llms.txt (fetched 2026-11-14; the RFT guide is no longer listed)
- Monitor `train_reward_mean` (average reward on the training batch), `valid_reward_mean` (average reward on the validation set, more stable), and `reasoning_tokens_mean` during training.
- The example grader model `gpt-4o-2024-08-06` is scheduled to shut down on 2027-01-14 (deprecations page).
- RFT is a poor fit when the model already scores at the absolute minimum/maximum, or when qualified human experts don't agree on the correct answer.
