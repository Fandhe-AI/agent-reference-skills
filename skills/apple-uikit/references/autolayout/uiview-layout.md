# UIView Auto Layout Properties

Key `UIView` properties used in Auto Layout: system layout guides, intrinsic content size, and content sizing priorities.

## Signature / Usage

```swift
// Always disable autoresizing mask translation for programmatically created views
subview.translatesAutoresizingMaskIntoConstraints = false

// Pin to safe area (avoids notch, home indicator, bars)
subview.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor).isActive = true

// Pin to layout margins
subview.leadingAnchor.constraint(equalTo: view.layoutMarginsGuide.leadingAnchor).isActive = true

// Override intrinsic size in a custom view
override var intrinsicContentSize: CGSize {
    return CGSize(width: UIView.noIntrinsicMetric, height: 44)
}

// Resist growing beyond intrinsic width
label.setContentHuggingPriority(.defaultHigh, for: .horizontal)

// Resist shrinking below intrinsic width
label.setContentCompressionResistancePriority(.required, for: .horizontal)
```

## Options / Props

### `translatesAutoresizingMaskIntoConstraints`

| Property | Type | Default | Description |
|----------|------|---------|-------------|
| `translatesAutoresizingMaskIntoConstraints` | `Bool` | `true` for programmatic views; `false` in IB | When `true`, autoresizing mask generates implicit constraints that conflict with explicit Auto Layout constraints |

### Layout guides

| Property | Type | Availability | Description |
|----------|------|-------------|-------------|
| `safeAreaLayoutGuide` | `UILayoutGuide` | iOS 11.0+ | Area not obscured by bars, notch, or home indicator |
| `layoutMarginsGuide` | `UILayoutGuide` | iOS 9.0+ | Guide representing the view's `layoutMargins` insets |
| `readableContentGuide` | `UILayoutGuide` | iOS 9.0+ | Optimal readable-width region for text |

### Layout margins

| Member | Type | Availability | Description |
|--------|------|--------------|-------------|
| `layoutMargins` | `UIEdgeInsets` | iOS 8.0+ | Default spacing to use when laying out content in the view; in iOS 11 and later, use `directionalLayoutMargins` instead |
| `directionalLayoutMargins` | `NSDirectionalEdgeInsets` | iOS 11.0+ | Default spacing that takes the current language direction into account |
| `preservesSuperviewLayoutMargins` | `Bool` | iOS 8.0+ | Whether the view also respects the margins of its superview. Default `false` |
| `UIViewController.systemMinimumLayoutMargins` | `NSDirectionalEdgeInsets` (get-only) | iOS 11.0+ | Minimum layout margins for the view controller's root view |
| `UIViewController.viewRespectsSystemMinimumLayoutMargins` | `Bool` | iOS 11.0+ | Whether the view controller's view uses the system-defined minimum layout margins. Default `true` |

### Intrinsic content size

| Member | Type | Description |
|--------|------|-------------|
| `intrinsicContentSize` | `CGSize` | Natural size based on content; override in custom views |
| `UIView.noIntrinsicMetric` | `CGFloat` (-1) | Use when a dimension has no intrinsic value |
| `invalidateIntrinsicContentSize()` | method | Call when content changes require a new intrinsic size calculation |

### Content sizing priorities

| Method | Description |
|--------|-------------|
| `contentHuggingPriority(for:) -> UILayoutPriority` | Priority with which the view resists growing beyond `intrinsicContentSize` |
| `setContentHuggingPriority(_:for:)` | Sets hugging priority for the given axis |
| `contentCompressionResistancePriority(for:) -> UILayoutPriority` | Priority with which the view resists shrinking below `intrinsicContentSize` |
| `setContentCompressionResistancePriority(_:for:)` | Sets compression resistance priority for the given axis |

Parameter `for axis: NSLayoutConstraint.Axis` accepts `.horizontal` or `.vertical`.

## Notes

`safeAreaLayoutGuide` is available iOS 11.0+; the layout guide and layout margin tables above list the availability of their members. `translatesAutoresizingMaskIntoConstraints` and the members in the intrinsic content size and content sizing priorities tables are available iOS 6.0+. `safeAreaLayoutGuide` edges equal the view's edges when the view is not in a hierarchy or is fully within the safe area. For root view controllers, the safe area accommodates the status bar and `additionalSafeAreaInsets`. Do not set `translatesAutoresizingMaskIntoConstraints = false` inside a custom view's own initializer on `self`; only the containing view/controller should set it on subviews. Views managed by UIKit (table view cells, stack view arranged subviews, `UIViewController.view`) should not have this property modified.

- On iOS 27.1 and later, the default layout margins for a `UIView` are zero.
- A view controller continues to provide its view with `systemMinimumLayoutMargins`, which vary depending on the presentation context.
- To inherit these margins in a subview of the view controller's view, set that subview's `preservesSuperviewLayoutMargins` property to `true`.
- Source: https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_2-release-notes , https://developer.apple.com/documentation/uikit/uiview/layoutmargins , https://developer.apple.com/documentation/uikit/uiview/directionallayoutmargins , https://developer.apple.com/documentation/uikit/uiview/preservessuperviewlayoutmargins , https://developer.apple.com/documentation/uikit/uiviewcontroller/systemminimumlayoutmargins and https://developer.apple.com/documentation/uikit/uiviewcontroller/viewrespectssystemminimumlayoutmargins (DocC JSON fetched 2026-12-23)
- Source: https://developer.apple.com/documentation/uikit/uiview/translatesautoresizingmaskintoconstraints , https://developer.apple.com/documentation/uikit/uiview/intrinsiccontentsize , https://developer.apple.com/documentation/uikit/uiview/nointrinsicmetric , https://developer.apple.com/documentation/uikit/uiview/invalidateintrinsiccontentsize() , https://developer.apple.com/documentation/uikit/uiview/contenthuggingpriority(for:) , https://developer.apple.com/documentation/uikit/uiview/setcontenthuggingpriority(_:for:) , https://developer.apple.com/documentation/uikit/uiview/contentcompressionresistancepriority(for:) and https://developer.apple.com/documentation/uikit/uiview/setcontentcompressionresistancepriority(_:for:) (DocC JSON fetched 2026-12-23)

## Related

- [UILayoutGuide](./uilayoutguide.md)
- [UILayoutPriority](./uilayoutpriority.md)
- [NSLayoutAnchor](./nslayoutanchor.md)
- [UIStackView (Auto Layout)](./uistackview-autolayout.md)
