# Open WebUI with Ollama

Deploy the self-hosted Open WebUI chat interface with integrated Ollama on DGX Spark, accessible from a local browser with GPU-accelerated inference and persistent storage.

## Signature / Usage

Manual path, on a desktop session of the DGX Spark:

```bash
docker pull ghcr.io/open-webui/open-webui:ollama
```

```bash
docker run -d -p 8080:8080 --gpus=all \
  -v open-webui:/app/backend/data \
  -v open-webui-ollama:/root/.ollama \
  --name open-webui ghcr.io/open-webui/open-webui:ollama
```

Cleanup (Warning: the last command permanently deletes all Open WebUI data and downloaded models):

```bash
docker stop open-webui
docker rm open-webui
```

```bash
docker rmi ghcr.io/open-webui/open-webui:ollama
```

```bash
docker volume rm open-webui open-webui-ollama
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| ghcr.io/open-webui/open-webui:ollama | container | Open WebUI bundled with Ollama (image about 7 GB) |
| gpt-oss:20b | model | about 15 GB |
| qwen3.6:latest | model | about 25 GB |

## Notes

- Remote path: run NVIDIA Sync on the client computer and add a custom app (port `12000`); paste the launch script into the **Launch Script** field instead of running it in a terminal. NVIDIA Sync runs it on the DGX Spark over SSH and forwards the client-side port, so open `http://localhost:12000` on the client
- Manual setup accesses the UI directly at `http://localhost:8080`; `-p 8080:8080` publishes it on every interface, so use it only on a trusted network, or bind it to the device with `-p 127.0.0.1:8080:8080`
- If port 12000 is already in use, stop the conflicting service, or switch to a port free on both the laptop and the DGX Spark in all three places: Custom App **Port**, the host port in the launch script (`-p <port>:8080`, then recreate the container), and the browser URL
- Add your user to the `docker` group (`sudo usermod -aG docker "$USER"`, then `newgrp docker`) if Docker commands need sudo
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-open-webui/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Ollama](./ollama.md)
- [Connect Remotely to Your AI Compute](./connect-to-your-spark.md)
