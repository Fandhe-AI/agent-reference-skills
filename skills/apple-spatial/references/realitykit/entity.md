# Entity

The fundamental building block of a RealityKit scene. Attach components to provide appearance and behavior.

## Signature / Usage

```swift
@MainActor @preconcurrency class Entity

// Create and configure
let entity = Entity()
entity.name = "myObject"

// Attach a component
entity.components.set(Transform(translation: [0, 0, -1]))

// Add to hierarchy
anchorEntity.addChild(entity)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `name` | `String` | Human-readable identifier |
| `components` | `Entity.ComponentSet` | All attached components |
| `children` | `Entity.ChildCollection` | Direct child entities |
| `parent` | `Entity?` | Parent entity, if any |
| `isEnabled` | `Bool` | Whether entity and descendants are active |
| `isEnabledInHierarchy` | `Bool` | Whether entity and all ancestors are enabled |
| `isAnchored` | `Bool` | Whether entity is anchored to the real world |
| `scene` | `Scene?` | The scene that contains this entity |
| `anchor` | `HasAnchoring?` | Nearest ancestor anchor |
| `availableAnimations` | `[AnimationResource]` | Animations attached to this entity |

## Key Methods

| Method | Description |
|--------|-------------|
| `addChild(_:)` | Add a child entity |
| `removeFromParent()` | Detach from parent |
| `findEntity(named:)` | Recursively search descendants by name |
| `clone(recursive:)` | Deep-copy the entity subtree |
| `generateCollisionShapes(recursive:)` | Auto-generate collision shapes from mesh |
| `playAnimation(_:)` | Play an `AnimationResource` |
| `stopAllAnimations(recursive:)` | Stop all running animations |
| `playAudio(_:)` | Play a spatial audio resource |
| `move(to:relativeTo:duration:timingFunction:)` | Animate to a target transform |

## Notes

- Available: iOS 13.0+, iPadOS 13.0+, macOS 10.15+, Mac Catalyst 13.0+, tvOS 26.0+, visionOS 1.0+
- Every `Entity` inherits `Transform` and `SynchronizationComponent` by default.
- At most one component of each type can be attached per entity.
- Loading from file: `Entity(named:in:)` and `Entity(contentsOf:)` are `async throws`.
- `init(from:named:)` (loading from in-memory `Data`) is deprecated in iOS 27.3, iPadOS 27.3, macOS 27.3, tvOS 27.3, visionOS 27.3, and Mac Catalyst 27.0. Official message: "Use init(from:contentType:) instead. Specify the content type explicitly using a UTType for more reliable format handling."
- The replacement symbol is `init(from:named:contentType:)` (27.0+): `@MainActor @preconcurrency convenience init(from data: Data, named name: String? = nil, contentType: UTType) async throws`
- Source: https://developer.apple.com/documentation/realitykit/entity/init(from:named:) (symbol page only, fetched 2026-12-23 from the DocC JSON).
- Source: https://developer.apple.com/documentation/realitykit/entity/init(from:named:contenttype:) (symbol page only, fetched 2026-12-23 from the DocC JSON).

## Related

- [ModelEntity](./modelentity.md)
- [AnchorEntity](./anchorentity.md)
- [Component](./component.md)
- [Transform](./transform.md)
- [Scene](./scene.md)
