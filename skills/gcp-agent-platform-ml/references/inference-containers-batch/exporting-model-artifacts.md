---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts
---

# Export model artifacts for prebuilt inference containers

Agent Platform offers prebuilt containers to serve inferences and explanations from models trained with TensorFlow, PyTorch, XGBoost and scikit-learn. To use one, save the model as one or more model artifacts that meet the container's requirements, whether or not the artifacts were created on Agent Platform. If you serve with a custom container, you don't need to comply with these requirements but can still use them as guidelines.

## Signature / Usage

### XGBoost: xgboost.Booster (`model.bst`)

The examples assume that you train on Agent Platform and use the `AIP_MODEL_DIR` environment variable set by Agent Platform.

```python
import os

from google.cloud import storage
from sklearn import datasets
import xgboost as xgb

digits = datasets.load_digits()
dtrain = xgb.DMatrix(digits.data, label=digits.target)
bst = xgb.train({}, dtrain, 20)

artifact_filename = 'model.bst'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
bst.save_model(local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

### scikit-learn: joblib (`model.joblib`)

```python
import os

from google.cloud import storage
from sklearn import datasets
from sklearn.ensemble import RandomForestClassifier
import joblib

digits = datasets.load_digits()
classifier = RandomForestClassifier()
classifier.fit(digits.data, digits.target)

artifact_filename = 'model.joblib'

# Save model artifact to local filesystem (doesn't persist)
local_path = artifact_filename
joblib.dump(classifier, local_path)

# Upload model artifact to Cloud Storage
model_directory = os.environ['AIP_MODEL_DIR']
storage_path = os.path.join(model_directory, artifact_filename)
blob = storage.blob.Blob.from_string(storage_path, client=storage.Client())
blob.upload_from_filename(local_path)
```

## Notes

- TensorFlow: export a TensorFlow SavedModel directory. With Keras use `tf.keras.Model.save`; with an Estimator use `tf.estimator.Estimator.export_saved_model`; otherwise use `tf.saved_model.save` or `tf.compat.v1.saved_model.SavedModelBuilder`.
- PyTorch: package the artifacts into a model archive (`.mar`) that includes a default or custom handler script. The prebuilt PyTorch images expect the archive to be named `model.mar`, so set the model-name to 'model' when creating the archive.
- XGBoost: export `model.bst` with `xgboost.Booster`'s `save_model` method, or `model.joblib` with the `joblib` library; "Your model artifact's filename must exactly match one of these options." The source also shows a `joblib` variant of the XGBoost example (omitted here).
- scikit-learn: export `model.joblib` with the `joblib` library; standard scikit-learn estimators or scikit-learn pipelines can be exported.
- TensorFlow without Keras or an Estimator: use the `serve` tag and the `serving_default` signature when you export the SavedModel so Agent Platform can serve it. Keras and Estimator handle this automatically.
- TensorFlow server-side request batching: include config/batching_parameters_config in the same Cloud Storage directory as the `saved_model.pb` file (see TensorFlow Serving batching configuration).
- For serving, create a `Model` with the prebuilt container for inference matching the TensorFlow, XGBoost or scikit-learn version used for training.
- For more advanced PyTorch workflows the source recommends custom containers instead of the prebuilt PyTorch serving image.
- Explanations from a TensorFlow prebuilt container need additional export requirements. Vertex Explainable AI is deprecated: "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- The generative-AI side of Model Registry and serving is in `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-custom-container.md](./use-custom-container.md)
- [custom-container-requirements.md](./custom-container-requirements.md)
- [optimized-tensorflow-runtime.md](./optimized-tensorflow-runtime.md)
