# Guide: Train a Code Model with TRL and Sandboxed Rewards

Train a model to write code with TRL's `GRPOTrainer`. Each training step generates a batch of completions, and every completion runs against a test suite in its own Upstash Box, so model-written code never runs on your training machine. The share of tests a completion passes is its reward.

## Signature / Usage

Set up (Box API key from the Upstash Console; tested with `trl` 1.18 and `upstash-box` 0.4):

```bash
export UPSTASH_BOX_API_KEY=box_xxxxxxxxxxxxxxxxxxxxxxxx
```

```bash
pip install upstash-box trl datasets
```

Tasks (`tasks.py`; each task is a prompt the model continues, a reference solution and banned words; the harness is the program that runs in the box):

tasks.py:

```python
import random

DEDUPE = '''def dedupe(xs: list[int]) -> list[int]:
    """Remove duplicates from xs, keeping the first occurrence of each value."""
'''

RUNNING_MAX = '''def running_max(xs: list[int]) -> list[int]:
    """Return a list where item i is the largest value in xs[: i + 1]."""
'''

EVENS_FIRST = '''def evens_first(xs: list[int]) -> list[int]:
    """Return the even values of xs, then the odd values, each in their original order."""
'''


def dedupe(xs):
    return list(dict.fromkeys(xs))


def running_max(xs):
    return [max(xs[: i + 1]) for i in range(len(xs))]


def evens_first(xs):
    return [x for x in xs if x % 2 == 0] + [x for x in xs if x % 2]


TASKS = {
    DEDUPE: {
        "name": "dedupe",
        "reference": dedupe,
        "banned": ["import", "fromkeys"],
    },
    RUNNING_MAX: {
        "name": "running_max",
        "reference": running_max,
        "banned": ["import", "accumulate"],
    },
    EVENS_FIRST: {
        "name": "evens_first",
        "reference": evens_first,
        "banned": ["import", "sorted", ".sort("],
    },
}

rng = random.Random(0)
TESTS = [
    [],
    [3, 1, 3, 2, 1],
    [rng.randint(-5, 5) for _ in range(50)],
    [rng.randint(-1000, 1000) for _ in range(500)],
]

HARNESS = """import json

{prompt}{body}

outputs = []
for xs in {tests}:
    try:
        outputs.append({name}(xs))
    except Exception:
        outputs.append(None)
print(json.dumps(outputs, default=str))
"""
```

Reward function (`rewards.py`): keeps the function body of a completion, builds the harness and runs it in a box with a 2 second timeout; the outputs are compared with the reference on your machine, so a completion cannot change its own grade; a crash, timeout or banned word gives `-1`:

rewards.py:

```python
import asyncio
import json

from upstash_box import AsyncBox

from tasks import HARNESS, TASKS, TESTS

TIMEOUT_MS = 2000


def function_body(completion: str) -> str:
    lines = []
    for line in completion.splitlines():
        if line and not line.startswith("    "):
            break
        lines.append(line)
    return "\n".join(lines).rstrip()


async def score(box: AsyncBox, prompt: str, completion: str) -> float:
    task = TASKS[prompt]
    body = function_body(completion)
    if not body.strip() or any(word in body for word in task["banned"]):
        return -1.0

    code = HARNESS.format(prompt=prompt, body=body, tests=TESTS, name=task["name"])
    try:
        run = await box.exec.code(code=code, lang="python", timeout=TIMEOUT_MS)
        outputs = json.loads(run.result.strip().splitlines()[-1])
    except Exception:
        return -1.0
    if run.exit_code != 0 or not isinstance(outputs, list) or len(outputs) != len(TESTS):
        return -1.0

    expected = [task["reference"](xs) for xs in TESTS]
    return sum(o == e for o, e in zip(outputs, expected)) / len(TESTS)


async def create_pool(size: int) -> list[AsyncBox]:
    creates = [AsyncBox.create(runtime="python") for _ in range(size)]
    results = await asyncio.gather(*creates, return_exceptions=True)
    pool = [box for box in results if isinstance(box, AsyncBox)]
    if len(pool) < size:
        await delete_pool(pool)
        raise RuntimeError(f"created {len(pool)} of {size} boxes")
    return pool


async def score_batch(pool, prompts, completions) -> list[float]:
    jobs = [
        score(pool[i % len(pool)], prompt, completion)
        for i, (prompt, completion) in enumerate(zip(prompts, completions))
    ]
    return await asyncio.gather(*jobs)


async def delete_pool(pool) -> None:
    await asyncio.gather(*[box.delete() for box in pool], return_exceptions=True)
```

Training (`train.py`): the pool has one box per completion in a step (64 with these settings), created once before training, reused at every step and deleted when training ends:

train.py:

```python
import asyncio

from datasets import Dataset
from trl import GRPOConfig, GRPOTrainer

from rewards import create_pool, delete_pool, score_batch
from tasks import TASKS

MODEL = "Qwen/Qwen3-0.6B-Base"
BATCH_SIZE = 16
ACCUMULATION_STEPS = 4
POOL_SIZE = BATCH_SIZE * ACCUMULATION_STEPS
NUM_GENERATIONS = 8

loop = asyncio.new_event_loop()
pool = []


def reward(prompts, completions, **kwargs):
    return loop.run_until_complete(score_batch(pool, prompts, completions))


config = GRPOConfig(
    output_dir="grpo-box",
    per_device_train_batch_size=BATCH_SIZE,
    gradient_accumulation_steps=ACCUMULATION_STEPS,
    num_generations=NUM_GENERATIONS,
    max_completion_length=128,
    learning_rate=8e-6,
    max_steps=10,
    logging_steps=1,
    report_to="none",
)
trainer = GRPOTrainer(
    model=MODEL,
    reward_funcs=reward,
    args=config,
    train_dataset=Dataset.from_list([{"prompt": prompt} for prompt in TASKS] * 100),
)

try:
    pool = loop.run_until_complete(create_pool(POOL_SIZE))
    trainer.train()
finally:
    loop.run_until_complete(delete_pool(pool))
```

```bash
python train.py
```

## Options / Props

| Setting | Meaning |
|---|---|
| `BATCH_SIZE`, `ACCUMULATION_STEPS` | Completions per step is `BATCH_SIZE * ACCUMULATION_STEPS`; the box pool size follows it |
| `NUM_GENERATIONS` | Must divide the number of completions in a step |
| `TIMEOUT_MS` | Per-completion execution timeout in the box (2000) |
| `MODEL` | `Qwen/Qwen3-0.6B-Base`; prompts are written for a base model that continues the code |
| `max_steps` | 10 only checks that everything works; raise it to train for real |

## Notes

- Source: https://upstash.com/docs/box/guides/trl-grpo-training (fetched 2026-12-10 from upstash/docs `cf874bcd`; no version pin on the site). The page is new in 2026-12
- Reported result (docs): with 500 completions per step (`BATCH_SIZE = 20`, `ACCUMULATION_STEPS = 25`, `NUM_GENERATIONS = 50`) on one 48 GB GPU in a pool of 500 boxes, the mean reward rose from 0.20 at step 1 to 1.00 at step 8; creating 500 boxes took 24 seconds and scoring a step took 2 to 4 seconds
- Troubleshooting (docs): if every reward is `-1`, print `run.result` in `score`; a `bf16/gpu` error means no GPU (add `use_cpu=True, bf16=False` to `GRPOConfig`); delete boxes left after a crash from the Upstash Console
- Signature check: `AsyncBox.create(runtime=...)`, `box.exec.code(code=, lang=, timeout=)` and `run.exit_code` / `run.result` were checked against the PyPI `upstash-box` 0.4.1 wheel (checked 2026-12-10)
- The box runs model-written code; this relies on the boxes being disposable sandboxes and the grading happening outside them

## Related

- [Shell](./shell.md)
- [Quickstart](./quickstart.md)
