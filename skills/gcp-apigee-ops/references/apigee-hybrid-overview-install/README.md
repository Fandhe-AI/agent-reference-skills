# apigee-hybrid-overview-install

| Name | Description | Path |
| --- | --- | --- |
| what-is-hybrid | Apigee hybrid v1.17 architecture (management plane, runtime plane, Synchronizer, MART, Cassandra) and the three-part installation | [what-is-hybrid.md](./what-is-hybrid.md) |
| supported-platforms | Platform, Kubernetes, Helm, cert-manager compatibility matrix for hybrid 1.14 to 1.17, supported versions and EOL dates | [supported-platforms.md](./supported-platforms.md) |
| prerequisites | Billing, project, NTP, software, hardware prerequisites and before-you-begin notes for the hybrid v1.17 installation | [prerequisites.md](./prerequisites.md) |
| install-create-cluster | Create the hybrid cluster and the apigee-data / apigee-runtime node pools on GKE, GDC, AKS, EKS, OpenShift | [install-create-cluster.md](./install-create-cluster.md) |
| install-create-namespace | Create the apigee Kubernetes namespace | [install-create-namespace.md](./install-create-namespace.md) |
| install-service-accounts | Create hybrid service accounts and roles with create-service-account | [install-service-accounts.md](./install-service-accounts.md) |
| install-enable-control-plane-access | Grant Synchronizer and analytics publisher access with updateControlPlaneAccess | [install-enable-control-plane-access.md](./install-enable-control-plane-access.md) |
| install-cert-manager | Install cert-manager v1.19.2 for hybrid v1.17 | [install-cert-manager.md](./install-cert-manager.md) |
| install-crds | Install the Apigee CRDs with kubectl apply -k | [install-crds.md](./install-crds.md) |
