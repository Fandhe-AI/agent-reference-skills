---
source: https://ai.google.dev/gemini-api/docs/lyria-prompt-guide
---

# Lyria prompt guide

How to write effective prompts for Lyria 4 (songs of ~45 seconds to 5 minutes with audio references and multi-turn editing), Lyria 3.5 and Lyria 3 Clip (full-length songs or 30-second clips from text or images), plus archived material for Lyria RealTime (real-time streaming over WebSockets; shut down on December 15, 2026).

## Signature / Usage

A prompt can be a short phrase or a structured description:

```text
A folk song about cute cats avoiding puddles, female vocals, acoustic guitar, sound of rain
```

Lyria RealTime (shut down on December 15, 2026) used weighted prompts (archived example):

```python
prompts = [
    types.WeightedPrompt(text="minimal techno", weight=1.0),
    types.WeightedPrompt(text="deep sub bass", weight=0.6),
    types.WeightedPrompt(text="shimmering hi-hats", weight=0.4),
]
```

Steering during a Lyria RealTime session (archived example; the model is shut down):

```python
# Initial high-energy groove
await session.set_weighted_prompts(
    prompts=[
        types.WeightedPrompt(text="techno groove", weight=1.0),
        types.WeightedPrompt(text="acid 303 bass", weight=0.8),
    ]
)

# Transition to a melodic breakdown
await session.set_weighted_prompts(
    prompts=[
        types.WeightedPrompt(text="ambient synth pads", weight=1.0),
        types.WeightedPrompt(text="subtle reverberant piano", weight=0.7),
        types.WeightedPrompt(text="techno groove", weight=0.2),
    ]
)
```

Lyrics with section tags (Lyria 4 and Lyria 3.5):

```text
Lyrics:

[Intro]
Ooooh, yeah

[Verse 1]
Early morning rain on the window pane
City lights wash away the pain
Walking down this empty street again

[Chorus]
We keep moving on (moving on)
Until the morning light
Everything will be alright
```

## Options / Props

| Topic | Guidance (from source) |
|-------|------------------------|
| Genre and style | Lead with the primary genre; combine genres (for example "A fusion of metal and hip-hop") or specify an era or regional variant (for example "1960s French yé-yé pop") |
| Instruments | Lyria selects instrumentation automatically; declare specific instruments explicitly and describe how they sound and interact |
| Structure (Lyria 4 and Lyria 3.5) | Tags or arrows: `[Intro] -> [Verse 1] -> [Chorus] -> [Verse 2] -> [Chorus] -> [Bridge] -> [Outro]`; timing markers such as "Build to a beat drop at 12 seconds" |
| Lyrics | Lyria 4 and Lyria 3.5 generate vocals with lyrics by default; provide your own under a `Lyrics:` header, direct generated lyrics, or request an instrumental. Parentheses mark backing vocals / ad-libs |
| Vocal profiles | Female Soprano, Female Alto, Male Tenor, Male Baritone, Weathered Rocker |
| Tempo (BPM) | e.g. `120 BPM`, `slow tempo around 72 BPM` |
| Key and scale | e.g. `in G major`, `in D minor` |
| Mood | e.g. Ambient, Dreamy, Melancholic, Nostalgic, Upbeat |
| Audio references (Lyria 4) | Ask for a new song inspired by the upload (style), or state that the recording stays intact on its original timeline (arrangement) |
| Edit and inpaint (Lyria 4) | Give exact timestamps (`M:SS` to `M:SS`) or section headers from the generated song plan, and state what stays unchanged |
| Extend, prepend, insert (Lyria 4) | Give the duration and position; say "prepend" for a new intro ("replace the intro" edits the existing one in place) |
| Single-stem edits (Lyria 4) | One stem change per turn: isolate, remove, add, or swap; chain turns for more |
| Lyria RealTime (shut down) | Archived: used weighted prompts (text + float weight) to blend genres and adjust weights over time, with instrument and mood tags kept separate |

Genre keyword groups listed in the source: Electronic & Dance, Hip-Hop & R&B, Rock & Alternative, Jazz Soul & Funk, Folk & Traditional, Classical & Acoustic. Instrument keyword groups: Keyboards & Synths, Bass & Drums, Guitars & Strings, Wind & Brass, Percussion. See the official page for the full keyword lists.

Example prompts (the first is for `lyria-3-clip-preview`):

```text
A 30-second lofi hip hop beat with dusty vinyl crackle, mellow Rhodes piano chords, a relaxed boom-bap drum groove at 82 BPM, and a warm upright bassline. Instrumental only.
```

```text
Dark, cinematic cyberpunk synthwave at 110 BPM in D minor. Heavy distorted bass, ominous arpeggiated analog synthesizers, distant metallic percussion, and an ethereal female vocalise swelling during the climax.
```

Lyria 4 editing prompts (timeline-locked arrangement, timestamp inpaint, prepend):

```text
Keep this acoustic guitar riff intact on its exact timeline and build a full indie-folk band around it: brushed snare, warm upright bass, subtle Hammond organ, and intimate female vocals.
```

```text
Between 0:32 and 0:48, replace the synth lead with a gritty blues electric guitar solo while keeping everything before 0:32 and after 0:48 completely unchanged.
```

```text
Prepend a 15-second atmospheric intro with distant rain and solo electric piano chords before the current track starts, keeping the existing song intact after it.
```

## Notes

- Both short and detailed prompts produce strong results.
- Genre and instrument keywords apply to the Lyria models generally; structure tags and lyrics behavior are described for Lyria 4 and Lyria 3.5.
- Availability: Lyria 4, Lyria 3.5, and Lyria 3 Clip use the Interactions API or `generateContent` (see music-generation.md); Lyria RealTime (`lyria-realtime-exp`) and the Live Music API were shut down on December 15, 2026, with no automatic rerouting.
- Source: https://aistudio.google.com/docs/lyria-prompt-guide (fetched 2026-12-23).

## Related

- [music-generation.md](./music-generation.md)
