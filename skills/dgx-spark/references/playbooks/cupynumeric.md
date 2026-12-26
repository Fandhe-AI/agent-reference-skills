# Run cuPyNumeric Across Two DGX Sparks

Distributed NumPy-compatible workloads beyond single-GPU memory: share a conda environment with cuPyNumeric over NFS between two DGX Sparks and launch with Legate / MPI. The worked check is a 20k x 20k matrix multiplication on one node and on two nodes.

## Signature / Usage

Set the interconnect addresses on **both nodes** (match the IPs assigned during cluster setup):

Adapted (not in the official docs): variable expansions in the commands on this page are double-quoted.

```bash
## Define network configuration - run on BOTH nodes
export SERVER_IP="192.168.100.11"    # Server node interconnect IP
export CLIENT_IP="192.168.100.10"    # Client node interconnect IP
export IB_SUBNET="192.168.100.0/24"  # Interconnect subnet

## Make these persistent across sessions
echo 'export SERVER_IP="192.168.100.11"' >> ~/.bashrc
echo 'export CLIENT_IP="192.168.100.10"' >> ~/.bashrc
echo 'export IB_SUBNET="192.168.100.0/24"' >> ~/.bashrc
```

Verify the hardware and check for conflicting configuration on **both nodes**:

```bash
## Check GPU availability
nvidia-smi

## Verify CUDA installation
nvcc --version

## Confirm interconnect interfaces (names vary by port used)
ip link show | grep -E 'enp1|enP2'
ibdev2netdev
```

```bash
## Check for existing IPs on interconnect interfaces
ip addr show | grep -A 3 -E 'enp1|enP2'

## List existing netplan configs
ls /etc/netplan/

## Check for existing SSH config that may conflict with cluster SSH keys
cat ~/.ssh/config 2>/dev/null || echo "No existing SSH config"

## Check if NFS server is already running
systemctl is-active nfs-server 2>/dev/null || echo "NFS server not running"
```

Allow MPI traffic on the interconnect interfaces on **both nodes** (replace interface names if they differ):

Adapted (not in the official docs): each rule is limited to sources in `IB_SUBNET`.

```bash
sudo ufw allow in on enp1s0f0np0 from "${IB_SUBNET}"
sudo ufw allow in on enp1s0f1np1 from "${IB_SUBNET}"
sudo ufw allow in on enP2p1s0f0np0 from "${IB_SUBNET}"
sudo ufw allow in on enP2p1s0f1np1 from "${IB_SUBNET}"
```

NFS share, on the **server node** (`$SERVER_IP`):

```bash
## 1. Create the shared folder
mkdir -p "${HOME}/shared"

## 2. Install NFS server
sudo apt update
sudo apt install nfs-kernel-server -y

## 3. Configure exported directory
echo "/home/${USER}/shared ${CLIENT_IP}(rw,sync,no_subtree_check)" | sudo tee -a /etc/exports

## 4. Start and enable the NFS service
sudo systemctl enable nfs-server
sudo systemctl start nfs-server

## 5. Reload exports (required — systemctl start is a no-op if already running)
sudo exportfs -ra

## 6. Verify the export is active
sudo exportfs -v
## Expected output should include a line like:
## /home/<your-username>/shared  192.168.100.10(rw,sync,...)

## 7. Configure firewall to allow client access
sudo ufw allow from "${CLIENT_IP}" to any port 2049 proto tcp

## 8. Verify server listening
ss -tulpn | grep 2049
## Expected:
## tcp   LISTEN 0  64  0.0.0.0:2049  0.0.0.0:*
## tcp   LISTEN 0  64     [::]:2049     [::]:*
```

On the **client node** (`$CLIENT_IP`):

Adapted (not in the official docs): `_netdev,nofail` was added to the `/etc/fstab` options so that boot does not wait on or fail because of the NFS server.

```bash
## 1. Install NFS client tools
sudo apt install nfs-common -y

## 2. Create mount folder
mkdir -p "${HOME}/shared"

## 3. Mount NFS
## NFSv4 without fsid=0 requires the full server-side path.
## If both machines share the same username, $USER expands correctly.
## If the server has a different username, replace $USER with the server's username.
sudo mount -t nfs -o vers=4 "${SERVER_IP}:/home/${USER}/shared" "${HOME}/shared"

## 4. Verify mount
mount | grep nfs
nfsstat -m

## 5. Enable automatic mount at boot (optional)
echo "${SERVER_IP}:/home/${USER}/shared ${HOME}/shared nfs4 defaults,_netdev,nofail 0 0" | sudo tee -a /etc/fstab
```

Install Miniforge into the share, on the **server node**:

Adapted (not in the official docs): a `less` step was added to inspect the downloaded installer before running it, and the installer file is removed with `rm` instead of `rm -rf`.

```bash
## Create directory and download Miniforge for ARM64
mkdir -p ~/shared/miniforge3
wget https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-aarch64.sh -O ~/shared/miniforge3/miniforge.sh

less ~/shared/miniforge3/miniforge.sh

## Install Miniforge
bash ~/shared/miniforge3/miniforge.sh -b -u -p ~/shared/miniforge3

## Clean up installer
rm ~/shared/miniforge3/miniforge.sh

## Initialize conda for bash and zsh
~/shared/miniforge3/bin/conda init bash
~/shared/miniforge3/bin/conda init zsh

## Reload shell configuration
source ~/.bashrc
```

On the **client node**, initialize conda (Miniforge is already installed over NFS):

```bash
## Initialize conda for bash and zsh (Miniforge is already installed via NFS)
~/shared/miniforge3/bin/conda init bash
~/shared/miniforge3/bin/conda init zsh

## Reload shell configuration
source ~/.bashrc
```

Create the environment on the **server node**, then check `which conda` points into `~/shared/miniforge3` on **both nodes**:

```bash
## Create new conda environment with cuPyNumeric installed
conda create -n cupynumeric -c legate cupynumeric

## Verify the environment was created in the shared location
conda env list
## The cupynumeric environment should be listed under ~/shared/miniforge3/envs/
```

Validate the installation on **each node**:

Adapted (not in the official docs): `raise` was added to both `except` blocks so that a failed check exits with a non-zero status.

```bash
cat > test_cupynumeric.py << 'EOF'
import numpy as np
try:
    import cupynumeric as cn
    print("cuPyNumeric imported successfully")

#    # Create test array
    x = cn.ones((1000, 1000))
    result = cn.sum(x)
    assert result == 1000000, f"wrong result: {result}"
    print("cuPyNumeric basic test passed")
except ImportError as e:
    print(f"Failed to import cuPyNumeric: {e}")
    raise
except Exception as e:
    print(f"Error during test: {e}")
    raise
EOF
```

```bash
## Activate the environment
conda activate cupynumeric

## Run the test
python test_cupynumeric.py
```

Create the MPI hostfile and check MPI across both nodes (on either node, server preferred):

```bash
## Create hostfile with both nodes
echo -e "${CLIENT_IP} slots=1\n${SERVER_IP} slots=1" > "${HOME}/shared/hostfile"
```

```bash
## Test MPI across both nodes
mpirun -n 2 -npernode 1 --hostfile "${HOME}/shared/hostfile" hostname
```

Run the matrix multiplication example on one node and on two:

Adapted (not in the official docs): the `<version-tag>` placeholder is quoted, because the shell reads a bare `<...>` as a redirection; `cd "${HOME}/shared"` was added so that both nodes see the cloned examples at the same path.

```bash
## Check the installed cuPyNumeric version to match the examples repo tag
conda activate cupynumeric
conda list cupynumeric | grep cupynumeric
## Note the version number (e.g., 25.01.00)

## Clone the examples repo at the matching release tag (NOT main).
## Replace <version-tag> with the tag matching your installed version
## (e.g., v25.01.00 — check tags at https://github.com/nv-legate/cupynumeric/tags)
cd "${HOME}/shared"
git clone --branch "<version-tag>" https://github.com/nv-legate/cupynumeric.git
cd cupynumeric

## Run a 20k x 20k matrix multiplication on 1 node and on two nodes.

## Run on one node
legate --launcher mpirun --launcher-extra="--hostfile ${HOME}/shared/hostfile --mca oob_tcp_if_include ${IB_SUBNET} --mca pml ucx" --nodes 1 --gpus 1 --fbmem 40960 --cpus 4 ./examples/gemm.py -n 20000 -i 2

## Run on two nodes
legate --launcher mpirun --launcher-extra="--hostfile ${HOME}/shared/hostfile --mca oob_tcp_if_include ${IB_SUBNET} --mca pml ucx" --nodes 2 --gpus 1 --fbmem 40960 --cpus 4 ./examples/gemm.py -n 20000 -i 2
```

Cleanup, on the **client node** and then on the **server node**:

Adapted (not in the official docs): the source's commented line that force-deletes the whole shared folder was removed, so other data in it is kept.

```bash
## Unmount the NFS share (remove the fstab line first if you added one)
sudo umount "${HOME}/shared"
```

```bash
## Remove the conda environment installed on the NFS share
conda deactivate
conda remove --name cupynumeric --all -y
```

## Options / Props

| Item | Value |
| --- | --- |
| Hardware | Two DGX Sparks, DGX OS (Linux), 128 GB unified memory, direct high-speed interconnect |
| Setup | Shared Miniforge + `cupynumeric` conda env over NFS; Legate / MPI across two nodes |
| `--mca oob_tcp_if_include $IB_SUBNET` | Restricts Open MPI out-of-band TCP to the interconnect subnet |
| `--mca pml ucx` | Uses the UCX point-to-point messaging layer over the interconnect |
| `--hostfile` | Must be an absolute path; prefer `$HOME/shared/hostfile` over `~/shared/hostfile` inside `--launcher-extra` |

## Notes

- Prerequisites: cluster configured with NVIDIA Sync Cluster Assistant (recommended) or the Connect Two Sparks playbook, passwordless SSH between the nodes (including each node to itself over the interconnect IPs), the same username on both (recommended), NVIDIA driver and CUDA toolkit (`nvidia-smi`, `nvcc --version`), `sudo` on both systems and internet access.
- The NFS export, mount and `/etc/fstab` lines use `/home/${USER}/shared`, while the folder is created as `${HOME}/shared`: the source assumes the home directory is `/home/<username>`. Confirm with `echo $HOME` on both nodes and replace the path if it differs.
- Check existing `~/.ssh/config` `IdentityFile` entries before starting: they can override the cluster SSH key.
- Estimated time 60 minutes; risk Medium (changes NFS and firewall settings; wrong interconnect or SSH setup blocks MPI launches). The firewall rules allow all ports from the interconnect subnet, so use them only on a trusted direct link. Run the steps that append to `~/.bashrc`, `/etc/exports` and `/etc/fstab` once.
- Clone the examples repository at the release tag that matches the installed package (`conda list cupynumeric`), not `main`; otherwise examples can fail with `ImportError` for missing symbols.
- If `mpirun` hangs: check SSH to both interconnect IPs (including self), the firewall rules, and that each interconnect interface has only one IP.
- Rollback: remove the NFS export / mount and the `cupynumeric` conda environment; manage or remove the interconnect through the same path used to create the cluster.
- Adapted from the official docs: a `less` inspect step was added for the Miniforge installer and it is removed with `rm`; variable expansions were double-quoted; the firewall rules were limited to `IB_SUBNET`; the examples are cloned under the shared folder; the `<version-tag>` placeholder was quoted; the commented shared-folder deletion was removed; `_netdev,nofail` was added to the `/etc/fstab` line; the test script re-raises errors.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-cupynumeric/README.md (commit c2de3ce, 2026-12-18; README Last Updated 08/12/2026)

## Related

- [Connect Two Sparks](./connect-two-sparks.md)
- [Connect Multiple DGX Sparks](./connect-multiple-sparks.md)
- [NCCL for Two Sparks](./nccl.md)
