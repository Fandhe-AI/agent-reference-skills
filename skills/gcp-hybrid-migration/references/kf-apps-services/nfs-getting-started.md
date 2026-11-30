---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/nfs-getting-started
---

# Mounting NFS volumes with Kf (Kf 2.11, Preview)

Kf supports mounting NFS volumes through `kf marketplace`. This is a Preview feature subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms: "Pre-GA products and features are available "as is" and might have limited support." Prerequisite: [Complete NFS platform setup](https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/nfs-platform-setup) (Kf 2.11 documentation).

## Signature / Usage

### Create an NFS service instance

The built-in NFS service appears in `kf marketplace` if NFS is enabled on the platform.

```text
Broker           Name  Namespace  Description
nfsvolumebroker  nfs              mount nfs shares
```

To mount an existing NFS share:

```bash
kf create-service nfs existing SERVICE-INSTANCE-NAME -c '{"share":"SERVER/SHARE", "capacity":"CAPACITY"}'
```

Confirm the service in the list:

```text
$ kf services
...
Listing services in Space: demo-space
Name                Type      ClassName         PlanName  Age    Ready  Reason
filestore-nfs       volume    nfs               existing  6s     True   <nil>
...
```

### Bind the instance to an App

Adapted (not in the official docs): `SERVICE-NAME` is changed to `SERVICE-INSTANCE-NAME`, the instance name used in the create step.

```bash
kf bind-service YOUR-APP-NAME SERVICE-INSTANCE-NAME -c '{"uid":"2000","gid":"2000","mount":"MOUNT-PATH","readonly":true}'
```

```text
$ kf bindings
...
Listing bindings in Space: demo-space
Name                                     App           Service             Age  Ready
binding-spring-music-filestore-nfs       spring-music  filestore-nfs       71s  True
...
```

### Access the volume from your App

View the environment variables of the App (the file path is in the service binding details):

```bash
kf vcap-services YOUR-APP-NAME
```

Example output of `kf vcap-services`:

```text
kf vcap-services *YOUR-APP-NAME*
{
  "nfs": [
    {
      "instance_name": "nfs-instance",
      "name": "nfs-instance",
      "label": "nfs",
      "tags": [],
      "plan": "existing",
      "credentials": {
        "capacity": "1Gi",
        "gid": 2000,
        "mount": "/test/mount",
        "share": "10.91.208.210/test",
        "uid": 2000
      },
      "volume_mounts": [
        {
          "container_dir": "/test/mount",
          "device_type": "shared",
          "mode": "rw"
        }
      ]
    }
  ]
}
```

## Options / Props

### `kf create-service` placeholders

| Placeholder | Description |
|---|---|
| `SERVICE-INSTANCE-NAME` | The name you want for this NFS volume service instance. |
| `SERVER/SHARE` | The NFS address of your server and share. |
| `CAPACITY` | Capacity in the Kubernetes quantity format. |

### `kf bind-service` configuration (`-c`)

| Key | Description |
|---|---|
| `uid`, `gid` | Directory permissions of the mounting share. For buildpack Apps the value is always 2000; otherwise use the `uid` and `gid` of the running App process. |
| `mount` | The path the volume should be mounted to within your App. |
| `readonly` | Optional. `true` creates a read-only mount; by default Volume Services mounts a read-write file system. |

### `volume_mounts` properties

| Property | Description |
|---|---|
| `container_dir` | String containing the path to the mounted volume that you bound to your App. |
| `device_type` | The NFS volume release. Currently only supports shared devices; a shared device is a distributed file system that can mount on all App instances simultaneously. |
| `mode` | `ro` (read-only) or `rw` (read and write). |

## Notes

- Your App automatically restarts when the NFS binding changes.
- The bind example in the source mounts read-only (`"readonly":true`); omitting it gives a read-write mount.
- The `kf vcap-services` example output block is kept as written in the source, including the asterisks around `YOUR-APP-NAME` in the command line.
- Adapted from the official docs: the source binds `SERVICE-NAME` after creating the instance as `SERVICE-INSTANCE-NAME`; the example uses `SERVICE-INSTANCE-NAME` in both steps.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/nfs-getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [managed-services.md](./managed-services.md)
- [app-runtime.md](./app-runtime.md)
