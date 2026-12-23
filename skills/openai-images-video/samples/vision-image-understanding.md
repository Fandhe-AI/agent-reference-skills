# Vision: Image Input Understanding

Send an image to the Responses API and ask the model to describe or analyze it.

```javascript
import OpenAI from "openai";

const openai = new OpenAI();

const response = await openai.responses.create({
  model: "gpt-6.3-astra",
  input: [
    {
      role: "user",
      content: [
        { type: "input_text", text: "what's in this image?" },
        {
          type: "input_image",
          image_url: "https://api.nga.gov/iiif/a2e6da57-3cd1-4235-b20e-95dcaefed6c8/full/!800,800/0/default.jpg",
          detail: "auto",
        },
      ],
    },
  ],
});
```

Base64-encoded local file:

```python
import base64
from openai import OpenAI

client = OpenAI()

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

response = client.responses.create(
    model="gpt-6.3-astra",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "what's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
)
```

Reusable File ID (upload once, reference many times):

```javascript
import fs from "node:fs";
import OpenAI from "openai";

const openai = new OpenAI();

async function createFile(filePath) {
  const fileContent = fs.createReadStream(filePath);
  const result = await openai.files.create({
    file: fileContent,
    purpose: "vision",
  });
  return result.id;
}

const fileId = await createFile("fixtures/example.jpg");

const response = await openai.responses.create({
  model: "gpt-6.3-astra",
  input: [
    {
      role: "user",
      content: [
        { type: "input_text", text: "what's in this image?" },
        {
          type: "input_image",
          file_id: fileId,
          detail: "auto",
        },
      ],
    },
  ],
});
```

## Notes

- Updated 2026-12-23: the request examples use `gpt-6.3-astra`, as in the current official guide https://developers.openai.com/api/docs/guides/images-vision (`.md` twin retrieved 2026-12-23). The sizing and multiplier tables on that page still list `gpt-6-astra` and do not list `gpt-6.3-astra`.
- Images can be supplied as a fully qualified URL (`image_url`), a base64 data URL, or a `file_id` from the Files API (upload with `purpose: "vision"`).
- `detail` controls image preprocessing: `low`, `high`, `original`, or `auto` (default when omitted); supported values depend on the model. `low` does not always use fewer tokens than `high` — resizing and token use depend on the model.
- Each image is limited to 30,000 patches after resizing; images that exceed it are rejected, not automatically resized. Reduce the image dimensions and retry.
- Supported formats: PNG, JPEG, WEBP, non-animated GIF. Requests accept up to 512 MB total payload and up to 1500 images.
- Vision models may underperform on non-Latin text in images, rotated images, and precise spatial tasks (e.g. chess positions).
