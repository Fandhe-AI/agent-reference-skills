---
source: https://docs.grok.com/build/agents-window/cloud-agent/setup
---

# Running Docker, Tailscale, and Cloudflare Tunnel in Cloud Agents

Recipes for Docker workflows and private-network access inside Cloud Agent VMs.

## Signature / Usage

Tailscale does not work in its default networking mode in Cloud agent VMs. Use userspace networking mode. Start `tailscaled` with:

```bash
tailscaled --tun=userspace-networking \
  --outbound-http-proxy-listen=localhost:1054 \
  --socks5-server=localhost:1055
```

Then export these proxy variables in the shell where you want traffic to flow through Tailscale:

```bash
export ALL_PROXY=socks5h://localhost:1055/
export HTTP_PROXY=http://localhost:1054/
export HTTPS_PROXY=http://localhost:1054/
```

After that, run your usual `tailscale up ...` flow.

Recommended Dockerfile for complex Docker setups:

Adapted (not in the official docs): the user check uses `>/dev/null 2>&1` instead of `&>/dev/null`, because `RUN` runs under `/bin/sh`, where `&>` is not a redirection.

```text
########################################################
# DOCKER INSTALLATION
########################################################

# Install Docker
RUN install -m 0755 -d /etc/apt/keyrings && \
    curl --retry 3 --retry-delay 5 -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /etc/apt/keyrings/docker.gpg && \
    chmod a+r /etc/apt/keyrings/docker.gpg && \
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
    $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null && \
    apt-get update && \
    apt-get install -y \
    docker-ce=5:28.5.2-1~ubuntu.24.04~noble \
    docker-ce-cli=5:28.5.2-1~ubuntu.24.04~noble \
    containerd.io \
    docker-buildx-plugin \
    docker-compose-plugin \
    && rm -rf /var/lib/apt/lists/*

RUN apt-get update && apt-get install -y fuse-overlayfs && rm -rf /var/lib/apt/lists/*
RUN mkdir -p /etc/docker && \
    printf '%s\n' '{' \
    '  "storage-driver": "fuse-overlayfs"' \
    '}' > /etc/docker/daemon.json
RUN apt-get update && apt-get install -y iptables && rm -rf /var/lib/apt/lists/*
RUN update-alternatives --set iptables /usr/sbin/iptables-legacy && \
    update-alternatives --set ip6tables /usr/sbin/ip6tables-legacy

########################################################
# CONFIG UBUNTU USER
########################################################

# ensure no password authentication
RUN echo 'PasswordAuthentication no\nChallengeResponseAuthentication no\nUsePAM no' > /etc/ssh/sshd_config.d/disable_password_auth.conf

# Create non-root user (only if it doesn't exist)
RUN id -u ubuntu >/dev/null 2>&1 || useradd -m -s /bin/bash ubuntu
# Create docker group if it doesn't exist and add ubuntu user to it
RUN groupadd -f docker && usermod -aG docker ubuntu
RUN usermod -aG sudo ubuntu
# Configure passwordless sudo for ubuntu user
RUN echo "ubuntu ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/ubuntu
# Set a password for ubuntu user
RUN echo "ubuntu:ubuntu" | chpasswd
```

## Notes

- Adapted from the official docs: the source Dockerfile runs `RUN id -u ubuntu &>/dev/null || useradd -m -s /bin/bash ubuntu`; `RUN` uses `/bin/sh -c` on Linux, where `&>` is not a redirection (`id` runs in the background and `useradd` is skipped), so the example uses the POSIX form `>/dev/null 2>&1`.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/setup (retrieved 2026-12-24)
- The Dockerfile above is from the official page, except for the POSIX redirection in the user check (see the Adapted line). It grants passwordless sudo and sets a known password (`ubuntu:ubuntu`) for the `ubuntu` user, intended for the isolated Cloud Agent VM; do not reuse it on shared or internet-facing hosts.

### Running Docker

Cloud agents support Docker workflows, which suit full-stack repos that run many services. For simple setups, installing Docker is often enough; commands like `docker run hello-world` usually work once Docker is installed and the daemon is running. Docker has edge cases because it runs inside another container layer. More complex setups should use `fuse-overlayfs`, `iptables-legacy`, and make sure your cloud agent user can run Docker (the Dockerfile above). Start the Docker daemon in the environment's `start` script so it is up each time an agent starts.

Adapted (not in the official docs): the source's example start command runs the Docker service through `sudo`; that command is omitted here.

### Running Tailscale

Install the Tailscale or `cloudflared` client in the environment's install script or Dockerfile and start it in the `start` script so it runs each time an agent starts (see [vpn.md](./vpn.md)).

This lets the agent reach private services and data stores through your tailnet without exposing those services to the public internet. Some customers have used `tailscale-orb` (https://circleci.com/developer/orbs/orb/orbiously/tailscale#commands-connect) successfully because its Docker mode follows this pattern. Userspace networking does not let the VM appear as a tailnet exit node.

### Running Cloudflare Tunnel

Cloudflare Tunnel works in Cloud Agent VMs because `cloudflared` runs in userspace. Use this pattern when a Cloud Agent needs to reach a private HTTP service in a VPC or intranet:

- Install `cloudflared` in your environment Dockerfile or install script.
- Run a `cloudflared` connector inside your private network.
- Route an authenticated hostname, such as `vpc.example.com`, through the tunnel to the private origin.
- Add that hostname to the Cloud Agent network allowlist if your environment uses restricted egress.
- Store the Cloudflare Access service token values as Grok Build secrets, for example `CF_ACCESS_CLIENT_ID` and `CF_ACCESS_CLIENT_SECRET`.

The Cloud Agent can then call the private service over normal HTTPS with the `CF-Access-Client-Id` and `CF-Access-Client-Secret` headers. The connector makes the outbound connection to Cloudflare; it does not need inbound ports open. For private TCP services, such as databases, configure a Cloudflare TCP Access app and run `cloudflared access tcp` in your startup command, then point your app or test command at the local listener. Keep tunnel tokens and Access service token secrets in Grok Build secrets, not in your repository; rotate them after testing if created for a proof of concept.

## Related

- [setup.md](./setup.md)
- [security-network.md](./security-network.md)
- [private-connectivity.md](./private-connectivity.md)
- [vpn.md](./vpn.md)
