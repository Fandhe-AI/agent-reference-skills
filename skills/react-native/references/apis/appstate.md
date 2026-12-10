---
source: https://reactnative.dev/docs/0.89/appstate
---

# AppState

`AppState` tells you whether the app is in the foreground or background, and notifies you when the state changes. It is frequently used to determine the intent and proper behavior when handling push notifications.

## Signature / Usage

```tsx
const appState = useRef(AppState.currentState);

useEffect(() => {
  const subscription = AppState.addEventListener('change', nextAppState => {
    if (
      appState.current?.match(/inactive|background/) &&
      nextAppState === 'active'
    ) {
      console.log('App has come to the foreground!');
    }
    appState.current = nextAppState;
  });

  return () => {
    subscription.remove();
  };
}, []);
```

```tsx
static addEventListener(
  type: AppStateEvent,
  listener: (state: AppStateStatus) => void,
): EventSubscription;

static currentState: AppStateStatus;

static isAvailable: boolean;
```

### Hook

The `useAppState` hook returns the current app state and subscribes to state changes. When the state changes, the component that calls this hook re-renders.

```tsx
import {useAppState, Text} from 'react-native';

const AppStateHookExample = () => {
  const appState = useAppState();
  return <Text>Current state is: {appState}</Text>;
};

export default AppStateHookExample;
```

The hook returns one of the app state values below. It returns `unknown` until `AppState` reports a recognized state.

### App states

| State | Platform | Description |
| --- | --- | --- |
| `active` | All | The app is running in the foreground. |
| `background` | All | The app is running in the background. The user is in another app, on the home screen, or (Android) on another `Activity`, including temporary system activities such as autofill credential pickers (even if launched by your app or the system). |
| `inactive` | iOS | Occurs when transitioning between foreground and background, and during periods of inactivity such as entering the multitasking view, opening the Notification Center or on an incoming call. |
| `extension` | iOS | The app is running in an extension context. |
| `unknown` | iOS | The current app state is not yet available. |

### Events

| Event | Platform | Description |
| --- | --- | --- |
| `change` | All | App state changed. The listener is called with one of the app state values. |
| `memoryWarning` | iOS | The app received a memory warning from the OS. |
| `focus` | Android | The app gains focus (the user is interacting with the app). |
| `blur` | Android | The user is not actively interacting with the app, e.g. when the notification drawer is pulled down. `AppState` won't change but `blur` fires. |

## Notes

- `AppState.currentState` is kept up to date. If you are using the legacy architecture, `currentState` is `null` at launch until it is retrieved asynchronously from the native side.
- The official Snack example will only ever show "active" because the app is only visible to the user in the `active` state; test on a real device.

- 0.89: `useAppState()` hook added (returns `active`, `background`, `inactive` (iOS only, during the transition) or `unknown` before the first state is known; use it when the app state changes what you render, and subscribe with `AppState.addEventListener` for side effects only, since the listener does not re-render) ([0.89 release blog](https://reactnative.dev/blog/2026/12/09/react-native-0.89)). The 0.89 docs also add the `isAvailable` property and the `extension` / `unknown` states.
- Source inconsistency: the docs type `AppState.currentState` as `AppStateStatus`, but react-native 0.89.0 `types_generated/Libraries/AppState/AppState.d.ts` declares `currentState: null | undefined | string` (and `isAvailable: boolean`); `useAppState()` is typed `AppStateStatus` in `useAppState.d.ts`.

## Related

- [AccessibilityInfo](./accessibilityinfo.md)
- [BackHandler](./backhandler.md)
