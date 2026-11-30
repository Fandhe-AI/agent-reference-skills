# Kf apps and services

| Name | Description | Path |
|------|-------------|------|
| Deploying an app with kf push | Source upload, build and run lifecycles, `.kfignore`, push timeouts | [deploying-an-app.md](./deploying-an-app.md) |
| Kf app manifest | `manifest.yml` format, application / route / port fields, examples, health checks | [manifest.md](./manifest.md) |
| Kf app runtime | Runtime comparison, system environment variables, `VCAP_SERVICES` and `VCAP_APPLICATION` | [app-runtime.md](./app-runtime.md) |
| Routes and domains | `kf routes`, `create-route`, `map-route`, internal routing, routing CRDs | [routes-and-domains.md](./routes-and-domains.md) |
| Setting up a custom domain | `config-defaults`, Space domains, domain templates | [setting-up-a-custom-domain.md](./setting-up-a-custom-domain.md) |
| Autoscaling Kf apps | HPA-based CPU autoscaling commands and concepts | [autoscaling.md](./autoscaling.md) |
| User-provided services | `kf cups` / `kf uups` and `VCAP_SERVICES` | [user-provided-services.md](./user-provided-services.md) |
| Using managed services | `kf marketplace`, `create-service`, `bind-service` | [managed-services.md](./managed-services.md) |
| Kf Cloud Service Broker overview | Brokerpak, architecture, overriding defaults | [cloud-sb-overview.md](./cloud-sb-overview.md) |
| Deploying Kf Cloud Service Broker | Cloud SQL, service account, Workload Identity, install, clean up | [deploying-cloud-sb.md](./deploying-cloud-sb.md) |
| Running Tasks | `--task` apps, `kf run-task`, limits, retention, lifecycle | [run-task.md](./run-task.md) |
| Scheduling Tasks (Preview) | Jobs, `kf schedule-job`, cron schedules | [scheduling-tasks.md](./scheduling-tasks.md) |
| Kf logs | Application, access and audit log queries in Cloud Logging | [monitoring-logging.md](./monitoring-logging.md) |
| Blue-green deployment | Weighted `kf map-route` traffic shifting | [howto-blue-green.md](./howto-blue-green.md) |
| Compute isolation | Space, stack and Build node selectors | [compute-isolation.md](./compute-isolation.md) |
| Customizing Kf features | `kfsystem` patches for builds, CA certificates, CPU defaults | [customizing-features.md](./customizing-features.md) |
| Troubleshooting Kf | Install error and Kf object reconciliation / deletion problems | [troubleshooting.md](./troubleshooting.md) |
| Kubernetes service discovery with Kf | DNS-based service discovery, addressing, Eureka comparison | [service-discovery.md](./service-discovery.md) |
| Mounting NFS volumes (Preview) | NFS service instance, binding options, `volume_mounts` | [nfs-getting-started.md](./nfs-getting-started.md) |
