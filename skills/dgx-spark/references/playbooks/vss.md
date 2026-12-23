# Build a Video Search and Summarization (VSS) Agent

Deploy NVIDIA's VSS blueprint on DGX Spark combining VLM, LLM, and RAG for real-time video summarization, Q&A, and alerts, in local or hybrid deployment modes.

## Signature / Usage

Install Git LFS if it is not already present:

```bash
sudo apt-get install -y git-lfs && git lfs install
```

```bash
## Clone the VSS AI Blueprint repository
git clone https://github.com/NVIDIA-AI-Blueprints/video-search-and-summarization.git
cd video-search-and-summarization
git checkout tags/v3.2.0
git lfs install
git lfs pull
```

```bash
## Log in to NVIDIA Container Registry
docker login nvcr.io
## Username: $oauthtoken
## Password: <PASTE_NGC_API_KEY_HERE>
```

Standard VSS with a remote LLM on DGX Spark. Choose one of the three scenarios and run only its commands:

Adapted (not in the official docs): the `--llm` placeholder is quoted, because the shell reads a bare `<...>` as a redirection.

```bash
## Start Standard VSS (Base)
## Set NGC CLI API key and Hugging Face token (required for VA-MCP)
export NGC_CLI_API_KEY='your_ngc_api_key'
export HF_TOKEN='hf_your_token_here'
export LLM_ENDPOINT_URL=https://your-llm-endpoint.com
deploy/docker/scripts/dev-profile.sh up -p base -H DGX-SPARK --use-remote-llm --llm "<REMOTE LLM MODEL NAME>"

## Start Standard VSS (Alert Verification)
export NGC_CLI_API_KEY='your_ngc_api_key'
export LLM_ENDPOINT_URL=https://your-llm-endpoint.com
deploy/docker/scripts/dev-profile.sh up -p alerts -m verification -H DGX-SPARK --use-remote-llm --llm "<REMOTE LLM MODEL NAME>"

## Start Standard VSS (Real-Time Alerts)
export NGC_CLI_API_KEY='your_ngc_api_key'
export LLM_ENDPOINT_URL=https://your-llm-endpoint.com
deploy/docker/scripts/dev-profile.sh up -p alerts -m real-time -H DGX-SPARK --use-remote-llm --llm "<REMOTE LLM MODEL NAME>"
```

Then open `http://localhost:7777`.

**Warning:** the following teardown command destroys all processed video data and analysis results. Run it only to remove the deployment:

```bash
## For Standard VSS deployment
deploy/docker/scripts/dev-profile.sh down
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Cosmos Reason 2 VLM (8B) | model | local vision-language processing |
| Nemotron Nano 9B v2 | model | optional, alert workflows |
| DeepStream | pipeline | optional CV automation |

## Notes

- Requires DGX OS 7.4.0+, driver 580.95.05+, CUDA 13.0, Docker + Docker Compose, NGC API Key
- Requires >10GB available in `/tmp/`
- Docker must use the NVIDIA Container Runtime: `sudo nvidia-ctk runtime configure --runtime=docker`, then `sudo systemctl restart docker`
- Step 4 of the playbook also starts a root background script that disables hugepages and drops the system caches every 3 seconds to optimize memory use; it is not reproduced here
- Rollback: `deploy/docker/scripts/dev-profile.sh down` destroys all processed video data and analysis results
- Duration: 30-45 minutes plus processing time
- Adapted from the official docs: the `--llm "<REMOTE LLM MODEL NAME>"` placeholder was quoted.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-vss/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Live VLM WebUI](./live-vlm-webui.md)
- [Multi-modal Inference](./multi-modal-inference.md)
