# videos

| Name | Description | Path |
| --- | --- | --- |
| Create, poll, and download a video | `POST /v1/videos` creates a job. Poll `GET /v1/videos/{id}` until it is `completed`, then download `GET /v1/videos/{id}/content`. | [create-poll-download.md](./create-poll-download.md) |
| Video from reference images | `reference_images` gives a video job up to 20 images: sheets that keep a subject consistent, or keyframes for given moments. | [reference-images.md](./reference-images.md) |
| Continue a previous video | `previous_video` takes an uploaded clip and generates what comes next. The result holds only the new footage. | [continue-previous-video.md](./continue-previous-video.md) |
