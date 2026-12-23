# Guide: Host OpenEnv Environments for Reinforcement Learning

Run an OpenEnv environment server in a box and connect the OpenEnv client on your training machine through a bearer-token-protected public URL, one box per rollout.

## Signature / Usage

```bash
export UPSTASH_BOX_API_KEY=box_xxxxxxxxxxxxxxxxxxxxxxxx
```

```bash
pip install upstash-box httpx "openenv>=0.9.0"
pip install "git+https://github.com/meta-pytorch/OpenEnv.git@be4c71432b20570e2748c1c940ab942850a5ee60#subdirectory=envs/coding_env"
```

```python title="env_box.py"
import asyncio

import httpx
from upstash_box import AsyncBox

PACKAGE = "git+https://github.com/meta-pytorch/OpenEnv.git@be4c71432b20570e2748c1c940ab942850a5ee60#subdirectory=envs/coding_env"
APP = "coding_env.server.app:app"
# pip installs uv under ~/.local/bin, which is not on the box's PATH
UVX = f"~/.local/bin/uvx --from '{PACKAGE}'"


async def start_env(box: AsyncBox) -> tuple[str, dict]:
    install = await box.exec.command(f"pip install -q uv && {UVX} uvicorn --version")
    if install.exit_code != 0:
        raise RuntimeError(install.result)
    await box.exec.command(f"nohup {UVX} uvicorn {APP} --host 0.0.0.0 --port 8000 > server.log 2>&1 &")

    preview = await box.get_public_url(8000, bearer_token=True)
    headers = {"Authorization": f"Bearer {preview.token}"}
    if not await is_ready(preview.url, headers):
        log = await box.exec.command("cat server.log")
        raise RuntimeError(f"environment server did not start:\n{log.result}")
    return preview.url, headers


async def is_ready(url: str, headers: dict) -> bool:
    async with httpx.AsyncClient(headers=headers) as client:
        for _ in range(60):
            try:
                response = await client.get(f"{url}/health")
                if response.status_code == 200:
                    return True
            except httpx.RequestError:
                pass
            await asyncio.sleep(1)
    return False
```

```python title="episode.py"
import asyncio

from coding_env import CodeAction, CodingEnv
from upstash_box import AsyncBox

from env_box import start_env


async def main():
    box = await AsyncBox.create(runtime="python")
    try:
        url, headers = await start_env(box)
        async with CodingEnv(base_url=url, headers=headers) as env:
            await env.reset()
            result = await env.step(CodeAction(code="print(sum(range(10)))"))
            print(result.observation.stdout)
    finally:
        await box.delete()


asyncio.run(main())
```

Run rollouts in parallel, one box each:

```python title="parallel.py"
import asyncio

from coding_env import CodeAction, CodingEnv
from upstash_box import AsyncBox

from env_box import start_env

SNIPPETS = [f"print(100 // {n})" for n in range(8)]


async def rollout(code: str) -> tuple[int, str]:
    box = await AsyncBox.create(runtime="python")
    try:
        url, headers = await start_env(box)
        async with CodingEnv(base_url=url, headers=headers) as env:
            await env.reset()
            observation = (await env.step(CodeAction(code=code))).observation
            return observation.exit_code, observation.stdout.strip()
    finally:
        await box.delete()


async def main():
    rollouts = [rollout(code) for code in SNIPPETS]
    outputs = await asyncio.gather(*rollouts, return_exceptions=True)
    print(outputs)


asyncio.run(main())
```

## Options / Props

| Customization | How |
| --- | --- |
| Another environment | Point `PACKAGE` and `APP` at another environment in the OpenEnv repo and use its client and action classes |
| Extra dependencies | Check the environment's Dockerfile and install them in the box first |
| Heavy installs | Install once, take a snapshot, create each box from it |
| Several sessions per box | The coding environment accepts up to 8 clients; set `MAX_CONCURRENT_ENVS` in the start command |

## Notes

- The docs tested with `upstash-box` 0.4, `openenv` 1.0, and the coding environment at commit `be4c714`; the same commit is installed locally and in the box
- Keep `bearer_token=True`: the URL runs arbitrary Python sent by the client. A `401` means the client was created without `headers`
- `environment server did not start` ends with the server log from the box
- Each rollout deletes its box in `finally`; `return_exceptions=True` keeps the other rollouts running when one fails
- Source: https://upstash.com/docs/box/guides/openenv (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Train a Code Model with TRL](./guides-trl-grpo-training.md)
- [Public URLs](./preview.md)
- [Snapshots](./snapshots.md)
