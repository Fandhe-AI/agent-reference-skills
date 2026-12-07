---
source: https://docs.grok.com/developers/sdk/typescript/tools
---

# Function calling and tool call loop

Describe custom functions with JSON Schema, run the requested function in your application, and send its result back to the model.

## Signature / Usage

```typescript
import { type InputItem, type Tool, isFunctionCall, Grok } from '@grok/sdk';

const client = new Grok();
const prompt = 'What is the weather in San Francisco?';
const input: Array<InputItem> = [{ role: 'user', content: prompt }];
const getWeatherTool: Tool = {
  type: 'function',
  name: 'get_weather',
  description: 'Get the current weather for a location.',
  parameters: {
    type: 'object',
    properties: {
      location: { type: 'string' },
    },
    required: ['location'],
    additionalProperties: false,
  },
};

async function getWeather(args: unknown) {
  if (
    typeof args !== 'object' ||
    args === null ||
    !('location' in args) ||
    typeof args.location !== 'string'
  ) {
    throw new Error('get_weather expects a location string');
  }
  return { location: args.location, temperatureC: 18, conditions: 'sunny' };
}

const response = await client.responses.create({
  model: 'grok-4.7',
  input,
  parallel_tool_calls: false,
  tools: [getWeatherTool],
});

const call = response.output.find(isFunctionCall);
if (!call) throw new Error('The model did not call get_weather');
const result = await getWeather(JSON.parse(call.arguments));

const answer = await client.responses.create({
  model: 'grok-4.7',
  input: [
    ...input,
    ...response.toInput(),
    { type: 'function_call_output', call_id: call.call_id, output: JSON.stringify(result) },
  ],
});

console.log(answer.toText());
```

### Tool call loop

```typescript
import { type FunctionToolCall } from '@grok/sdk';

const tools: Array<Tool> = [getWeatherTool];
const handlers: Record<string, (args: unknown) => Promise<unknown>> = {
  get_weather: getWeather,
};

async function runTool(call: FunctionToolCall): Promise<InputItem> {
  let output: unknown;
  try {
    const handler = handlers[call.name];
    if (!handler) throw new Error(`Unknown tool: ${call.name}`);
    output = await handler(JSON.parse(call.arguments));
  } catch (err) {
    output = { error: err instanceof Error ? err.message : String(err) };
  }
  return {
    type: 'function_call_output',
    call_id: call.call_id,
    output: JSON.stringify(output),
  };
}

const loopInput: Array<InputItem> = [
  { role: 'user', content: 'Compare the weather in Paris and Tokyo.' },
];

for (let turn = 0; turn < 10; turn++) {
  const toolRuns: Array<Promise<InputItem>> = [];
  const stream = await client.responses.create({
    model: 'grok-4.7',
    input: loopInput,
    tools,
    stream: true,
  });
  const response = await stream
    .on('text', text => process.stdout.write(text))
    .on('client_tool_call', call => {
      if (call.type === 'function_call') toolRuns.push(runTool(call));
    })
    .done();
  if (toolRuns.length === 0) break;

  const toolOutputs = await Promise.all(toolRuns);
  loopInput.push(...response.toInput(), ...toolOutputs);
}
```

## Notes

- `parallel_tool_calls: false` limits the model to one function call per turn. By default, the model can request several calls at once, which the tool call loop handles.
- Treat function names and arguments as untrusted input. Only dispatch explicitly allowed functions, and validate arguments before running them.
- The loop streams each turn, starts each function call as soon as its arguments complete, passes outputs back alongside `response.toInput()`, stops when a turn produces no function calls, and caps the turn count. It continues the example above and reuses its `client`, `getWeatherTool`, and `getWeather`.
- The `handlers` map restricts which functions the model can call. `runTool()` returns errors as tool output rather than throwing, so the model can recover and a failed tool call does not abort an active stream.
- Function calling guide: https://docs.grok.com/developers/tools/function-calling
- Source: https://docs.grok.com/developers/sdk/typescript/tools (retrieved 2026-12-07)

## Related

- [Shell tool](./shell-tool.md)
- [Built-in tools](./built-in-tools.md)
- [Streaming](./streaming.md)
