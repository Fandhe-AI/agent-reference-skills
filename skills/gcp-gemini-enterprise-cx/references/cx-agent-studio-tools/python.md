---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/python
---

# Python code tools

Inline Python code can be provided as a tool for a CX Agent Studio agent. The code accepts inputs from the agent and returns a result used in the conversation, so you can implement custom business logic, call public HTTP APIs (or invoke configured OpenAPI, MCP or Integration Connector tools through the `tools` global variable), and get deterministic outcomes.

## Signature / Usage

### Name and description

The tool name and the name of the main function to be called must be the same name in snake case. The function docstring is used as the tool description that is provided to agents, so treat it as an extension of prompting.

### The `context` object

The `context` object of type `ToolContext` is a globally available variable (no import, not a parameter). Available keys:

- `function_call_id`: A unique ID for the specific tool call being executed.
- `user_content`: A dictionary containing the most recent message from the user, including the text and role.
- `state`: A dictionary representing the session state, used to store and retrieve variables that persist across turns in a conversation (user profile, shopping cart contents, and so on).
- `events`: A list of all events in the conversation history up to this point.
- `session_id`: The unique identifier for the entire conversation session.
- `invocation_id`: A unique identifier for the current turn of the conversation.
- `agent_name`: The name of the agent that is executing the tool.

### Deterministic tool masking using `before_model_callback`

The callback checks `_session.get("modality")` and masks out tools not applicable to the active modality (text or voice) before the model generates its response.

The official page says "In your Python tool code, you have access to certain classes and functions that help you write the code" (see the Python runtime reference (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/reference/python)) and that for `context` "You don't need to import it or define it as a parameter"; for `CallbackContext` and `LlmRequest` in this callback, how they become available is not stated in the official docs, so the examples assume the CX Agent Studio Python runtime provides them; `tools` in the next example is a global variable of the runtime; `ces_requests` in the network example is pre-injected in the sandbox (no `requests` import needed).

Not in the official docs: the tool names in the two lists are examples. Replace them with the names of the tools your agent actually has, for each modality; the source's own list of chat and telephony tools differs from the names in this sample (see Notes), and a tool whose name is not in a list stays visible to the model.

```python
def before_model_callback(
    callback_context: CallbackContext, llm_request: LlmRequest
) -> None:
  _session = callback_context.variables.get("_session", {})
  modality = _session.get("modality", "TEXT").upper()

  if modality == "VOICE":
    # Hide visual UI widgets & chat-only tools from the model on voice calls
    for tool_name in ["custom_actions", "plan_builder", "rich_carousel"]:
      llm_request.config.hide_tool(tool_name)
  else:
    # Hide telephony-specific tools on text chat
    for tool_name in ["send_sms_link", "hang_up_call"]:
      llm_request.config.hide_tool(tool_name)
```

### Calling other tools

```python
# Deterministically call another tool from this tool.
# This syntax for OpenAPI spec tool is:
# tools.<tool_name>_<endpoint_name>({tool_args})
res = tools.crm_service_get_cart_information({})
```

### Get last user input

Adapted (not in the official docs): the tool returns `None` when `context.user_content` is missing or has no parts, instead of iterating `context.user_content.parts` unconditionally. The attribute list calls `user_content` a dictionary while the source's sample reads `.parts`, `.role` and `.text` as attributes, and the official docs do not settle which type the runtime passes, so the nested `field()` reads `parts`, `role` and `text` as dictionary keys from a `dict` and as attributes otherwise. The role is checked once before the parts, and only parts that have a `text` are collected, so a message whose first part is audio or an attachment still returns its text. The text parts are joined in their original order (`"".join(...)`) instead of returning only the first one (`user_messages[0]`, with the comment "The most recent message is the first one in the list."), because `user_content` is one message and its parts belong to the same utterance.

```python
from typing import Optional

# Docstrings in tools are important because they are directly
# sent to the model as the description for the tool. You should
# think of docstrings as an extension of prompting. Clear and
# descriptive docstrings will yield higher quality tool
# selection from the model.
def get_last_user_utterance() -> Optional[str]:
  """
  Retrieves the most recent message sent by the user from the conversation history.

  Returns:
    The text of the last user message, or None if no user messages are found.
  """
  # The 'context.user_content' contains the last input data
  # provided by the user.
  # We can filter it to find only the text input from the user.
  def field(value, name):
    if isinstance(value, dict):
      return value.get(name)
    return getattr(value, name, None)

  user_content = context.user_content
  parts = field(user_content, "parts") if user_content is not None else None
  if not parts or field(user_content, "role") != "user":
    return None
  user_messages = [
    field(part, "text") for part in parts
    if field(part, "text")
  ]

  if user_messages:
    # The text parts of the message, in their original order.
    return "".join(user_messages)

  return None
```

### Get and update variables

Language models cannot directly modify session state; state can only be modified by Python tools or callbacks. This tool reads `customer_profile` from `context.state`, adds points, and writes the profile back. Not in the official docs: the `loyalty_points` in this example is demo state that only shows how session state is read and written. Stop before you use it as a real balance or to decide rewards, and do not let a model argument such as `points_to_add` set the amount. In production, derive the amount on the server side from a verified transaction and the caller's permission, and keep the real balance in your system of record. The official docs describe no mechanism for this.

Adapted (not in the official docs): a negative `points_to_add` is rejected before the calculation, because the tool and its docstring only add points, and the new balance is checked before it is assigned and saved. `Field(ge=0)` is checked only when `CustomerProfile` is built, and `profile.loyalty_points += points_to_add` is not validated on assignment, so a negative `points_to_add` would save a negative balance that fails validation on the next load. Also, the tool returns only `{"loyalty_points": ...}` instead of the whole saved profile (`return context.state["customer_profile"]`), so `email` and `plan` are not passed back to the model; the docstring says so. The tool keeps the existing keys of `context.state["customer_profile"]` and saves only the updated `loyalty_points`, so when `customer_profile` was empty, `CustomerProfile`'s defaults (`email`, `plan`) are not stored. Also, only the validated `loyalty_points` is written back into the stored dictionary (`current_profile_data["loyalty_points"] = profile.loyalty_points`) instead of replacing it with `profile.model_dump()`, which keeps only the fields `CustomerProfile` defines and so drops keys that other tools added. The debug `print()` writes a fixed message instead of the customer's updated balance, because the sample's comment says print output shows up in the tracing details.

```python
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

# Using Pydantic defines the expected structure of your state variables. This makes your code more reliable and easier to
# debug.
class CustomerProfile(BaseModel):
  email: Optional[str] = None
  loyalty_points: int = Field(default=0, ge=0) # Must be >= 0
  plan: str = "Standard"

# Docstrings in tools are important because they are directly
# sent to the model as the description for the tool. You should
# think of docstrings as an extension of prompting. Clear and
# descriptive docstrings will yield higher quality tool
# selection from the model.
def update_customer_loyalty_points(points_to_add: int) -> Dict[str, Any]:
  """
  Adds loyalty points to the customer's profile and returns the updated balance.

  Args:
    points_to_add: The number of loyalty points to add to the existing total.

  Returns:
    A dictionary containing the customer's updated loyalty_points.
  """
  # 1. Get the current profile data from the session state.
  # The .get() method safely returns an empty dict if
  # 'customer_profile' doesn't exist.
  current_profile_data = context.state.get("customer_profile", {})

  # 2. Load the data into a Pydantic model for validation and easy access.
  profile = CustomerProfile(**current_profile_data)

  # 3. Perform the business logic.
  # Print statements can be used for debugging and will show
  # up in the tracing details.
  if points_to_add < 0:
    raise ValueError("points_to_add must not be negative")
  new_points = profile.loyalty_points + points_to_add
  if new_points < 0:
    raise ValueError("loyalty_points must not be negative")
  profile.loyalty_points = new_points
  print("Updated loyalty points.")

  # 4. Save the updated data back into the session state.
  # Only loyalty_points is written back, so other keys stay.
  current_profile_data["loyalty_points"] = profile.loyalty_points
  context.state["customer_profile"] = current_profile_data

  return {"loyalty_points": profile.loyalty_points}
```

### External network requests

Adapted (not in the official docs): the official sample passes `json=request_body, headers=headers` to a GET call, but `request_body` and `headers` are never defined in the sample (a `NameError` that the bare `except` would hide and report as `None`); the undefined arguments were removed from the GET call (the commented-out POST example is kept as in the source). The source's `try` / bare `except: return None` is also removed, so errors are raised instead of being returned as `None`: a bare `except` also catches `NameError` (for example a missing `ces_requests`), `KeyboardInterrupt` and `SystemExit`, and the official docs do not name the exceptions that `ces_requests` raises. The docstring's "or None if an error occurs" is changed to match.

```python
from typing import Optional

# Docstrings in tools are important because they are directly sent to the model as the
# description for the tool. You should think of docstrings as an extension of prompting.
# Clear and descriptive docstrings will yield higher quality tool selection from the model.

def get_random_fact() -> Optional[str]:
  """
  Fetches a random fact from a public API.

  Returns:
      A string containing the fact, or None if the response has no text field.
      Errors from the request are raised, not hidden.
  """
  # The 'ces_requests' library is inspired by 'requests', a  standard and powerful way in Python
  # to make HTTP network calls to any external API, just like you would with `curl` or a web browser.
  url = "https://uselessfacts.jsph.pl/api/v2/facts/random"

  # This example calls a public API that is completely open and requires no authentication
  # (like an API key). Many other APIs for services like weather or e-commerce require you
  # to send credentials, often as an API key in the request headers or parameters.
  res = ces_requests.get(url=url)

  # Example POST request
  #res = ces_requests.post(url=url, json=request_body, headers=headers)

  # This is a standard practice with 'ces_requests' to check if the call was successful. It will
  # raise an error for statuses like 404 or 500.
  res.raise_for_status()

  fact_data = res.json()
  return fact_data.get("text")
```

## Notes

- Corrected from the official docs: the original call was `res = ces_requests.get(url=url, json=request_body, headers=headers)` followed by a commented-out `ces_requests.post(url=url, json=request_body, headers=headers)` example; `request_body` and `headers` are not defined anywhere in the sample, so the GET call now passes only `url=url`. The commented-out POST line is kept as in the source; define `request_body` and `headers` before using it.
- Adapted from the official docs: the network sample's `try:` / `except: return None` is removed and the docstring says that errors are raised. The Python language reference says an expression-less `except` clause "matches any exception", and the official docs do not list the exception types of `ces_requests`, so no narrower `except` can be backed. How CX Agent Studio reports an exception raised by a Python tool is not stated in the official docs.
- Source: https://docs.python.org/3/reference/compound_stmts.html#except-clause (expression-less `except`; retrieved 2026-11-22 JST)
- Adapted from the official docs: the last-user-input sample iterates `for part in context.user_content.parts` without checking that `user_content` and its parts are set. In ADK, `user_content` is `types.Content | None` (`google-adk` 2.15.0 `readonly_context.py`) and `Content.parts` is optional (`google-genai` 3.6.1 `types.py`); this is an analogy not confirmed for the CX Agent Studio runtime, so the guard is defensive. The page returns `None` first in that case, as the docstring promises when no user message is found.
- Source inconsistency: the attribute list describes `user_content` as "A dictionary containing the most recent message from the user, including the text and role", while the sample reads it with attribute access (`context.user_content.parts`, `context.user_content.role`); the attribute list is kept as written, and the sample reads the fields through a nested `field()` that accepts either form (dictionary keys or attributes). Which type the CX Agent Studio runtime passes is not stated in the official docs. Checked with Python 3 and a stub `context`: a `dict` (`{"role": "user", "parts": [{"text": "hi"}]}`), an object with the same attributes, `None`, and an empty `parts` list return `"hi"`, `"hi"`, `None` and `None`; parts `[audio, text]` (a first part without `text`, as a `dict` and as an object) return the text of the second part, and a `role` other than `user` returns `None`; parts `["Hello, ", audio, "world"]` return `"Hello, world"`. The empty separator follows `google-genai` 3.6.1, whose response `text` property "Returns the concatenation of all text parts" (`text += part.text`), and `google-adk` 2.15.0's `_extract_text_from_event` (`"".join(part.text or "" for part in event.content.parts if part.text)`). `pyflakes` 4.1.0 reports nothing for the sample except the runtime-provided name `context` ("undefined name 'context'"). `field()` is nested inside the tool function so that the sample adds no other top-level function.
- Adapted from the official docs: the source updates the balance with `profile.loyalty_points += points_to_add` and saves it; Pydantic models do not validate assignment unless `validate_assignment` is set in the model config, so `Field(ge=0)` does not stop a negative result. The page computes `new_points`, raises `ValueError` if it is negative, and only then assigns and saves it. Checked with Python 3 and pydantic 2.13.4 using a stub `context`: an assigned negative value is kept without error and the next `CustomerProfile(**...)` raises `ValidationError`; with the page's code, `points_to_add=-100` raises `ValueError` and the saved profile is unchanged. How CX Agent Studio reports an exception raised by a Python tool is not stated in the official docs. The source also returns the whole saved profile (`return context.state["customer_profile"]`, docstring "returns the updated profile"), which includes `email`; the page returns only `{"loyalty_points": profile.loyalty_points}` and keeps the profile only in session state. Checked with the same stub `context`: the return value is `{'loyalty_points': 15}` and `context.state["customer_profile"]` still holds `email`. The source also saves the profile with `context.state["customer_profile"] = profile.model_dump()` (comment ".model_dump() converts the Pydantic model back to a dictionary."); Pydantic ignores keys the model does not define, so that replaces the stored dictionary and drops keys that other tools added. The page writes only `loyalty_points` back into the dictionary it read (`current_profile_data`). Checked with a stub `context` holding `{"email": ..., "loyalty_points": 5, "tier": "gold"}`: after the update, `tier` is still there and `loyalty_points` is 15. The page also rejects a negative `points_to_add` before the calculation (`ValueError`), since the tool is described as adding points; with a balance of 100, `points_to_add=-30` raises and the saved balance stays 100. The source's `print(f"Updated loyalty points to: {profile.loyalty_points}")` is replaced with `print("Updated loyalty points.")`: the sample's own comment says "Print statements can be used for debugging and will show up in the tracing details.", so printing the balance would copy a customer's account data into the trace.
- Limitations for Python code tools: no private network access (PNA): they cannot directly access private IP addresses or resolve private DNS domains, even if Service Directory is configured; use a tool type that supports private network access (such as OpenAPI or MCP tools) instead. Public internet endpoints are reachable only with the pre-injected `ces_requests` client.
- Sandbox packages: only a curated set of preinstalled libraries (see the Python runtime reference); `pip install`, `requirements.txt` and external PyPI packages aren't supported. Unbundled top-level imports fail validation on **Save**; unbundled imports inside a function body fail at runtime. For third-party packages or custom SDKs, deploy the logic to Cloud Run or Cloud Run functions and expose it as an OpenAPI tool.
- Debugging: client logging libraries such as `google.cloud.logging` aren't in the sandbox; use `print()`. Output appears in the simulator trace (`stdout`) and streams to Cloud Logging when **Enable Cloud Logging** is on in the agent application settings.
- Python code tools support synchronous and asynchronous (Preview) execution, set on the **Advanced** tab or through `executionType` in the API (see [tool.md](./tool.md)).
- The `before_model_callback` example refers to `hide_tool()` or `excluded_tools` on `llm_request.config`; the source describes both, but shows only `hide_tool()`. Telephony tools named in the source: `send_sms_link`, `transfer_call`, `dtmf_input`; chat/visual tools: `custom_actions`, `card_builder`, `rich_carousel`.
- Source inconsistency: the source's prose lists "Chat/Visual tools (interactive UI widgets like `custom_actions`, `card_builder`, `rich_carousel`)" and "Telephony tools (`send_sms_link`, `transfer_call`, `dtmf_input`)", while its sample hides `custom_actions`, `plan_builder`, `rich_carousel` on voice and `send_sms_link`, `hang_up_call` on text. Both are kept as written. None of these names is a system tool on the system tools page (which documents `customize_response` and `end_session`), and the official docs do not say which of them an agent has; they are example names for your own tools.
- `ces_requests` is described as inspired by `requests`. The `_session` global variable and the `ToolContext` class are documented on the Python runtime reference page, outside this scope.
- The Python tool executes code you supply and can make outbound HTTP requests; review any code a model or other person proposes before saving it as a tool.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/python (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [tool.md](./tool.md)
- [open-api.md](./open-api.md)
