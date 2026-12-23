# Model Launcher

Beta feature that sets up and runs a pre-selected model in a vLLM or SGLang container on a DGX device or cluster from NVIDIA Sync, with OpenCode set up to use it and an OpenAI-compatible endpoint.

## Signature / Usage

```text
NVIDIA Sync > Settings > Models > select device or cluster > Start Model
```

Get the model ID from a local terminal by querying `/v1/models`. Replace `<base-url>` with the base URL, including `/v1`:

```bash
curl --fail --show-error "<base-url>/models"
```

If you configured a LAN API key, add `-H "Authorization: Bearer <api-key>"` to the command.

## Options / Props

Recipes by selected hardware:

| Selected hardware | Model | Container image | Tensor parallelism |
| --- | --- | --- | --- |
| 1 DGX Spark | Qwen3.8 27B NVFP4 | `eugr/spark-vllm:nightly-20261002` | 1 |
| 2-3 DGX Sparks | Qwen3.8 27B NVFP4 | `eugr/spark-vllm:nightly-20261002` | 2 |
| 4-8 DGX Sparks | Qwen3.8 27B NVFP4 | `eugr/spark-vllm:nightly-20261002` | 4 |
| 1 DGX Station GB300 | GLM 5.3 Flash NVFP4 | `eugr/spark-vllm:station-20261001` | 1 |
| 2 DGX Stations GB300 | Amazon Ergo MXFP4 | `lmsysorg/sglang:ergo` | 2 |

Actions and access modes:

| Name | Type | Description |
| --- | --- | --- |
| Set Up | stage | Downloads the container and model, configures the container run command, and provides endpoint configuration choices. For a cluster, copies the container and model from the primary node to the other devices that run the model |
| Launch | stage | Starts the inference container and loads the model |
| Start Model / Stop Model | action | Settings > Models, or Start / Stop in the system tray once the model is set up |
| Launch OpenCode | action | Settings > Models, or OpenCode in the system tray; starts OpenCode on the remote device and opens its web app in your browser |
| Localhost | access mode | The endpoint runs on the loopback device on the remote and connects to localhost on your laptop through a secure SSH tunnel; all other access is blocked |
| LAN | access mode | The endpoint is available through the remote's IP address on your LAN so any device on your network can access it over unencrypted HTTP |
| API key | setting | Optional for LAN; requests over LAN require the key, Localhost does not |

Inference API base URL (ends in `/v1`):

| Access | Base URL |
| --- | --- |
| Localhost | `http://127.0.0.1:<port>/v1` |
| Direct LAN access | `http://<ip-address>:<port>/v1` |
| Tailscale | The SSH tunnel URL that Sync shows (already includes `/v1`) |

## Notes

- Sync matches your device or cluster to a known set of published recipes and downloads the model and inference container.
- Multi-Spark: the current feature runs the model on one, two, or four Sparks. Qwen3.8 27B cannot use a three-way split with vLLM, so a three-Spark cluster runs it on two Sparks. Clusters of five or more Sparks use four; after you select the head (primary) node, Sync shows which four Sparks will run the model.
- Setup: for a single DGX device, start from the system tray prompt after connecting, or from Settings > Models. A cluster requires the Cluster Assistant: the Model Launcher needs its metadata and does not work on a cluster without it. You must select a primary (head) node that serves the endpoint. The Model Launcher works with any topology set up by the Cluster Assistant. For a cluster, models on individual nodes are disabled and everything goes through the primary node.
- Copies between devices use the high-speed network, except on a four-Spark ring, which uses the management network.
- Download: Sync shows the model and container sizes before setup (Amazon Ergo's model files alone take about 589 GiB on each Station), then elapsed time, percent complete, size on disk, download speed, and an estimate of the time left as those values are known. The container image also has to be unpacked and checked.
- Security: stop the model before switching between Localhost and LAN. You can change the mode while Sync is disconnected if the devices are still reachable and Sync confirms that the model is stopped; the change takes effect the next time you start the model. The LAN API key keeps devices from unintentionally discovering and using the endpoint, but the connection is still HTTP, so it does not protect the endpoint against an attacker.
- Launching: connect to the device (or the primary node), start the model, and wait for Running before you launch OpenCode or use the endpoint. The first start builds runtime artifacts that later starts reuse. The first Amazon Ergo start can take about 16 minutes; if Sync shows its ten-minute notice that startup has reported no change, choose Keep waiting while startup is making progress. Follow progress in an SSH terminal with `docker logs -f <container-name>` and watch resources in the Resource Monitor.
- Starting the server reserves memory for the model; Stop Model frees it and keeps the downloaded and runtime files cached. If the container does not start, Sync alerts you with resolution guidance, after which you can Retry.
- Client setup: create or choose a custom provider, enter the inference API base URL and model ID, and the API key if you use one for LAN.
- OpenCode is an open source coding harness with a browser interface, set up as a Sync custom app. It runs on the remote device (the head node for a cluster) and only has access to files and actions there. Sync creates `~/opencode/AGENTS.md` with device guidance if the file does not already exist, and on supported Sparks installs Spark skills under `~/opencode/.opencode/skills/`. These are OpenCode skills, separate from Claude Code Agent Skills. Uninstalling the model leaves your OpenCode workspace and sessions in place.
- If Sync disconnects: with Localhost, closing the SSH tunnel stops access from your laptop until you reconnect to the device or primary node. With LAN, the endpoint stays available until Sync or you explicitly stop the container.
- Earlier docs (0.148.0-153) said LAN access listens on every network the device is connected to, including VPNs. The current page does not restate this; treat LAN access as exposed accordingly.
- Added in NVIDIA Sync 0.148.0-153 (beta). Release 0.162.0-9 adds download percentage, time remaining, and download rate. See [troubleshooting.md](./troubleshooting.md) for recovery actions, model status meanings, and remote file locations.
- For other models, see the NVIDIA Playbooks (dgx-spark skill).
- Source: https://docs.nvidia.com/sync/latest/models.html (NVIDIA Sync 0.162.0-9, last updated Dec 10, 2026, retrieved 2026-12-23).
- Source: https://docs.nvidia.com/sync/latest/models/troubleshooting.html (changing the access mode while disconnected; last updated Dec 10, 2026, retrieved 2026-12-23).

## Related

- [troubleshooting.md](./troubleshooting.md)
- [Cluster Assistant](../cluster/cluster-assistant.md)
- [Direct Connections](../connections/direct-connections.md)
- [Custom Applications](../applications/custom-applications.md)
