---
source: https://deepreview.googleapis.com/$discovery/rest?version=v1
---

# Deep Review API message schemas (deepreview)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/deepreview/`.

### `AnchoredReviewComment`

- A structured review comment anchored to a specific location in the document.
- Version: v1

### `Author`

- Author name components.
- Version: v1

### `CitationMetadata`

- Structured bibliographic metadata for an extracted or retrieved work.
- Version: v1

### `CitationReport`

- Structured citation verification report for a single bibliography reference.
- Version: v1

### `Date`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1

### `DeepReviewRunConfig`

- Configuration options for the multi-agent document review execution pipeline.
- Version: v1

### `Document`

- A document uploaded for automated review. Documents are immutable post-creation; to review a new version, create a new Document.
- Version: v1

### `DocumentLocation`

- A location targeting either a PDF page region/quote or text lines in the document.
- Version: v1

### `DownloadDocumentResponse`

- Response message for downloading a Document's raw content using media download.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DriveSource`

- Configuration for importing a document directly from Google Drive.
- Version: v1

### `DurationRange`

- Estimated wall-clock duration range for a review run.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EstimateReviewCostRequest`

- Request message for estimating what a review would cost.
- Version: v1

### `EstimateReviewCostResponse`

- Response message for estimating what a review would cost and how long it will take on the caller's Gemini API key. Structural guidance fields (`document_token_count`, `estimated_model_calls`, `paid_tier1_estimated_duration`, `paid_tier2_plus_estimated_duration`, and `explicit_caching_supported`) are populated whenever the document can be measured and PAT is configured, even when too few past reviews exist (or the model has no listed price) to compute USD cost percentiles. When USD cost can't be estimated, `low_cost`, `median_cost`, and `high_cost` are unset and `past_review_count` is 0.
- Version: v1

### `FieldComparison`

- Per-field comparison result between extracted and retrieved metadata.
- Version: v1

### `GroundingUrl`

- Web source URL surfaced during Google Search grounding verification.
- Version: v1

### `ListDocumentsResponse`

- Response message for listing Document resources.
- Version: v1

### `ListReviewsResponse`

- Response message for listing Review resources.
- Version: v1

### `Money`

- Represents an amount of money with its currency type.
- Version: v1

### `NormalizedBoundingBox`

- Bounding box in normalized \[0.0, 1.0\] page coordinates (origin top-left).
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `PdfLocation`

- Location anchor within a PDF document.
- Version: v1

### `Result`

- Encapsulates the synthesized output or failure details of a single review execution.
- Version: v1

### `Review`

- An evaluation run of a document.
- Version: v1

### `ReviewSummary`

- Lightweight summary of a Review execution run for display in Document views.
- Version: v1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `TextLocation`

- Location anchor within a plain-text, Markdown, or LaTeX source document.
- Version: v1

### `TextQuoteSelector`

- W3C Web Annotation TextQuoteSelector for resilient text anchoring (see https://www.w3.org/TR/annotation-model/#text-quote-selector for details).
- Version: v1

### `UserQuota`

- Singleton resource representing the authenticated caller's review quota limits, sliding-window usage, and non-expiring bonus credits.
- Version: v1

### Shape of `AnchoredReviewComment`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "bodyMarkdown": "string",
  "citationReport": "CitationReport",
  "commentId": "string",
  "location": "DocumentLocation",
  "severity": "string enum",
  "suggestedEdit": "string",
  "summary": "string"
}
```

### Example `AnchoredReviewComment` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "bodyMarkdown": "",
  "citationReport": {},
  "commentId": "",
  "location": {},
  "severity": "SEVERITY_UNSPECIFIED",
  "suggestedEdit": "",
  "summary": ""
}
```

## Options / Props

### `AnchoredReviewComment` fields

| Field | Type | Description |
|---|---|---|
| `bodyMarkdown` | string | Output only. Detailed markdown explanation of the review comment. |
| `citationReport` | CitationReport | Output only. Optional structured citation verification report when this comment corresponds to a bibliography reference. |
| `commentId` | string | Output only. Unique identifier for the comment within the review. |
| `location` | DocumentLocation | Output only. Polymorphic location in the document where this comment is anchored. |
| `severity` | string enum | Output only. Severity classification of the comment. Values: `SEVERITY_UNSPECIFIED`, `CRITICAL`, `MAJOR`, `MINOR`, `SUGGESTION`. |
| `suggestedEdit` | string | Output only. Optional suggested replacement text or edit for the anchored span. |
| `summary` | string | Output only. Short one-line summary of the review comment. |

### `Author` fields

| Field | Type | Description |
|---|---|---|
| `familyName` | string | Output only. Author family name / surname (or organization name). |
| `givenName` | string | Output only. Author given name / initials. |

### `CitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `authors` | `array<Author>` | Output only. Ordered list of authors. |
| `doi` | string | Output only. Digital Object Identifier (DOI). |
| `journal` | string | Output only. Journal, conference, or venue name. |
| `pages` | string | Output only. Page range or article number. |
| `publicationDate` | Date | Output only. Publication date (month and day left as 0 if just year). |
| `source` | string | Output only. Source database for retrieved metadata (e.g., "openalex", "crossref"). Empty on `extracted_metadata`. |
| `title` | string | Output only. Work title. |
| `urls` | `array<string>` | Output only. URLs associated with the reference. |
| `volume` | string | Output only. Volume identifier. |

### `CitationReport` fields

| Field | Type | Description |
|---|---|---|
| `citationKey` | string | Output only. Generated BibTeX citation key (e.g., "smith2023deep"). |
| `entryType` | string | Output only. BibTeX entry type (e.g., "article", "inproceedings", "misc"). |
| `extractedMetadata` | CitationMetadata | Output only. Metadata parsed from the paper's bibliography entry. |
| `fieldComparisons` | `array<FieldComparison>` | Output only. Per-field comparisons (populated only when `retrieved_metadata` is present). |
| `finalVerdict` | string enum | Output only. Final combined verdict after database lookup and search grounding. Values: `VERDICT_UNSPECIFIED`, `OK`, `MINOR_MISMATCH`, `MAJOR_MISMATCH`, `VERIFIED_BY_SEARCH`, `NOT_FOUND`, `HALLUCINATED`, `SKIPPED`. |
| `firstAuthorFamilyNameMatch` | boolean | Output only. Whether the first author's family name matched between extracted and retrieved metadata. |
| `groundingUrls` | `array<GroundingUrl>` | Output only. Web sources surfaced during Google Search grounding. |
| `lookupVerdict` | string enum | Output only. Verdict from scholarly database lookup (OpenAlex / Crossref) before search grounding. Values: `VERDICT_UNSPECIFIED`, `OK`, `MINOR_MISMATCH`, `MAJOR_MISMATCH`, `VERIFIED_BY_SEARCH`, `NOT_FOUND`, `HALLUCINATED`, `SKIPPED`. |
| `rawReference` | string | Output only. Verbatim reference string extracted from the paper's bibliography. |
| `refNum` | integer (int32) | Output only. 1-indexed bibliography reference number in the paper. |
| `retrievedBibtex` | string | Output only. Formatted BibTeX entry for the verified `retrieved_metadata` when present. Empty when `retrieved_metadata` is absent. |
| `retrievedMetadata` | CitationMetadata | Output only. Metadata retrieved from OpenAlex / Crossref. Populated only when the retrieved work's title matches the extracted title. Omitted when no candidate matches the title so unrelated papers are never displayed as candidates. |
| `searchMethod` | string | Output only. Strategy that produced the scholarly database match (e.g., "doi", "title", "title_author", "autocomplete"). Empty when no title-matching candidate was found. |
| `searchRationale` | string | Output only. Explanation from the Google Search grounding verification step (when run). |
| `searchVerdict` | string enum | Output only. Verdict from Google Search grounding verification (when run). Values: `SEARCH_VERDICT_UNSPECIFIED`, `NOT_HALLUCINATED`, `HALLUCINATED_BY_SEARCH`, `SEARCH_ERROR`. |

### `Date` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `DeepReviewRunConfig` fields

| Field | Type | Description |
|---|---|---|
| `geminiApiKey` | string | Optional. Input only. Developer Bring-Your-Own-Key Gemini API key. When provided, requests are billed to the caller's Gemini API project. Input only; forwarded to the asynchronous review runner in the task payload and never persisted in database records or returned in review resources (see companion field `gemini_api_key_set`, AIP-147). |
| `geminiApiKeySet` | boolean | Output only. Indicates whether a developer Bring-Your-Own-Key Gemini API key was provided for this review run. |
| `model` | string | Optional. The Gemini model identifier to use for the review. If omitted, the server uses its default model. Unsupported values return INVALID_ARGUMENT. |
| `thinkingLevel` | string enum | Optional. Reasoning effort level for model calls in the review pipeline. Defaults to `THINKING_LEVEL_MEDIUM` when omitted or `THINKING_LEVEL_UNSPECIFIED`. Non-`THINKING_LEVEL_MEDIUM` thinking levels require `gemini_api_key` when calling `CreateReview`; otherwise `CreateReview` returns `INVALID_ARGUMENT`. Values: `THINKING_LEVEL_UNSPECIFIED`, `THINKING_LEVEL_LOW`, `THINKING_LEVEL_MEDIUM`, `THINKING_LEVEL_HIGH`. |
| `topology` | string enum | Optional. Review execution topology profile to use. Values: `TOPOLOGY_UNSPECIFIED`, `EXTRA_HIGH`, `HIGH`, `MID`, `LOW`. |
| `userPrompt` | string | Optional. User-provided guidance, focus areas, or custom evaluation instructions passed to the review agents. |

### `Document` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the document was initially created. |
| `displayName` | string | Optional. User-provided display title or filename for the document. |
| `driveSource` | DriveSource | Optional. Reference to a Google Drive file to import. |
| `latestReviewSummary` | ReviewSummary | Output only. Summary of the most recent review run for this document, if any. Populated by `GetDocument` and `ListDocuments`; unset on the document returned by `CreateDocument`, which has no reviews yet. |
| `name` | string | Identifier. Resource name in format `documents/{document}`. |

### `DocumentLocation` fields

| Field | Type | Description |
|---|---|---|
| `pdf` | PdfLocation | Output only. Location within a rendered PDF document. |
| `text` | TextLocation | Output only. Location within a plain-text, Markdown, or LaTeX source document. |

### `DriveSource` fields

| Field | Type | Description |
|---|---|---|
| `fileId` | string | Required. Immutable. The Google Drive file ID (e.g. "1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms"). For Google Drive shortcuts, callers must pass the resolved target file's `file_id` and `resource_key`. |
| `resourceKey` | string | Optional. Input only. Immutable. Resource key (`^[a-zA-Z0-9_-]{1,128}$`) required to access certain older link-shared Google Drive files returned by the Google Drive Picker (for shortcuts, pass the resolved target file's resource key). Never persisted in database records or returned in Document resources (see companion field `resource_key_set`, AIP-147). |
| `resourceKeySet` | boolean | Output only. Indicates whether a resource key was provided for this Drive source. |
| `revisionId` | string | Optional. Input only. Immutable. Importing a specific revision is not currently supported; non-empty values return INVALID_ARGUMENT. |

### `DurationRange` fields

| Field | Type | Description |
|---|---|---|
| `maxDuration` | string (google-duration) | Output only. Upper bound of the estimated review duration. |
| `minDuration` | string (google-duration) | Output only. Lower bound of the estimated review duration. |

### `EstimateReviewCostRequest` fields

| Field | Type | Description |
|---|---|---|
| `review` | Review | Required. The review to estimate, as it would be passed to `CreateReview`. Only its `run_config` is read, and `gemini_api_key` is ignored. |

### `EstimateReviewCostResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentTokenCount` | string (int64) | Output only. Estimated size of the document in tokens (matching the stored `Document.estimated_tokens` used by submission gates when available). |
| `estimatedModelCalls` | integer (int32) | Output only. Planned PAT workflow topology model call budget for the configured depth and enabled modules (including dynamic prompt-writer calls when enabled and 3 progress slots for citation checking; actual citation verification runs additional per-reference lookups). |
| `explicitCachingSupported` | boolean | Output only. Whether explicit context caching applies on Paid Tier Gemini API keys for the configured model and document size, and is reflected in the cost estimate (false when post-launch BYOK analytics show explicit caching is falling back inline; Free-Tier keys do not create explicit caches). |
| `highCost` | Money | The 95th percentile of what comparable past reviews would cost for this document. |
| `lowCost` | Money | The 20th percentile of what comparable past reviews would cost for this document. |
| `medianCost` | Money | The median of what comparable past reviews would cost for this document. |
| `paidTier1EstimatedDuration` | DurationRange | Output only. Estimated wall-clock turnaround range on a Paid Tier 1 Gemini API key (bounded by Paid Tier 1's 1M-2M tokens/min ceilings and retry/spend throttle backoff; single-attempt worker runs cap at 55 minutes until multi-slice continuations are enabled). |
| `paidTier2PlusEstimatedDuration` | DurationRange | Output only. Estimated wall-clock turnaround range on a Paid Tier 2 or Paid Tier 3 Gemini API key (unconstrained up to worker concurrency). |
| `pastReviewCount` | integer (int32) | Number of past reviews the estimate is based on. |

### `FieldComparison` fields

| Field | Type | Description |
|---|---|---|
| `detail` | string | Output only. Human-readable comparison detail (e.g., "extracted=2023, found=2024 (diff=1)"). |
| `fieldKey` | string | Output only. Field key ("title", "authors", "year", "journal", "volume", "pages", "doi"). |
| `match` | boolean | Output only. Whether the extracted and retrieved values matched. |

### `GroundingUrl` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Output only. Source page title or domain. |
| `url` | string | Output only. Source URL. |

### `ListDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<Document>` | The list of Document resources. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if no further pages exist. |

### `ListReviewsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if no further pages exist. |
| `reviews` | `array<Review>` | The list of Review resources. |

### `Money` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

### `NormalizedBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `bottom` | number (float) | Output only. Bottom coordinate in \[0.0, 1.0\]. |
| `left` | number (float) | Output only. Left coordinate in \[0.0, 1.0\]. |
| `right` | number (float) | Output only. Right coordinate in \[0.0, 1.0\]. |
| `top` | number (float) | Output only. Top coordinate in \[0.0, 1.0\]. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `PdfLocation` fields

| Field | Type | Description |
|---|---|---|
| `boundingBoxes` | `array<NormalizedBoundingBox>` | Output only. Normalized bounding boxes \[0.0, 1.0\] relative to page width and height. At most 50 bounding boxes are returned per anchored span. |
| `pageNumber` | integer (int32) | Output only. 1-indexed page number within the PDF document. |
| `quoteSelector` | TextQuoteSelector | Output only. W3C Web Annotation TextQuoteSelector (https://www.w3.org/TR/annotation-model/#text-quote-selector) for exact text span highlighting. |

### `Result` fields

| Field | Type | Description |
|---|---|---|
| `anchoredComments` | `array<AnchoredReviewComment>` | Output only. Structured review comments anchored to specific locations in the document. At most 300 anchored comments are returned per review. |
| `error` | Status | Output only. Failure status details if review execution failed. |
| `reviewMarkdown` | string | Output only. Synthesized review report markdown. |

### `Review` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this review attempt was initiated. |
| `endTime` | string (google-datetime) | Output only. Timestamp when the review reached a terminal state. |
| `name` | string | Identifier. Resource name in format `documents/{document}/reviews/{review}`. |
| `progressPercent` | integer (int32) | Output only. Estimated completion progress percentage of the review in \[0, 100\]. |
| `result` | Result | Output only. Review output (markdown, errors, and future modalities). |
| `runConfig` | DeepReviewRunConfig | Optional. Run configuration parameters used for this review. |
| `startTime` | string (google-datetime) | Output only. Timestamp when the worker started evaluation. |
| `state` | string enum | Output only. Current review lifecycle state. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`. |

### `ReviewSummary` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this review attempt was initiated. |
| `review` | string | Output only. Resource name of the Review. |
| `state` | string enum | Output only. Current review lifecycle state. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TextLocation` fields

| Field | Type | Description |
|---|---|---|
| `firstColumn` | integer (int32) | Output only. Optional 1-indexed inclusive first column offset within `first_line`. |
| `firstLine` | integer (int32) | Output only. 1-indexed inclusive first line number. |
| `lastColumn` | integer (int32) | Output only. Optional 1-indexed inclusive last column offset within `last_line`. |
| `lastLine` | integer (int32) | Output only. 1-indexed inclusive last line number. |
| `quotedLinePreview` | string | Output only. Verbatim snippet of the anchored source line(s). |

### `TextQuoteSelector` fields

| Field | Type | Description |
|---|---|---|
| `exact` | string | Output only. Verbatim substring extracted from the document character stream. |
| `prefix` | string | Output only. Characters immediately preceding `exact` for disambiguation. |
| `suffix` | string | Output only. Characters immediately following `exact` for disambiguation. |

### `UserQuota` fields

| Field | Type | Description |
|---|---|---|
| `bonusReviewCount` | integer (int32) | Output only. Remaining non-expiring bonus free-tier review credits. Bonus credits are consumed only after the rolling 7-day weekly allowance is exhausted and are included in `remaining_review_count`. |
| `customLimitEnabled` | boolean | Output only. Whether a custom per-user quota override is active for this user. |
| `maxReviewCountPerWeek` | integer (int32) | Output only. Maximum free-tier reviews allowed per rolling 7-day window. |
| `name` | string | Identifier. Resource name of the singleton user quota (`userQuota`). |
| `nextAvailableTime` | string (google-datetime) | Output only. Timestamp when the next review quota slot becomes available if `remaining_review_count` is 0; unset when quota is currently available. |
| `remainingReviewCount` | integer (int32) | Output only. Total remaining free-tier reviews currently available, combining the remaining rolling 7-day weekly allowance and any non-expiring bonus credits (`max(0, max_review_count_per_week - used_review_count) + bonus_review_count`). |
| `usedReviewCount` | integer (int32) | Output only. Number of free-tier reviews used in the past 7 days. |

## Notes

- Generated from the Discovery document(s) v1 of `deepreview` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/deepreview.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261124) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/deepreview.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://deepreview.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
