---
source: https://docs.cloud.google.com/video-intelligence/docs/shot-detection
---

# Shot change detection tutorial (Python)

Tutorial that walks through a Python application using a `SHOT_CHANGE_DETECTION` request. The result lists all shots in the video with the start and end time of each shot.

## Signature / Usage

### Complete application

The application imports the libraries, takes a video file stored in Cloud Storage as an argument, creates a `SHOT_CHANGE_DETECTION` annotation request, sends it (which returns a long-running operation), waits until the video is processed, and parses the shot annotations.

```python
import argparse

from google.cloud import videointelligence



def analyze_shots(path):
    """Detects camera shot changes."""
    video_client = videointelligence.VideoIntelligenceServiceClient()
    features = [videointelligence.Feature.SHOT_CHANGE_DETECTION]
    operation = video_client.annotate_video(
        request={"features": features, "input_uri": path}
    )
    print("\nProcessing video for shot change annotations:")

    result = operation.result(timeout=120)
    print("\nFinished processing.")


    for i, shot in enumerate(result.annotation_results[0].shot_annotations):
        start_time = (
            shot.start_time_offset.seconds + shot.start_time_offset.microseconds / 1e6
        )
        end_time = (
            shot.end_time_offset.seconds + shot.end_time_offset.microseconds / 1e6
        )
        print("\tShot {}: {} to {}".format(i, start_time, end_time))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("path", help="GCS path for shot change detection.")
    args = parser.parse_args()

    analyze_shots(args.path)
```

### Run the application

Pass the Cloud Storage URI of a video; the source shows this sample output.

```text
$ python shotchange.py gs://cloud-samples-data/video/gbikes_dinosaur.mp4
operationId=us-west1.12468772851081463748
Operation us-west1.12468772851081463748 started: 2017-01-30T01:53:45.981043Z
Processing video for shot change annotations:
Finished processing.
  Shot 0: 0.0 to 5.166666
  Shot 1: 5.233333 to 10.066666
  Shot 2: 10.1 to 28.133333
  Shot 3: 28.166666 to 42.766666
```

## Notes

- Prerequisites in the source: a Video Intelligence API project set up in the Google Cloud console; an environment set up with a service account and Application Default Credentials; basic familiarity with Python; the latest version of Python, `pip` and `virtualenv` recommended; the `google-cloud-videointelligence` Google Cloud client library installed.
- Authentication: the source uses Application Default Credentials (ADC); by default ADC attempts to obtain credentials from the `GOOGLE_APPLICATION_CREDENTIALS` environment variable, which the source says should point to your service account's JSON key file. ADC and service accounts in general are covered by the `gcp-foundation` skill.
- The first request returns an operation name (stored in the response `name` field); at that point the `response` field contains only an `@type` field, and once results are available it contains results of that type. The application then waits on the operation (`operation.result(timeout=120)`) until it is `done` and parses the response.
- The response is an `AnnotateVideoResponse` with one `annotationResults` entry per video in the request; the sample takes the first entry's `shot_annotations`.
- The source repeats parts of the application as separate step snippets (import, argument parsing, request, operation, parsing); they are not repeated here. Its sample operation response block is tagged `sh` but is JSON; it is omitted here.
- Applications in Java and Node.js are described as essentially similar.
- Source: https://docs.cloud.google.com/video-intelligence/docs/shot-detection (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [analyze-labels.md](./analyze-labels.md)
- [long-running-operations.md](./long-running-operations.md)
