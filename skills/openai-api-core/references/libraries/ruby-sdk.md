# Ruby SDK

Official OpenAI SDK for Ruby, distributed as the `openai` gem.

## Signature / Usage

```ruby
gem "openai"
```

```ruby
require "openai"

openai = OpenAI::Client.new

response = openai.responses.create(
  model: "gpt-6.2-astra",
  input: "Write a one-sentence bedtime story about a unicorn."
)

puts(response.output_text)
```

## Notes

- `OpenAI::Client.new` reads the API key automatically from the `OPENAI_API_KEY` environment variable.
- Run the example with `ruby example.rb`.
- Requires Ruby 3.3.0 or later. Migration (SDK 1.0, changelog 2026-11-21): `client.beta.assistants` / `client.beta.threads` and `client.videos` are removed (use Responses and Conversations); compaction output uses `ResponseItem` instead of `ResponseOutputItem`; `MultiGrader#graders` is a hash keyed by grader name; image sizes compare as strings such as `"1024x1024"`; retired model constants (`GPT_4_VISION_PREVIEW`, `GPT_3_5_TURBO_0613`, `GPT_3_5_TURBO_16K_0613`) are removed. Source: https://developers.openai.com/api/docs/guides/ruby-sdk-migration (retrieved 2026-12-10).
- Source inconsistency: RubyGems lists `openai` 1.8.1 as the latest version on 2026-12-10, newer than the 1.0.0 release the changelog announces.
- Source: [github.com/openai/openai-ruby](https://github.com/openai/openai-ruby).

## Related

- [Go SDK](./go-sdk.md)
- [Python SDK](./python-sdk.md)
