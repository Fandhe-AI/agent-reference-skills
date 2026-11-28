---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up
---

# Set up Ray on Agent Platform

Prerequisites for Ray on Gemini Enterprise Agent Platform: billing, gcloud CLI and the Agent Platform API, knowledge of open-source Ray, the Agent Platform SDK for Python with Ray extras, and optional BigQuery, VPC Service Controls and custom container image setup.

## Signature / Usage

Install the SDK in Workbench or another interactive Python environment, then restart the kernel before importing packages:

```bash
# The latest image in the Ray cluster includes Ray 2.47
# The latest supported Python version is Python 3.11.
$ pip install google-cloud-aiplatform[ray]
```

## Notes

- Setup steps: (1) set up billing, install the gcloud CLI and enable the Agent Platform API (`aiplatform.googleapis.com`); (2) prerequisite: know how to develop programs with open-source Ray; (3) install the Ray on Agent Platform SDK for Python, a version of the Agent Platform SDK for Python that includes the Ray Client, the Ray BigQuery connector, Ray cluster management and predictions on Agent Platform (in the console, a Colab Enterprise notebook guides you through installation after you create a cluster); (4) optional: create a new BigQuery dataset or use an existing one if you plan to read from BigQuery; (5) optional: enable VPC Service Controls and specify a VPC network when you create a cluster, to mitigate the risk of data exfiltration; (6) optional: host a custom container image on Artifact Registry to add Python dependencies not included with the prebuilt images; (7) optional: if you specify a VPC network, an auto mode VPC network in your project is highly recommended.
- Versions: the latest image in the Ray cluster includes Ray 2.47; the latest supported Python version is Python 3.11.
- VPC: the best setup is one auto mode VPC network per project. Custom mode VPC networks and multiple VPC networks in the same project aren't supported and may cause cluster creation to fail. If you enable VPC Service Controls, you can't reach resources outside the perimeter, such as files in a Cloud Storage bucket.
- Previously Ray on Vertex AI. In a Vertex AI Workbench notebook that uses the Deep Learning VM as the machine image, Ray and the Agent Platform SDK for Python are pre-installed (the source's sentence is cut off after "Python, TensorFlow Enterprise").
- Code that runs on the cluster and calls Google services such as BigQuery authenticates as the Gemini Enterprise Agent Platform Custom Code Service Agent.
- Security: follow Ray best practices (run trusted code on trusted networks). Deployment of Ray in your cloud instances falls under the shared responsibility model; see security bulletin GCP-2024-020 at https://docs.cloud.google.com/support/bulletins#gcp-2024-020.
- Supported locations: see the "Feature availability" table at https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#available-regions (Ray on Agent Platform for custom model training).
- The develop-application page writes the same install with the package name quoted: `pip install "google-cloud-aiplatform[ray]"`.
- The source also shows a Colab / Workbench example notebook (`ray_cluster_management.ipynb`).
- VPC Service Controls is covered by `gcp-security`, BigQuery by `gcp-bigquery`, Artifact Registry by `gcp-devops`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ray-overview.md](./ray-overview.md)
- [ray-create-cluster.md](./ray-create-cluster.md)
