# Wake Word

Hands-free "Hey Hermes" trigger for the CLI, TUI and desktop app. An on-device hotword listener starts a fresh session, opens the microphone, captures one utterance through the voice pipeline and answers. Off by default; no audio leaves the machine until you speak a command.

## Signature / Usage

```text
/wake on        # start listening (installs the engine on first use)
/wake status    # phrase, provider and state
/wake off       # stop listening
```

```yaml
wake_word:
  enabled: false
  surface: auto               # "auto" | "cli" | "tui" | "gui"
  input_device: null          # PortAudio index or device-name substring; null = process default
  capture: auto               # auto | local | client
  provider: auto              # auto | openwakeword | sherpa | porcupine
  phrase: "hey hermes"        # cosmetic label except for sherpa
  sensitivity: 0.6            # 0.0-1.0, higher = stricter
  confirmation_frames: 3      # openWakeWord only
  start_new_session: true
  profile_routing: true       # sherpa: one listener can wake any profile
  openwakeword:
    model: hey_hermes         # bundled default, or absolute path to a custom .tflite
  porcupine:
    keyword: jarvis           # built-in keyword OR path to a custom .ppn
```

## Engines

| Engine | Cost | API key | Notes |
|--------|------|---------|-------|
| openWakeWord | Free | None | TFLite via `pyopen-wakeword`; bundled "hey hermes" model; custom models need a `.tflite`; not available on Intel macOS or native Windows ARM64 |
| sherpa | Free | None | Open-vocabulary typed phrases; downloads a ~13 MB English model on first use; supports native Windows ARM64 |
| Porcupine | Free tier / paid | `PORCUPINE_ACCESS_KEY` | Picovoice; built-in keywords + custom `.ppn`; default keyword is "jarvis" |

`auto` selects the first platform-supported engine in order openWakeWord, sherpa, Porcupine (platform of the Python backend). An explicit provider stays selected and reports requirement errors instead of switching silently; opt into auto with `hermes config set wake_word.provider auto`.

## Notes

- Toggling via `/wake` or the desktop ear button also writes `wake_word.enabled` to `config.yaml`. v1.0.3: turning it on writes the setting only once the gateway's listener has started; if it cannot start (no phrase it can hear, engine failure, scoped to another surface, another surface owns it) the config file is left as it was. When the desktop app captures audio itself, a denied or missing microphone leaves the setting on and the switch shows the error. If another surface turns the wake word off while it arms, that later choice wins. If the setting cannot be written (read-only config), the wake word stays on for this session and the next re-arm retries the save. The toggle refuses to arm until both STT and TTS are ready (`hermes tools`, Voice section).
- Remote desktop: the GUI passes `client_capture: true` on `wake.start`; the desktop streams 16 kHz mono int16 PCM via the `wake.feed` RPC and the backend emits `wake.detected`. CLI and TUI keep local capture unless `capture: client`.
- Only one surface listens at a time (first eligible claimant is sticky; no silent failover). Not available in the messaging gateway (no microphone).
- False triggers: raise `confirmation_frames` (4-5) or `sensitivity` (toward 0.8). sherpa and Porcupine ignore `confirmation_frames`.
- With sherpa, every profile with `wake_word.enabled: true` is enrolled with phrase `hey <profile name>` by default (`hey hermes` for the default agent) and the desktop live-switches profiles; set `wake_word.profile_routing: false` to opt out (the listener then hears only its own phrase, `hey <its name>` unless it sets one). CLI and TUI print `hermes -p <profile>` instead of routing.
- v1.0.3 sherpa routing details: the default agent answers to its phrase even if the wake word was only turned on with another agent on screen; set `wake_word.enabled: false` in the default agent's own config to stop "hey hermes" reaching it from other agents' listeners. Phrases route the same whichever agent is on screen when the listener arms, and match regardless of case, spacing or compatibility forms. Each agent's phrase and on/off setting are read from its loaded config (`${VAR}` values and managed settings apply). If two agents claim the same phrase, a phrase an agent set itself beats a default one (`hey <name>`, or the default agent's `hey hermes`); between two set phrases, or two defaults, the first agent in profile order wins, default agent first. A phrase the keyword model cannot spell (accented letters, non-Latin script) is skipped. The gateway log and the desktop switch name every phrase that is not heard; if no phrase can be heard the listener does not start. `wake.status` and `wake.start` return these under `unheard`, each with a `reason` of `cannot_spell` or `taken_by` (plus the agent that keeps the phrase).
- Desktop: saying "stop", "never mind", "goodbye", "cancel" or "that's all" ends a hands-free voice conversation (whole-utterance match only).
- macOS grants microphone access per process; the Python backend needs its own grant (`/wake status` reports "mic delivers only silence"). On Windows set `wake_word.input_device` (`hermes config set wake_word.input_device "Microphone Array"`).
- Requires `sounddevice` + `numpy`, an STT provider and a TTS provider; engine dependencies auto-install via PM unless `security.allow_lazy_installs` is off.
- Source: https://hermesagent.com/docs/user-guide/features/wake-word (pinned to v1.0.3, retrieved 2026-12-13)

## Related

- [Voice Mode](./voice-mode.md)
- [TTS](./tts.md)
