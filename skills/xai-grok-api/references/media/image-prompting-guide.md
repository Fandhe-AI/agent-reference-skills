---
source: https://docs.grok.com/developers/model-capabilities/images/prompting-guide
---

# Image prompting guide

Prompts for `grok-imagine-image-2.0` stills: a new image from text, or an edit of an existing one. The score that matters is whether the subject in the picture matches the subject in the prompt; palette, film grain, and styling come after.

## Signature / Usage

Generate a new image with `/v1/images/generations`:

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "...",
    "aspect_ratio": "3:2",
    "resolution": "2k",
    "quality": "medium",
    "response_format": "b64_json",
    "n": 1
  }'
```

Use `/v1/images/edits` when a picture already has the right subject and layout:

```bash
curl -X POST https://api.x.ai/v1/images/edits \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "...",
    "image": {"url": "data:image/jpeg;base64,...", "type": "image_url"},
    "aspect_ratio": "3:2",
    "resolution": "2k",
    "quality": "medium",
    "response_format": "b64_json"
  }'
```

## Notes

### Request settings

- Lock `aspect_ratio` across a series; `3:2` suits most photographs. `quality` accepts `low`, `medium`, or `auto`, and `auto` currently serves `low` on generation and `medium` on edit. Pin `medium` and `2k` when fine detail has to be recognizable. Generated URLs are temporary, so request `b64_json` when you plan to keep the file, or store it with Files API outputs.

### Write the subject first

- Open with one sentence that names the subject, the state or form it is in, what holds or supports it, and the setting. Example: "A matte sage-green ceramic pour-over dripper sitting on a glass carafe half full of coffee, on a pale oak counter against white square tile."
- Name every key element in the form it takes in the picture, how many, and where the eye enters (e.g. a 45-degree three-quarter view at counter height, or a straight-down overhead). State the view once in the subject paragraph and repeat it in the composition paragraph in the same words.
- A prompt that leads with mood, film stock, or a list of things to avoid produces a styled scene whose subject is a stand-in.

### Shape of a prompt (same order in every prompt of a series)

1. Subject: what it is, its form, what holds or supports it, the setting.
2. Details and focal point: key elements, materials, count, camera angle, as one cluster that fills the frame.
3. Art direction: the color fields and the two or three props, each named.
4. Light: the source, direction, hardness; what highlights and shadows look like; exposure bright enough to read the subject.
5. Color: subject colors and background colors as separate fields.
6. Composition: crop, what the frame cuts off, what stays sharp. One scene.

Write prose that describes one photograph; an instruction like "make the coat darker" describes an attribute of that single picture, the model has no before-and-after to work from.

### Say the thing you want to see

- Describe the material ("Brushed steel with fine horizontal grain" rather than "not shiny").
- Keep a constraint only when it is a count or a specific object, paired with the thing you want ("one stainless spoon resting on the saucer").
- Name each object as what it is; when the distinction matters describe the feature that makes it that object.
- State texture once, physically; repeated texture words get painted onto the wrong surface.
- Ask for light that leaves the subject readable; "Slightly underexposed" and "crushed shadows" pull the picture dark. Leave out chromatic fringing, dust, and scratches; the model draws them as defects.

### Generate, then edit

- Generate when there is no picture yet, or the subject itself is wrong (different object, missing key element, wrong count).
- Edit when subject and layout are right and one to three details need to change. Lead with those changes, then one sentence keeping the same subject, angle, crop, and prop placement. Example: "Replace the metal watch strap with a brown leather strap with cream stitching. Keep the same wrist, the same shirt cuff, the same angle, and the same desk."
- An edit that opens with "keep everything" barely moves; one that pastes a full new prompt restages the scene. When a fix does not land, change the words and point at the part instead of repeating "more realistic".

### How to tell a prompt worked

Judge each picture against the original prompt: the subject is the one named; each named element is visible in the described form; the count matches; each object is the object named; the picture is bright enough. A matching background with the wrong subject is a miss. On the next pass change only the detail that failed.

### Short prompts

A single still outside a series needs four to six sentences: subject and details, then setting, then light, then crop. The official page gives three examples (white leather sneakers, a woman potting an olive tree, a vegetarian Greek salad).

- Source: https://docs.grok.com/developers/model-capabilities/images/prompting-guide (retrieved 2026-12-07)

## Related

- [Image generation](./image-generation.md)
- [Image editing](./image-editing.md)
- [Multi-image editing](./multi-image-editing.md)
