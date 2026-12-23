<!-- source: https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization / last verified: 2026-12-23 -->

# Long-document summarization prompt

Summarize a long legal document into a structured, section-by-section bullet summary with explicit fields to extract.

```python
def summarize_document(
    text, details_to_extract, model="claude-opus-5-6", max_tokens=16000
):
    # Format the details to extract to be placed within the prompt's context
    details_to_extract_str = "\n".join(details_to_extract)

    # Prompt the model to summarize the sublease agreement
    prompt = f"""Summarize the following sublease agreement. Focus on these key aspects:

    {details_to_extract_str}

    Provide the summary in bullet points nested within the XML header for each section. For example:

    <parties involved>
    - Sublessor: [Name]
    // Add more details as needed
    </parties involved>

    If any information is not explicitly stated in the document, note it as "Not specified". Do not preamble.

    Sublease agreement text:
    {text}
    """

    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system="You are a legal analyst specializing in real estate law, known for highly accurate and detailed summaries of sublease agreements.",
        messages=[
            {"role": "user", "content": prompt},
        ],
    )

    return next(block.text for block in response.content if block.type == "text")


sublease_summary = summarize_document(document_text, details_to_extract)
print(sublease_summary)
```

## Notes

- `client` is an `anthropic.Anthropic()` instance, and `document_text` / `details_to_extract` are defined by the caller (the source page defines them in earlier steps). Example values for `details_to_extract`: parties involved, term and rent, special provisions.
- Source: https://platform.claude.com/docs/en/about-claude/use-case-guides/legal-summarization (retrieved 2026-12-23).
- Explicitly define `details_to_extract` — without direction Claude cannot know what to include, and there is no single correct summary.
- `max_tokens=16000` leaves room for thinking, which counts toward `max_tokens` on current models; a small limit can cut the summary off.
- For documents exceeding the context window, use meta-summarization: chunk the document, summarize each chunk, then combine chunk summaries into a final summary.
- For long inputs (20k+ tokens), put the document text above the instructions/query — this can improve response quality up to 30% on complex multidocument inputs. Evaluate summaries with ROUGE-L, contextual embedding similarity, LLM-based grading, or human review (see `eval-rubric-workflow.md`).
