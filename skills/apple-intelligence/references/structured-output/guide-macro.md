---
source: https://developer.apple.com/documentation/foundationmodels/guide(description:), https://developer.apple.com/documentation/foundationmodels/guide(description:_:), https://developer.apple.com/documentation/foundationmodels/guide(key:description:), https://developer.apple.com/documentation/foundationmodels/guide(key:description:_:)
---

# Guide(description:) macro

Peer macro applied to a property of a `@Generable` type to describe it in natural language and, optionally, constrain generated values with a `GenerationGuide` or a `Regex`.

## Signature / Usage

```swift
@attached(peer) macro Guide(description: String)
```

Overload with generation guides:

```swift
@attached(peer) macro Guide<T>(description: String? = nil, _ guides: GenerationGuide<T>...) where T : Generable
```

Overload with a regular expression:

```swift
@attached(peer) macro Guide<RegexOutput>(description: String? = nil, _ guides: Regex<RegexOutput>)
```

Overloads that take a `key`:

```swift
@attached(peer) macro Guide(key: String, description: String? = nil)
```

```swift
@attached(peer) macro Guide<T>(key: String, description: String? = nil, _ guides: GenerationGuide<T>...) where T : Generable
```

```swift
@attached(peer) macro Guide<RegexOutput>(key: String, description: String? = nil, _ guides: Regex<RegexOutput>)
```

Usage, from the `Generable` page:

```swift
@Generable
struct SearchSuggestions {
    @Guide(description: "A list of suggested search terms.", .count(4))
    var searchTerms: [SearchTerm]
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| description | String | Required in the first overload. |
| description | String? | Optional (default `nil`) in the `GenerationGuide` and `Regex` overloads. |
| guides | GenerationGuide<T>... | Variadic unlabeled argument of the `GenerationGuide` overload (`T : Generable`). |
| guides | Regex<RegexOutput> | Unlabeled argument of the `Regex` overload. |
| key | String | First argument of the `key:` overloads. The official pages give no description. |

## Notes

- Availability (all overloads): iOS 26.0+, iPadOS 26.0+, Mac Catalyst 26.0+, macOS 26.0+, tvOS 27.0+, visionOS 26.0+, watchOS 27.0+.
- The `GenerationGuide` overload is listed under `otherDeclarations` of the same DocC page (`Guide(description:_:)`). The usage example's `.count(4)` is a `GenerationGuide` value, so it resolves to this overload.
- The macro pages carry no abstract or prose in the source.
- The `Generable` page advises using `Guide(description:)` only when it improves response quality, because every `Generable` type's schema counts against the context window.
- Source fetched 2026-12-23 (no version in URL).

## Related

- [GenerationGuide](./generation-guide.md)
- [Generable](./generable.md)
- [Generable(description:) macro](./generable-macro.md)
