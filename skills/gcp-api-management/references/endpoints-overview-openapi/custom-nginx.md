---
source: https://docs.cloud.google.com/endpoints/docs/openapi/custom-nginx
---

# Using a custom nginx.conf with ESP on GKE

How to run ESP on Google Kubernetes Engine with a custom `nginx.conf`, by extending the sample nginx.conf, storing it in a Kubernetes ConfigMap and starting the service with the `-n` flag.

## Signature / Usage

### nginx.conf snippet required by Cloud Endpoints

```text
http {
  include /etc/nginx/mime.types;
  server_tokens off;
  client_max_body_size 32m;

  upstream app_server {
    server localhost:8081;
    keepalive 128;
  }

  endpoints {
    metadata_server;
  }

  server {
    # Running port
    listen 8080;

    # Running ssl port
    listen 443 ssl;
    ssl_certificate /etc/nginx/ssl/nginx.crt;
    ssl_certificate_key /etc/nginx/ssl/nginx.key;

    # Logging to stdout enables better integration with Docker and GKE/Kubernetes.
    access_log /dev/stdout;

    location / {
      # Begin Endpoints v2 Support
      endpoints {
        on;
        # After ESP 1.7.0, "server_config" field is required.
        # It has to be /etc/nginx/server_config.pb.txt exactly.
        # If not present, some new features will not work.
        server_config /etc/nginx/server_config.pb.txt;

        # After ESP 1.7.0, "api" field is not required.
        # If added, it has to be /etc/nginx/endpoints/service.json exactly.
        # api /etc/nginx/endpoints/service.json;

        # Uncomment the line below if you are not using Google Container Engine.
        # The path should be set to the "-k" path specified in the ESP container's
        # args section in the Kubernetes yaml config.
        # google_authentication_secret /etc/nginx/creds/service-account-creds.json;
      }
      # End Endpoints v2 Support

      proxy_pass http://app_server;
      proxy_redirect off;
      proxy_set_header Host $host;
      proxy_set_header X-Real-IP $remote_addr;
      proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
      proxy_set_header X-Forwarded-Host $server_name;
      proxy_set_header X-Google-Real-IP $remote_addr;

      # 86400 seconds (24 hours) is the maximum a server is allowed.
      proxy_send_timeout 86400s;
      proxy_read_timeout 86400s;
    }

    include /var/lib/nginx/extra/*.conf;
  }

  server {
    # expose /nginx_status but on a different port to avoid
    # external visibility / conflicts with the app.
    listen 8090;
    location /nginx_status {
      stub_status on;
      access_log off;
    }
    location / {
      root /dev/null;
    }
  }
}
```

### Create the ConfigMap

```bash
kubectl create configmap nginx-config --from-file=nginx.conf
```

### Kubernetes configuration

In a file such as `esp_echo_custom_config_gke.yaml`, replace `SERVICE_NAME` with the name of your Endpoints service:

```yaml
template:
  metadata:
    labels:
      app: esp-echo
  spec:
    volumes:
    - name: nginx-config
      configMap:
        name: nginx-config
    - name: nginx-ssl
      secret:
        secretName: nginx-ssl
    containers:
    - name: esp
      image: gcr.io/endpoints-release/endpoints-runtime:1
      args: [
        "-n", "/etc/nginx/custom/nginx.conf",
        "-s", "SERVICE_NAME",
        "--rollout_strategy", "managed",
      ]
      ports:
        - containerPort: 8080
        - containerPort: 443
      volumeMounts:
      - mountPath: /etc/nginx/ssl
        name: nginx-ssl
        readOnly: true
      - mountPath: /etc/nginx/custom
        name: nginx-config
        readOnly: true
    - name: echo
      image: gcr.io/endpoints-release/echo:latest
      ports:
        - containerPort: 8081
```

The block above is only the Pod `template` part of the Deployment; `kubectl create -f` needs the complete file, so start from the sample `k8s/esp_echo_custom_config_gke.yaml` in `GoogleCloudPlatform/endpoints-samples` and change it as shown. The ESP container also mounts the `nginx-ssl` Secret (holding `nginx.crt` and `nginx.key` for the `443` listener), which must exist in the same namespace before you start the service; the source does not show how to create it.

Start the service:

```bash
kubectl create -f esp_echo_custom_config_gke.yaml
```

## Notes

- Warning (source): using the `-n` flag is not recommended as it may break many features. Normally ESP uses the nginx config generated from its start up flags; if a custom nginx config is provided with `-n`, the generated config is not used and ESP will not function properly.
- Preferred method (source): deploy an ESP container with the proper start up flags, copy the generated nginx config from `/etc/nginx/endpoints/nginx.conf`, and apply your changes to the copy. Repeat these steps whenever a new ESP version is used or any start up flags change.
- The `nginx-ssl` secret holds `nginx.crt` and `nginx.key` for the `443` listener; the source does not say how to create it, so protect the key as a Kubernetes secret.
- The nginx snippet is the source's indented block shown in a `text` fence; trailing whitespace on two lines was removed. The source starts from the sample at `GoogleCloudPlatform/endpoints-samples` (`k8s/nginx.conf`, `k8s/esp_echo_custom_config_gke.yaml`).
- The service name comes from `gcloud endpoints services list` (see the service name page of this category). Distance line: GKE itself is in `gcp-gke`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/custom-nginx (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- GKE access: `kubectl` authenticates to GKE through `gke-gcloud-auth-plugin`, which the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says `kubectl` and other clients require (mandatory for Kubernetes 1.26 and later clients). Before the `kubectl` commands, check and install the plugin and fetch the cluster credentials with `gcloud container clusters get-credentials`, as shown in `endpoints-openapi-espv2-deploy/get-started-kubernetes-engine-espv2.md`.

## Related

- [get-service-name-config-id.md](./get-service-name-config-id.md)
- [architecture-overview.md](./architecture-overview.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
