---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view
---

# View Vertex AI TensorBoard

The Vertex AI TensorBoard web app visualizes the logs of a Vertex AI TensorBoard experiment, with dashboards to compare data across experiment runs and to profile model training performance.

## Signature / Usage

Get the backing TensorBoard resource name of an experiment (the web app address is built from the region, project, TensorBoard ID, and experiment name):

```python
from google.cloud import aiplatform


def get_experiment_backing_tensorboard_sample(
    experiment_name: str,
    project: str,
    location: str,
):
    backing_tensorboard = aiplatform.Experiment(
        project=project,
        location=location,
        experiment_name=experiment_name
    ).get_backing_tensorboard_resource()

    return backing_tensorboard.name
```

## Options / Props

Format: `https://REGION.tensorboard.googleusercontent.com/experiment/projects+PROJECT_NAME_OR_ID+locations+REGION+tensorboards+TENSORBOARD_ID+experiments+EXPERIMENT_NAME`

| Placeholder | Description |
|---|---|
| `REGION` | Region the TensorBoard is located in. |
| `PROJECT_ID` | Project the TensorBoard was created in. |
| `TENSORBOARD_ID` | The TensorBoard instance ID. |
| `EXPERIMENT_NAME` | Name of the TensorBoard experiment. |

## Notes

- You can navigate to the web app directly by inserting the values above, or follow a link: the gcloud CLI and the Agent Platform SDK for Python output a link to the instance when creating or uploading logs; the Experiments page links to it when the TensorBoard is associated with an Experiment (automatic with a default instance); for custom training, open **Training**, the **Custom Jobs** tab, select the training job, and click **Open TensorBoard**; for Agent Platform Pipelines, open **Pipelines**, find the pipeline, select the component where TensorBoard metrics are captured (typically the training component), and click **Open TensorBoard**.
- If you have trouble viewing results, the user account needs the Agent Platform Viewer (`roles/aiplatform.viewer`) role or higher. The link can be shared and used by anyone who has permission.
- With an Experiments-associated TensorBoard, time series metrics appear directly in the Google Cloud console under the **Charts** tab of the experiment run, without using the web app.
- Source inconsistency: the address format uses `PROJECT_NAME_OR_ID`, while the source's placeholder list names `PROJECT_ID`; both are kept as written.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tensorboard-setup.md](./tensorboard-setup.md)
- [tensorboard-training.md](./tensorboard-training.md)
- [compare-analyze-runs.md](./compare-analyze-runs.md)
