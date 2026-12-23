---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py
---

# Server-side relay

A relay keeps the Model API key on your server: the browser connects to the relay, and only the relay opens the Realtime Voice session.

## Signature / Usage

Check who connects. **This stand-in lets everyone in; replace it before anyone else can reach the relay.**

```python
def authenticate(request: Request) -> str | None:
    """Stand-in for your app's sign-in: return the user's ID, or None to refuse the connection.

    Everyone is "local-user" here. In a real app, check your session cookie or token from the request.
    """
    return "local-user"
```

Open one voice session per visitor, with a cap per user:

```python
async def relay(page: ServerConnection) -> None:
    user = authenticate(page.request)
    if user is None:
        await page.close(1008, "Sign in first")
        return
    if active[user] >= MAX_SESSIONS_PER_USER:
        await page.close(1008, "Too many sessions")
        return
    active[user] += 1
    try:
        mode = await start_mode(page)
        try:
            voice = await websockets.connect(
                REALTIME_URL, max_size=None, open_timeout=30
            )
        except (OSError, websockets.InvalidHandshake, TimeoutError) as e:
            print(f"[{user}] couldn't reach Muse Realtime Voice: {e}", flush=True)
            await page.close(1011, "Couldn't reach Muse Realtime Voice")
            return
        async with voice:
            await voice.send(json.dumps(handshake(os.environ["MODEL_API_KEY"], mode)))
            print(f"[{user}] session opened ({mode})", flush=True)
            await Session(page, voice, user, mode).run()
        print(f"[{user}] session closed", flush=True)
    finally:
        active[user] -= 1
```

Accept only audio from the browser, and rebuild the event:

```python
    async def page_to_voice(self) -> None:
        async for raw in self.page:
            try:
                frame = json.loads(raw)
            except ValueError:
                continue
            if not isinstance(frame, dict):
                continue
            if frame.get("type") == "app.frame":
                self.on_frame(frame)
                continue
            message = frame.get("message")
            event_type = message.get("type") if isinstance(message, dict) else None
            if event_type == "input_audio_buffer.append":
                audio = message.get("audio")
                # Rebuild the event with the audio only. Drop it until the session has started.
                if (
                    self.live
                    and isinstance(audio, str)
                    and len(audio) <= MAX_AUDIO_CHARS
                ):
                    await self.voice.send(
                        event("input_audio_buffer.append", audio=audio)
                    )
```

Send the browser a bare `session.created`, and keep tool traffic back:

```python
    async def voice_to_page(self) -> None:
        async for raw in self.voice:
            message = unwrap(raw)
            event_type = message["type"]
            if event_type == "session.created":
                # It reports the session's settings: instructions, delegation and tools. The page only needs
                # to know the session has started.
                self.live = True
                await self.page.send(event("session.created"))
                continue
            if event_type == "delegation.tool_call":
                await self.on_tool_call(message)
            elif event_type == "delegation.response.done":
                await self.on_delegation_done(message)
            # Tool traffic stays between this server and the API.
            if not event_type.startswith("delegation."):
                await self.page.send(raw)
```

Accept connections only from your own page:

```python
async def main(host: str, port: int) -> None:
    # Browsers let any site open a WebSocket to any address, localhost included, so accept connections only
    # from this relay's own page. In production, list your site's origin, such as "https://example.com".
    origins = [f"http://localhost:{port}", f"http://127.0.0.1:{port}"]
    async with serve(
        relay,
        host,
        port,
        origins=origins,
        max_size=MAX_MESSAGE_BYTES,
        process_request=serve_static,
    ):
        print(f"Open http://localhost:{port}", flush=True)
        await asyncio.get_running_loop().create_future()
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `--host` | Default `127.0.0.1`, this machine only |
| `--port` | Default `8080` |
| `origins` | Allowed `Origin` values |
| `max_size` | `MAX_MESSAGE_BYTES`, 4 MiB: largest message accepted from a browser |
| `MAX_SESSIONS_PER_USER` | `2` |
| `MAX_AUDIO_CHARS` | `64_000`: base64 characters in one audio event |
| `MAX_FRAME_CHARS` | `2_000_000`: characters in one camera frame |

## Notes

- Do not listen on another interface while `authenticate()` is the stand-in. Anyone who can reach the relay would use the model at your expense.
- The `Origin` check stops other sites in a user's browser. It is not authentication: a client that is not a browser can send any `Origin`.
- Listening on `localhost` alone is not enough, because a browser lets any site open a WebSocket to `localhost`.
- `MAX_SESSIONS_PER_USER` works per user id. With the stand-in, all visitors share one id.
- For production the source also asks for your site's own origin, a total session cap that fits your rate limits, logs without audio, and HTTPS so that the page uses `wss://`.
- Do not let the browser choose instructions or tools. Its first frame only picks one of two known modes.
- The relay passes transcripts and `error` events through to the page.
- `handshake()` and `event()` are on the [handshake page](./session-handshake.md), and the delegation handlers on [Server-side delegation](./server-delegation.md). `serve_static`, `start_mode`, `on_frame`, the rest of `Session`, and the imports are omitted.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/AGENTS.md (commit a734562; retrieved 2026-12-23)

## Related

- [Realtime Voice session and handshake](./session-handshake.md)
- [LiveKit Agents](./livekit.md)
- [Pipecat](./pipecat.md)
