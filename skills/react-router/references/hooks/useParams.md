# useParams

Returns an object of dynamic route parameters extracted from the current URL, keyed by their names as defined in the route pattern.

## Signature / Usage

```typescript
function useParams<
  ParamsOrKey extends string | Record<string, string | undefined> = string,
>(): Readonly<
  [ParamsOrKey] extends [string] ? Params<ParamsOrKey> : Partial<ParamsOrKey>
>
```

```tsx
import { useParams } from "react-router";

// Route: /posts/:postId/comments/:commentId
export default function Comment() {
  const { postId, commentId } = useParams();
  return <h1>Post {postId}, Comment {commentId}</h1>;
}
```

## Notes

- Child routes inherit all params from their parent routes
- Catchall segments are available via the `"*"` key: `const { "*": rest } = useParams()`
- Returns a readonly object — do not mutate directly
- Param values are URI-decoded, so `/posts/hello%20world` gives `params.postId === "hello world"`. There's no need to call `decodeURIComponent` on them yourself
- Available in all modes: Framework, Data, and Declarative
- Source: https://reactrouter.com/api/hooks/useParams (docs/api/hooks/useParams.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/api/hooks/useParams.md)

## Related

- [useMatch](./useMatch.md) — match a specific pattern against the current URL
- [useLocation](./useLocation.md) — access the full current location object
- [unstable_useRouterState](./useRouterState.md) — unified router state including `active.params`
