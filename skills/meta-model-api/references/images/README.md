# images

| Name | Description | Path |
| --- | --- | --- |
| Images generations endpoint | `POST /v1/images/generations` returns one finished image as base64 from a prompt. | [generations.md](./generations.md) |
| Images edits endpoint | `POST /v1/images/edits` edits one image or combines up to 10, passed in `images` and named `@Image1`, `@Image2` in the prompt. | [edits.md](./edits.md) |
| Generate and refine images (Responses API) | `muse-image-1.0` generates an image from text through `client.responses.create()`, and later turns refine it with `previous_response_id`. | [responses-generate-and-edit.md](./responses-generate-and-edit.md) |
| Reference images and photo edits (Responses API) | Attach `input_image` parts to steer a render, compose several images into one scene, or edit your own photo. | [responses-reference-images.md](./responses-reference-images.md) |
| Image size and consistent series (Responses API) | Set `size` on the `image_generation` tool, and keep a series consistent by chaining every image from generated anchors. | [responses-size-and-series.md](./responses-size-and-series.md) |
| Web-grounded image generation (Responses API) | `muse-image-1.0` can search the web before it renders when the prompt asks it to look something up. | [responses-web-grounded.md](./responses-web-grounded.md) |
