# Sequence

The animation timeline of a Sheet. Controls playback and exposes the current playhead position.

## Signature / Usage

```ts
const sequence = sheet.sequence

// Play the full sequence
await sequence.play()

// Play a sub-range at half speed
await sequence.play({ range: [0, 2], rate: 0.5, iterationCount: Infinity })

// Seek to a position
sequence.position = 1.5

// Pause
sequence.pause()
```

## Options / Props

### `sequence.play(opts?)`

Returns `Promise<boolean>`: resolves `true` when playback completes, `false` if it is interrupted (for example by `pause()`).

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `opts.range` | `[number, number]` | full length | Start and end time in seconds |
| `opts.rate` | `number` | `1` | Playback rate multiplier |
| `opts.iterationCount` | `number` | `1` | Number of times to repeat; `Infinity` for looping |
| `opts.direction` | `'normal' \| 'reverse' \| 'alternate' \| 'alternateReverse'` | `'normal'` | Playback direction |
| `opts.rafDriver` | `IRafDriver` | core driver | Custom driver that advances playback (v0.6.0+) |

### `sequence` properties

| Name | Type | Description |
| --- | --- | --- |
| `sequence.pause()` | `() => void` | Stops playback at current position |
| `sequence.position` | `number` | Current playhead position in seconds (readable and writable) |
| `sequence.pointer` | `Pointer<{ playing, length, position, subUnitsPerUnit }>` | Reactive pointer to sequence state (position, playing, length, subUnitsPerUnit) |
| `sequence.attachAudio(opts)` | `(args: IAttachAudioArgs) => Promise<{ decodedBuffer, audioContext, destinationNode, gainNode }>` | Attaches an audio source synced to the sequence |

### `sequence.attachAudio(opts)` options

| Name | Type | Description |
| --- | --- | --- |
| `opts.source` | `string \| AudioBuffer` | Audio URL or decoded `AudioBuffer` |
| `opts.audioContext` | `AudioContext` | Optional custom Web Audio `AudioContext` |
| `opts.destinationNode` | `AudioNode` | Optional destination node for audio routing |

`attachAudio()` returns `Promise<{ decodedBuffer, audioContext, destinationNode, gainNode }>`.

## Notes

- Setting `sequence.position` directly seeks the playhead without triggering playback
- If `audioContext` is not passed and the context Theatre.js creates is suspended by the browser's autoplay policy, `attachAudio()` waits for a user gesture to resume it
- `sequence.__experimental_getKeyframes(pointer)` returns the keyframe array for a given prop pointer (unstable API)
- `sequence.pointer` also exposes `subUnitsPerUnit` (the sequence's sub-unit grid resolution) as of `@theatre/core` 0.7.2
- `__experimental_getKeyframes` version: the API reference says since 0.6.1, the release notes list it under v0.6.2; the npm type declarations of 0.6.1 do not contain it, 0.6.2 does.
- Source: https://www.theatrejs.com/docs/latest/api/core (fetched 2026-12-24), https://www.theatrejs.com/docs/latest/releases, https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts and https://github.com/theatre-js/theatre/blob/0.7.1/theatre/core/src/sequences/TheatreSequence.ts

### `sequence.pointer` type (0.7.2)

```ts
pointer: Pointer<{
    playing: boolean;
    length: number;
    position: number;
    subUnitsPerUnit: number;
}>;
```

- Source: https://unpkg.com/@theatre/core@0.7.2/dist/index.d.ts (fetched 2026-12-24); `subUnitsPerUnit` is absent from the 0.7.1 declaration

## Related

- [Sheet](./sheet.md)
- [Object](./object.md)
