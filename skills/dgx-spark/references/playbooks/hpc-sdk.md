# DGX Spark HPC Devkit (NVIDIA HPC SDK and MPI)

Set up four DGX Sparks in a switchless QSFP ring with the `spark-hpc` tool (network, shared folder, NVIDIA HPC SDK, HPC-X MPI), then run `mpirun -np 4` across all four GPUs, with LAMMPS as an optional example.

## Signature / Usage

Download and verify the toolkit on node1.

Adapted (not in the official docs): both URLs are pinned to commit c2de3ce instead of the mutable `main` branch.

```bash
(
  set -e
  cd "$HOME"
  test ! -e spark-hpc || { echo "$HOME/spark-hpc already exists; preserve it before continuing."; exit 1; }
  curl -fL --retry 3 "https://raw.githubusercontent.com/NVIDIA/dgx-spark-playbooks/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/playbook-hpc-sdk/assets/spark-hpc.tar.gz" -o spark-hpc.tar.gz
  curl -fL --retry 3 "https://raw.githubusercontent.com/NVIDIA/dgx-spark-playbooks/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/playbook-hpc-sdk/assets/spark-hpc.tar.gz.sha256" -o spark-hpc.tar.gz.sha256
  sha256sum -c spark-hpc.tar.gz.sha256
  tar -xzf spark-hpc.tar.gz
)
```

Adapted (not in the official docs): an inspect step was added before running the toolkit, because it changes system settings with `sudo` on all four Sparks.

```bash
less ~/spark-hpc/README.md
less ~/spark-hpc/spark-hpc
```

Put the four management IP addresses, node1 first, in the `mgmt =` line of `cluster.conf`:

```bash
cd ~/spark-hpc
cp cluster.conf.example cluster.conf
nano cluster.conf
```

Copy node1's SSH public key to all four Sparks, verifying each host-key fingerprint:

```bash
[ -f ~/.ssh/id_ed25519 ] || ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519
for h in $(sed -n 's/^mgmt *= *//p' cluster.conf | tr ',' ' '); do
  ssh-copy-id -i ~/.ssh/id_ed25519.pub "$h"
done
```

Verify all four connections; every address must print its hostname without asking for a password:

```bash
for h in $(sed -n 's/^mgmt *= *//p' cluster.conf | tr ',' ' '); do
  printf '\nChecking %s\n' "$h"
  ssh -o BatchMode=yes -o ConnectTimeout=10 -i ~/.ssh/id_ed25519 "$h" hostname
done
```

Check, set up (inside `tmux`), and validate. Fix every `FAIL` line from `check` before running `setup`:

```bash
./spark-hpc check
```

```bash
tmux new -s setup
./spark-hpc setup
```

```bash
./spark-hpc validate
```

Run a program from a new terminal on node1:

```bash
cd /srv/hpc-shared/examples
mpirun -np 4 ./mpi_hello
mpirun -np 4 ./heat2d
```

Optional LAMMPS build and run:

```bash
LAMMPS_TAG=stable_30Sep2026_update1 KOKKOS_PREC=mixed ~/spark-hpc/apps/lammps/build.sh
```

```bash
~/spark-hpc/apps/lammps/run.sh lj 1 1000
~/spark-hpc/apps/lammps/run.sh lj 4 1000
```

After restarting all four Sparks (node1 last), verify on node1:

```bash
cd ~/spark-hpc
./spark-hpc network verify
./spark-hpc storage verify
./spark-hpc limits verify
./spark-hpc validate
```

Undo the setup (Warning: removes settings from all four Sparks; restart them only after cleanup succeeds):

```bash
cd ~/spark-hpc
./spark-hpc rollback
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `spark-hpc check` | command | reachability, software match, and QSFP cabling; fix any `FAIL` line first |
| `spark-hpc setup` | command | network, limits, SSH, shared folder, HPC SDK, environment, validation; asks before each part |
| `spark-hpc status` | command | which parts are done and the next command |
| `spark-hpc validate` | command | reruns the tests; reports are saved in `/srv/hpc-shared/ring/reports/` |
| `spark-hpc rollback` | command | undoes setup changes |
| HPC SDK / CUDA / HPC-X | versions | 26.9 / 13.3 / 2.50; change them together in `cluster.conf` |

## Notes

- Requires four DGX Sparks with 128 GB unified memory each (DGX OS 7), four QSFP cables in a direct ring (no switch), a shared management network, the same user account (same UID and GID) with `sudo` on all four, internet access, and at least 70 GB free on node1. The SDK download is about 6.9 GB
- Follow the cabling section of Connect Multiple DGX Sparks for physical cabling only; this tool configures the network
- Neighbors communicate at 200 Gb/s with RDMA; the diagonal pairs (node1 and node3, node2 and node4) go through a neighbor over TCP and are slower
- Setup changes ring networking, firewall forwarding, user limits (removes the stack size limit for every user), NFS, MPI settings, and shell startup files; node1 exports `/srv/hpc-shared`. Management-port settings are unchanged
- Rollback keeps the installed SDK, the files in `/srv/hpc-shared`, and the SSH keys. It restores files that existed before setup from `/var/backups/spark-hpc/originals`; with no ownership record, cleanup stops instead of deleting
- The checksum is downloaded from the same location as the toolkit, so it detects only a corrupted download; the pinned commit is what keeps the content fixed
- Adapted from the official docs: the toolkit and checksum URLs were pinned to commit c2de3ce instead of `main`, and `less` inspect steps were added between extracting the toolkit and running it.
- Duration: 60 minutes; Risk: Medium. Last updated 11/23/2026
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-hpc-sdk/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Connect Multiple DGX Sparks for Distributed Workloads](./connect-multiple-sparks.md)
- [NCCL for Two Sparks](./nccl.md)
