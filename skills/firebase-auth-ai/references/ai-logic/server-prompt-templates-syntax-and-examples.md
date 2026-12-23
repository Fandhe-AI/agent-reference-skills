---
source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/syntax-and-examples
---

# Server prompt template syntax and examples

Server prompt templates (Preview) use a Dotprompt-based format: YAML frontmatter for the model, configuration, schemas and tools, followed by a body with the prompt, system instructions and [Handlebars](https://handlebarsjs.com/guide/) expressions.

## Signature / Usage

The frontmatter between the triple dashes holds the model name and, optionally, model configuration, input validation or an output schema. The body holds the prompt and, optionally, system instructions and input values.

```text
---
model: 'gemini-4-hydrogen'
---

{{role "system"}}
All output must be a clearly structured invoice document.
Use a tabular or clearly delineated list format for line items.

{{role "user"}}
Create an example customer invoice for a customer named {{customerName}}.
```

The client supplies input values in `templateVariables`; see [get started](./server-prompt-templates-get-started.md) for that request.

### Model configuration

```text
---
model: 'gemini-4-hydrogen'
config:
  maxOutputTokens: 200
  stopSequences: ["red"]
---
```

### Thinking configuration

Gemini 3.x and later models (thinking levels):

```text
---
model: 'gemini-4-hydrogen'
config:
  thinkingConfig:
    thinkingLevel: medium
    includeThoughts: true
---
```

Gemini 2.5 models (thinking budgets):

```text
---
model: 'gemini-2.5-flash'
config:
  thinkingConfig:
    thinkingBudget: 1024
    includeThoughts: true
---
```

### Safety settings

```text
---
model: 'gemini-4-hydrogen'
config:
  safetySettings:
    - category: HARM_CATEGORY_HARASSMENT
      threshold: BLOCK_ONLY_HIGH
    - category: HARM_CATEGORY_HATE_SPEECH
      threshold: BLOCK_MEDIUM_AND_ABOVE
---
```

### Control flows

Conditional blocks (`#if`, `else`, `#unless`) and iteration (`#each`) are written in the body.

```text
Create an example customer invoice for a customer named {{customerName}}.

Include entries for each of the following products

{{#each productNames}}
  {{#if @first}}
  Include line items for the following purchases
  {{/if}}
  - {{this}}
{{/each}}

{{#if isVipCustomer}}
Give the customer a 5% discount.
{{/if}}
```

```text
{{#if customerName}}
Hello {{customerName}}
{{else}}
Hello Guest
{{/if}}
```

### Input validation and schema

Basic form, with a default value:

```text
---
model: 'gemini-4-hydrogen'
input:
  default:
    isVipCustomer: false
  schema:
    customerName: string, the customers name  # string, number, and boolean types are defined like this
    productNames?(array, list of products to include in the invoice): string  # optional fields are marked with a ?
    isVipCustomer?: boolean, whether or not the customer is a VIP
---
```

More complex form, with constraints:

```text
---
model: gemini-4-hydrogen
input:
  schema:
    customer:
      type: object
      description: details about the customer
      required: [lastName, address]
      properties:
        firstName:
          type: string
          minLength: 2
          maxLength: 50
        lastName:
          type: string
          minLength: 2
          maxLength: 50
        address:
          type: object
          description: customer's address
          required: [street, city, country]
          properties:
            street:
              type: string
            city:
              type: string
            country:
              type: string
        isVip:
          type: boolean
          description: whether or not the customer is a VIP
    purchases?:
      type: array
      description: list of things the customer purchased
      items:
        type: object
        required: [itemName, sku, cost, quantity]
        properties:
          itemName:
            type: string
          sku:
            type: string
            minLength: 7
            maxLength: 19
            pattern: "^[0-9]{1,3}-[a-zA-Z]{3,10}-[0-9]{1,4}$"
          category:
            enum: ["ELECTRONICS", "APPAREL", "HOME", "MISC" ]
          cost:
            type: number
            minimum: 0
          quantity:
            type: number
            minimum: 1
            maximum: 200
---
```

Fields are then referenced in the body with dotted names:

```text
Create an example customer invoice for a customer.

The customer's address is

{{customer.firstName}} {{customer.lastName}}
{{customer.address.street}}
{{customer.address.city}}
{{customer.address.country}}

{{#each purchases}}
  {{#if @first}}
  Include line items for the following purchaes
  {{/if}}
  - {{quantity}} x {{itemName}} ({{sku}}) @ ${{cost}}, category {{category}}
{{/each}}

{{#if customer.isVip}}
Give the customer a 5% discount.
{{/if}}
```

### Output schema

`format: json` constrains the model to always return JSON that follows the schema.

```text
---
model: gemini-4-hydrogen
output:
  format: json
  schema:
    invoiceId: string
    invoiceFile(object, an invoice file):
      url?: string
      contents: string
      mimeType: string
---
```

```text
---
model: gemini-4-hydrogen
output:
  format: json
  schema:
    title: string  # string, number, and boolean types are defined like this
    subtitle?: string  # optional fields are marked with a ?
    draft?: boolean, true when in draft state
    status?(enum, approval status): [PENDING, APPROVED]
    date: string, the date of publication for example '2024-04-09' # descriptions follow a comma
    tags(array, relevant tags for article): string  # arrays are denoted via parentheses
    authors(array):
      name: string
      email?: string
    metadata?(object): # objects are also denoted via parentheses
      updatedAt?: string, ISO timestamp of last update
      approvedBy?: integer, id of approver
    extra?: any, arbitrary extra data
    (*): string, wildcard field
---
```

### Multimodal input

Basic example (body):

Adapted (not in the official docs): the quotes around the variable names are removed, because quoted values are literal strings.

```text
Describe this image

{{media type=mimeType data=imageData}}
```

Complex example, with URLs and base64-encoded inline data:

```text
---
model: gemini-4-hydrogen
input:
  schema:
    image_urls?(array, urls of external images): string
    inline_images?(array, inline image data):
      type: object
      properties:
        mime_type: string
        contents: string  # inline data must be base64-encoded
---
```

Adapted (not in the official docs): the quotes around `this`, `mime_type`, and `contents` are removed. The fixed URL stays quoted.

```text
{{role "system"}}
Use the following image as the basis for comparisons
{{media url="http://example.com/reference_img.bmp"}}

{{role "user"}}
What do the following images have in common?

{{#each image_urls}}
  {{media url=this}}
{{/each}}

{{#each inline_images}}
  {{media type=mime_type data=contents}}
{{/each}}
```

To test a template with base64 input in the console, enter a JSON object with keys such as `mimeType` (for example `image/png`) and `imageData` (the base64 string).

### Code execution, URL context and Google Search

```text
---
model: 'gemini-4-hydrogen'
tools:
  - codeExecution
---
```

URL context, with validation of user-provided URLs:

```text
---
model: 'gemini-4-hydrogen'
input:
  schema:
    url1:
      type: string
      pattern: '^https?://[\w.-]+\.[a-z]{2,}\S*$'
      maxLength: 100
    url2:
      type: string
      pattern: '^https?://[\w.-]+\.[a-z]{2,}\S*$'
      maxLength: 100
tools:
  - urlContext
---

Compare the ingredients and cooking times from the recipes at {{url1}} and {{url2}}
```

```text
---
model: 'gemini-4-hydrogen'
tools:
  - googleSearch
---
```

### Grounding with Google Maps

```text
---
model: 'gemini-4-hydrogen'
tools:
  - googleMaps
input:
  schema:
    question: string
---

{{role "system"}}
You are a helpful tour guide. Use the Google Maps tool with the provided coordinates to answer the user's question based on their location.

{{role "user"}}
{{question}}
```

The client can optionally pass coordinates and a language code through a `TemplateToolConfig`:

```javascript
// ...

// Initialize the Gemini Developer API backend service.
const ai = getAI(app, { backend: new GoogleAIBackend() });

// Create a `TemplateGenerativeModel` instance.
const model = getTemplateGenerativeModel(ai);

// (Optional) Define a templateToolConfig to configure the Grounding with Google Maps tool.
// You can optionally provide a location's coordinates and/or a language code
// for more relevant and personalized Google Maps results.
const templateToolConfig = {
  retrievalConfig: {
    // Example: Coordinates for New York City
    latLng: {
      latitude: 40.7128,
      longitude: -74.0060
    },
    // Example: Language code for English (US)
    languageCode: 'en-US'
  }
};

// Generate content using your server template ID, inputs, and grounding configuration.
const result = await model.generateContent({
  // Specify a template ID that uses the Google Maps tool.
  templateId: 'TEMPLATE_ID',
  // Provide the values for any input variables required by your template.
  templateVariables: {
    question: 'restaurants near me?',
  },
  // Pass the template-compatible tool configuration.
  toolConfig: templateToolConfig,
});

const response = result.response;
const text = response.text();

// Make sure to comply with the "Grounding with Google Maps" usage requirements
```

## Options / Props

| Frontmatter key | Description |
| --- | --- |
| `model` | Model name |
| `config.maxOutputTokens` | Maximum output tokens |
| `config.stopSequences` | Stop sequences |
| `config.thinkingConfig.thinkingLevel` | Thinking level (Gemini 3.x and later) |
| `config.thinkingConfig.thinkingBudget` | Thinking budget (Gemini 2.5; see Notes) |
| `config.thinkingConfig.includeThoughts` | Include thoughts |
| `config.safetySettings` | List of `category` and `threshold` pairs |
| `input.default` | Values used when the client does not provide them |
| `input.schema` | Validation of client input |
| `output.format` / `output.schema` | Structured JSON output |
| `tools` | Tools the model can use (function declarations, `codeExecution`, `urlContext`, `googleSearch`, `googleMaps`) |

| Syntax | Meaning |
| --- | --- |
| `{{variableName}}`, `{{object.propertyName}}` | Input variable |
| `{{role "system"}}`, `{{role "user"}}` | System instructions, text prompt |
| `{{#if}}`, `{{else}}`, `{{#unless}}`, `{{#each}}` | Conditionals and loops |
| `@first`, `@last` | True on the first or last item of an `#each` block |
| `@index` | Zero-based index of the current element |
| `{{media url=imageUrl}}` | File provided by URL (`imageUrl` is an input variable) |
| `{{media type=mime_type data=contents}}` | Inline file (`mime_type` and `contents` are input variables) |
| `name?` | Optional schema field (also made nullable) |
| `name(array, description)`, `(object, ...)`, `(enum, ...)` | Arrays, objects and enums |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/server-prompt-templates/syntax-and-examples (retrieved 2026-12-23)
- **Preview**: server prompt templates are not subject to any SLA or deprecation policy and may change in backwards-incompatible ways.
- **Important:** review the [not-yet-supported features](./server-prompt-templates-best-practices-and-considerations.md) before you design a template.
- Any Gemini model supported by Firebase AI Logic works, except Gemini Live API models.
- The Web code shows the Gemini Developer API. For the Agent Platform Gemini API, initialize with `new AgentPlatformBackend()` instead of `new GoogleAIBackend()`; the rest of the example is the same.

### Thinking

- Gemini 2.5 models use a thinking budget instead of a thinking level, and Gemini 3.x models support a budget for backwards compatibility.
- Gemini 4.x models do **not** support a thinking budget and return a 400 error if it is set. Setting both `thinkingLevel` and `thinkingBudget` in the same config also returns an error.

### Input and output schemas

- **Important:** always provide input validation. If a variable is used in the prompt and you provide an input schema, the value is required unless the schema marks it optional.
- Input schemas are strongly recommended to help protect against prompt injection. If the client does not pass valid input, the request is rejected with a 400 error.
- Scalar types are `string`, `integer`, `number`, `boolean` and `object`. All properties are required unless marked with `?`; optional properties are also made nullable.
- Conditionals accept only a variable reference: `{{#if isVipCustomer}}` works, `{{#if customer.type == 'vip'}}` does not. A non-boolean variable acts as an "is not null" check.
- Output schemas do **not** yet support constraining the output to a list of enums.
- The official pages do not fully agree. The complex output example here uses a `(*)` wildcard field, while the [best practices page](./server-prompt-templates-best-practices-and-considerations.md) lists wildcard field definitions with `*` as not yet supported. The same page lists the JSON schema specification in frontmatter as not yet supported (OpenAPI only), while the complex input example here uses `type` / `properties` / `required` keywords. Test such templates before you rely on them.

### Media

- Adapted: the official page writes `{{media url="this"}}`, `{{media type="mimeType" data="imageData"}}`, `{{media type="mime_type" data="contents"}}`, and, in its syntax table, `{{media url}}`. The page says that templates use a Dotprompt-based syntax with Handlebars expressions. In [Handlebars](https://handlebarsjs.com/guide/expressions.html#literal-arguments), a quoted hash argument is a literal string, so the model would get the text `this` instead of the URL. The [Dotprompt `media` tests](https://github.com/google/dotprompt/blob/97751971e864662d67bc329911cce9f4dfab378c/spec/helpers/media.yaml) pass variables without quotes.
- Checked with Handlebars 4 only: `url="this"` passes the text `this` to the helper, and `url=this` passes the URL. Not verified on Firebase, so test the template in the console before you use it.

### Tools

- **Important:** do **not** list tools when you initialize the model in client code; list them in `tools` in the template frontmatter.
- For function calling, see [multi-turn interactions](./server-prompt-templates-multi-turn-interactions.md).
- **Important:** a response with "Google Search suggestions" (the `searchEntryPoint` field in `groundingMetadata`) is a grounded result, and you are required to comply with the "Grounding with Google Search" usage requirements, including how you [display it](https://firebase.google.com/docs/ai-logic/grounding-google-search#use-and-display-grounded-result).
- **Important:** a response with a `groundingMetadata` object from Grounding with Google Maps requires you to comply with its usage requirements, including how you display the result. See [service usage requirements](./grounding-google-maps.md).
- Explicit context caches are referenced from a template; see [context caching](./context-caching.md).

## Related

- [Get started with server prompt templates](./server-prompt-templates-get-started.md)
- [Multi-turn interactions](./server-prompt-templates-multi-turn-interactions.md)
- [Best practices and considerations](./server-prompt-templates-best-practices-and-considerations.md)
