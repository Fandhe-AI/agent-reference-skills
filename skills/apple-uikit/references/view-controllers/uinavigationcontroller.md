# UINavigationController

A container view controller that manages a stack-based scheme for navigating hierarchical content.

## Signature / Usage

```swift
@MainActor
class UINavigationController : UIViewController
```

```swift
let rootVC = HomeViewController()
let navController = UINavigationController(rootViewController: rootVC)
window.rootViewController = navController
```

## Options / Props

| Property | Type | Description |
|----------|------|-------------|
| `viewControllers` | `[UIViewController]` | All view controllers on the navigation stack |
| `topViewController` | `UIViewController?` | View controller at the top of the stack |
| `visibleViewController` | `UIViewController?` | Currently visible view controller (may differ from top during transitions) |
| `navigationBar` | `UINavigationBar` | The managed navigation bar |
| `toolbar` | `UIToolbar!` | Optional toolbar displayed below the navigation bar |
| `delegate` | `UINavigationControllerDelegate?` | Delegate for custom behavior and animations |
| `hidesBarsOnTap` | `Bool` | Hides bars when user taps |
| `hidesBarsOnSwipe` | `Bool` | Hides bars when user swipes up |
| `hidesBarsWhenKeyboardAppears` | `Bool` | Hides bars when keyboard appears |
| `hidesBarsWhenVerticallyCompact` | `Bool` | Hides bars in compact height environments |

## Key Methods

```swift
// Push a view controller onto the stack
pushViewController(_ viewController: UIViewController, animated: Bool)

// Pop the top view controller
popViewController(animated: Bool) -> UIViewController?

// Pop to the root view controller
popToRootViewController(animated: Bool) -> [UIViewController]?

// Pop to a specific view controller
popToViewController(_ viewController: UIViewController, animated: Bool) -> [UIViewController]?

// Replace entire stack
setViewControllers(_ viewControllers: [UIViewController], animated: Bool)

// Show/hide bars
setNavigationBarHidden(_ hidden: Bool, animated: Bool)
setToolbarHidden(_ hidden: Bool, animated: Bool)
```

## Initializers

```swift
init(rootViewController: UIViewController)
init(navigationBarClass: AnyClass?, toolbarClass: AnyClass?)
```

## Notes

- iOS 2.0+, iPadOS 2.0+, Mac Catalyst 13.1+, tvOS, visionOS 1.0+
- Do not directly modify the navigation bar's `frame`, `bounds`, or `alpha`.
- Content view controllers automatically receive a `navigationItem` property for configuring bar buttons and title.
- Set `restorationIdentifier` to preserve the navigation stack across launches.
- `UINavigationItem.navigationBarMinimization: UIBarMinimization` is available in iOS 27.0+.
- `UINavigationItem.verticalBarCompressionBehavior: UIVerticalBarCompressionBehavior` (iOS 27.1+, default `.automatic`) controls which items compress first when the tab bar and navigation/toolbar items are rendered together in the vertical bar.
- Source: https://developer.apple.com/documentation/uikit/uinavigationitem
- `barContainerBehavior: UIBarContainerBehavior` (iOS 27.3+, also iPadOS / Mac Catalyst / tvOS / visionOS 27.3+; default `.automatic`) controls whether the navigation controller renders its own bar. `.automatic`: the system decides whether it renders the bar or integrates its bar content into a single bar of a parent container such as a split view controller. `.local`: it reads the bar content of its child view controllers and always renders a distinct local bar. Apple's example: when a split view column holds a view controller with several child `UINavigationController`s, set `.local` on each child so each renders its own toolbar. `.local` is available on iOS, iPadOS, and Mac Catalyst 27.3+ only.
- Source: https://developer.apple.com/documentation/uikit/uinavigationcontroller/barcontainerbehavior and https://developer.apple.com/documentation/uikit/uibarcontainerbehavior (DocC JSON fetched 2026-12-23)
- `UINavigationItem.titleAlignment: UINavigationItem.TitleAlignment` (iOS / iPadOS / Mac Catalyst 27.2+; default `.automatic`) is the preferred alignment of the navigation bar's title. The bar resolves the alignment automatically based on context and the navigation item's style; use this property to override the system default.
- `UINavigationItem.TitleAlignment` (iOS / iPadOS / Mac Catalyst / tvOS / visionOS 27.2+): `.automatic` (the system determines the alignment; typically centered, but the system may choose leading), `.leading`, and `.center`. Unlike `.automatic`, `.center` never falls back to leading alignment: a title that cannot be centered shifts toward the leading edge to clear the trailing bar content, and truncates only once it can shift no further.
- `UITraitCollection.navigationTitleAlignment` (get-only; iOS / iPadOS / Mac Catalyst / tvOS / visionOS 27.2+) reports the alignment the bar resolved for its title. When the bar has resolved an alignment, it reports it (`.leading` or `.center`), even if no preference is set; if no alignment has been resolved, it reports `.automatic`.
- Source: https://developer.apple.com/documentation/uikit/uinavigationitem/titlealignment-swift.property , https://developer.apple.com/documentation/uikit/uinavigationitem/titlealignment-swift.enum and https://developer.apple.com/documentation/uikit/uitraitcollection/navigationtitlealignment (DocC JSON fetched 2026-12-23)

## Related

- [UIViewController](./uiviewcontroller.md)
- [View Controller Presentation](./viewcontroller-presentation.md)
- [Vertical Bar (controls on the vertical axis)](../adaptive-layout/vertical-bar.md)
