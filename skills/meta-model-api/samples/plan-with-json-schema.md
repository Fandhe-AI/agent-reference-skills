---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/14_muse_robotics/planner.py
---

# Plan a robot action with a JSON schema

Constrain the reply to an allowlisted plan, then validate it again in code.

## Signature / Usage

```python
PLAN_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "robot_plan",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "skill": {
                    "type": "string",
                    "enum": sorted(ALLOWED_SKILLS),
                },
                "args": {
                    "type": "object",
                    "properties": {
                        "objects": {
                            "type": "array",
                            "items": {
                                "type": "string",
                                "enum": sorted(ALLOWED_OBJECTS),
                            },
                            "minItems": 1,
                            "maxItems": 3,
                            "uniqueItems": True,
                        },
                    },
                    "required": ["objects"],
                    "additionalProperties": False,
                },
                "narration": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 160,
                },
            },
            "required": ["skill", "args", "narration"],
            "additionalProperties": False,
        },
    },
}
```

```python
    response = active_client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": request},
        ],
        response_format=PLAN_RESPONSE_FORMAT,
    )
    content = response.choices[0].message.content
    if not isinstance(content, str):
        raise TypeError("Muse Spark did not return a text plan.")
    return validate_plan(json.loads(content))
```

Validation in code:

```python
def validate_plan(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        raise TypeError("The model response must be a JSON object.")
    if set(value) != {"skill", "args", "narration"}:
        raise ValueError("The plan must contain only skill, args, and narration.")

    skill = value["skill"]
    args = value["args"]
    narration = value["narration"]
    if not isinstance(skill, str) or skill not in ALLOWED_SKILLS:
        raise ValueError(f"Unsupported skill: {skill!r}")
    if not isinstance(args, dict) or set(args) != {"objects"}:
        raise ValueError("args must contain only objects.")

    objects = args["objects"]
    if not isinstance(objects, list) or not 1 <= len(objects) <= 3:
        raise ValueError("objects must contain one to three colors.")
    if any(
        not isinstance(item, str) or item not in ALLOWED_OBJECTS for item in objects
    ):
        raise ValueError("objects may contain only red, green, and blue.")
    if len(objects) != len(set(objects)):
        raise ValueError("objects must not contain duplicates.")
    if not isinstance(narration, str) or not 1 <= len(narration) <= 160:
        raise ValueError("narration must be a short, non-empty string.")

    return {
        "skill": skill,
        "args": {"objects": list(objects)},
        "narration": narration,
    }
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `json_schema.strict` | `True` |
| `enum`, `minItems`, `maxItems`, `uniqueItems` | Restrict skills and objects |
| `minLength`, `maxLength` | Bound the narration |

## Notes

- Keep the code-side validation: it is the gate before anything reaches the robot.
- `ALLOWED_SKILLS`, `ALLOWED_OBJECTS`, `SYSTEM_PROMPT`, `MODEL`, `active_client`, and `request` come from `planner.py` (imports are not shown). It sends the prompt with the `system` role.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/14_muse_robotics/planner.py (commit a734562; retrieved 2026-12-23)

## Related

- [Structured output](../references/chat-completions/structured-output.md)
