# Install and Use Isaac Sim and Isaac Lab

Build Isaac Sim (Omniverse-based robotics simulation) and Isaac Lab (RL framework on top of Isaac Sim) from source on DGX Spark for developing and testing robotics applications.

## Signature / Usage

Install GCC/G++ 11 and Git LFS, and confirm that version 11.x is the default compiler:

```bash
sudo apt update && sudo apt install -y gcc-11 g++-11
sudo update-alternatives --install /usr/bin/gcc gcc /usr/bin/gcc-11 200
sudo update-alternatives --install /usr/bin/g++ g++ /usr/bin/g++-11 200
sudo apt install git-lfs
gcc --version
g++ --version
```

```bash
git clone --depth=1 --recursive --branch=v6.2.0 https://github.com/isaac-sim/IsaacSim
cd IsaacSim
git lfs install
git lfs pull
```

```bash
./build.sh
```

```bash
export ISAACSIM_PATH="${PWD}/_build/linux-aarch64/release"
export ISAACSIM_PYTHON_EXE="${ISAACSIM_PATH}/python.sh"
```

Run Isaac Sim, then close it before continuing with Isaac Lab:

Adapted (not in the official docs): shell variables are double-quoted in the commands on this page.

```bash
export LD_PRELOAD="$LD_PRELOAD:/lib/aarch64-linux-gnu/libgomp.so.1"
"${ISAACSIM_PATH}/isaac-sim.sh"
```

```bash
cd ..
git clone --branch=release/3.0.0 https://github.com/isaac-sim/IsaacLab
cd IsaacLab
git checkout --detach 4b081ff69eee56bb65137b762f2d265eb92ec36e
git submodule update --init --recursive
```

```bash
echo "ISAACSIM_PATH=$ISAACSIM_PATH"
ln -sfn "${ISAACSIM_PATH}" "${PWD}/_isaac_sim"
ls -l "${PWD}/_isaac_sim/python.sh"
```

```bash
sudo apt update
sudo apt install -y cmake build-essential python3.12-dev libx11-dev libxrandr-dev libxinerama-dev libxcursor-dev libxi-dev libgl1-mesa-dev
./isaaclab.sh --install
```

Validate with headless training:

```bash
export LD_PRELOAD="$LD_PRELOAD:/lib/aarch64-linux-gnu/libgomp.so.1"
./isaaclab.sh train --rl_library rsl_rl --task Isaac-Velocity-Rough-H1 physics=isaacsim_physx --viz none
```

## Notes

- Isaac Sim is pinned to `v6.2.0`; Isaac Lab to branch `release/3.0.0` at commit `4b081ff69eee56bb65137b762f2d265eb92ec36e`
- Requires GCC/G++ 11, Git LFS, min 50GB storage, X11 dev libraries for Isaac Lab
- No container image used; built natively on DGX OS
- Isaac Lab training supports headless or visualization modes
- Duration: 30 minutes; Risk: Medium
- Adapted from the official docs: shell variables in the commands were double-quoted to prevent word splitting and globbing.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-isaac/README.md (commit c2de3ce, 2026-12-18)

## Related

- [CUDA-X Data Science](./cuda-x-data-science.md)
