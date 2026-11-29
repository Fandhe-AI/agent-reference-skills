---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/code-block
---

# Playbook code blocks

Code blocks are optional inline Python code in a playbook that lets you better control agent behavior: functions with special decorators plus utility functions. Use the code block system library to control the agent.

## Signature / Usage

### Inline actions

An inline action has an input and output schema determined by the Python function signature (type annotations and docstring). The LLM is unaware of the implementing code.

```python
@Action
def is_prime(n: int) -> bool:
  """Returns true if n is prime."""
  if not isinstance(n, int) or n < 2:
    return False

  for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
      return False

  return True
```

Reference an inline action in playbook instructions by its name in backticks:

```text
Take the customer's order, and then call the `place_order` action when the
order is ready.
```

### Trigger functions

Adapted (not in the official docs): `@PlaybookStartTrigger` is replaced with `@BeforePlaybookTrigger`, and the `@BeforePlaybookTrigger` / `@BeforeActionTrigger` function names start with an underscore, following the code block system library reference.

```python
# No decorator parameter
@BeforePlaybookTrigger
def _my_playbook_conditional_action():
  respond("How can I help?")

# With a condition decorator parameter
@BeforeActionTrigger('$next-action.name = "search"')
def _my_before_action_conditional_action():
  respond("One moment please")

# Event
@EventTrigger(event="welcome")
def my_welcome_event():
  respond("hi")

# Event with a condition:
@EventTrigger(event="welcome",
              condition="$sys.func.NOW().hours < 10")
def my_good_morning_event():
  respond("Good morning ☕")
```

### Referencing flows, playbooks and tools

```python
add_override(playbooks.troubleshooting, {})
add_override(flows.billing)
add_override(tools.weather_api.get_weather, {"location": "San Francisco"})
```

Flows and playbooks referenced in code must also be referenced in the playbook instructions with the syntax `${RESOURCE_TYPE: my_resource_name}`; for `flows.myflow` and `playbooks.myplaybook`:

```text
${FLOW: myflow}
${PLAYBOOK: myplaybook}
```

### Action overrides

```python
# Assuming remote tool named "dmv" with operationId "search_offices"
# remote tool with only requestBody
add_override(tools.dmv.search_offices,{"address": "95030"})

# remote tool with only parameters
add_override(tools.pets.get_pet, {"id": "123"})

# remote tool with requestBody + parameters:
add_override(tools.pets.create_pet, {"requestBody": {"arg1":"foo"}, "param1": "bar"})

# datastore. Assumes existing datastore tool named "Menu".
add_override(tools.menu.Menu, {"query": "what is the menu"})

# code block action. Assumes another code block @Action my_action.
add_override(my_action)
```

### Calling tools directly

```python
# Assumes existing tool named "DMV" with operationId "search_offices"
# remote tool with only request body.
offices = tools.dmv.search_offices({"address": "95030"})

# remote tool with parameters and request body
offices = tools.dmv.search_offices({"requestBody": {"address":"95030"}, "param1":"foo"})

# datastore actions. Assumes existing datastore tool named "Menu".
data = tools.menu.Menu({"query": "get the menu"})["snippets"]
```

### Match intent

```python
matches = flows.flow1.match_intent(history.last_user_utterance).matches
if matches and matches[0].intent == "some_intent":
  to_country = matches[0].parameters.get("to_country")
  if to_country:
    respond(f"To confirm, you're going to {to_country}, right?")
```

### Read session parameters

```python
state["$session.params.my-param"]
state["$request.session-id"]
```

## Options / Props

### Trigger decorators

| Decorator | Decorator Parameters | Description |
|---|---|---|
| [@EventTrigger](https://docs.cloud.google.com/dialogflow/cx/docs/reference/code-block-system-library#decorator-eventtrigger) | `event: str, condition: str`, where condition is optional | Triggered by an event |
| [@BeforeModelTrigger](https://docs.cloud.google.com/dialogflow/cx/docs/reference/code-block-system-library#decorator-beforemodeltrigger) | `condition: str`, where condition is optional | Triggered every time before the LLM predicts the next action. |
| [@BeforeActionTrigger](https://docs.cloud.google.com/dialogflow/cx/docs/reference/code-block-system-library#decorator-beforeactiontrigger) | `condition: str`, where condition is optional | Triggered every time before the LLM executes an action. |
| [@BeforePlaybookTrigger](https://docs.cloud.google.com/dialogflow/cx/docs/reference/code-block-system-library#decorator-beforeplaybooktrigger) | `condition: str`, where condition is optional | Triggered the first time a playbook is started. |

## Notes

- `add_override` arguments: **Action** (for an inline action `my_function_name`, for a tool action `tools.my_tool_name.my_tool_action`, for a flow action `flows.my_flow_name`) and **Inputs** (optional inputs for the action, such as `{"location": "Omaha"}`).
- Limitations: code blocks can't contain objects that persist data (use tools to persist data and keep state); can't make remote calls directly (for example, no Python requests library; use tools); resource names converted to Python names must be legal Python names; can't write session parameters unless a flow transition takes place.
- Corrected from the official docs: the trigger table lists `@BeforePlaybookTrigger`, but the source's example uses `@PlaybookStartTrigger` and names its functions `my_playbook_conditional_action`, `my_before_action_conditional_action`, `my_welcome_event` and `my_good_morning_event`. The code block system library reference (https://docs.cloud.google.com/dialogflow/cx/docs/reference/code-block-system-library, retrieved 2026-11-28) documents `@BeforeActionTrigger`, `@BeforeModelTrigger`, `@BeforePlaybookTrigger` and `@EventTrigger` (no `@PlaybookStartTrigger`), and says deterministically triggered functions "must start with an underscore" for `@BeforePlaybookTrigger` and `@BeforeActionTrigger`; the example above uses `@BeforePlaybookTrigger` and renames those two functions `_my_playbook_conditional_action` and `_my_before_action_conditional_action`. For `@EventTrigger` the reference says they "should start with an underscore", so the event function names are kept as the source writes them.
- Response overrides: the `respond` global function forces the agent to respond with specific content, similar to action overrides but for agent responses; the source example is `respond("Hello")`.
- Overridden actions run sequentially and their output is available to the LLM; when the queue is empty control returns to the LLM unless an override finishes the turn with `respond` or another turn-completing function.
- Unlike overriding a tool action, when you call a tool directly the LLM cannot access the result.
- Inline-action examples use the **inline-action** tool type in the **Input & Output** section. Use the simulator to debug code block functions; they appear as actions there.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/playbook/code-block (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [playbook.md](./playbook.md)
- [playbook-tool.md](./playbook-tool.md)
