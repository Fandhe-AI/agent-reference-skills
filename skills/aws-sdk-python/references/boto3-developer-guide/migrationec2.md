---
source: https://docs.aws.amazon.com/boto3/latest/guide/migrationec2.html
---

# Amazon EC2

## Signature / Usage

Boto 2.x contains a number of customizations to make working with Amazon EC2 instances, storage and networks easy. Boto3 exposes these same objects through its resources interface in a unified and consistent way.

### Creating the connection
Boto3 has both low-level clients and higher-level resources. For Amazon EC2, the higher-level resources are the most similar to Boto 2.x's ``ec2`` and ``vpc`` modules:

```
# Boto 2.x
import boto
ec2_connection = boto.connect_ec2()
vpc_connection = boto.connect_vpc()

# Boto3
import boto3
ec2 = boto3.resource('ec2')
```

### Launching new instances
Launching new instances requires an image ID and the number of instances to launch. It can also take several optional parameters, such as the instance type and security group:

```
# Boto 2.x
ec2_connection.run_instances('<ami-image-id>')

# Boto3
ec2.create_instances(ImageId='<ami-image-id>', MinCount=1, MaxCount=5)
```

### Stopping and terminating instances
Stopping and terminating multiple instances given a list of instance IDs uses Boto3 collection filtering:

```
ids = ['instance-id-1', 'instance-id-2', ...]

# Boto 2.x
ec2_connection.stop_instances(instance_ids=ids)
ec2_connection.terminate_instances(instance_ids=ids)

# Boto3
ec2.instances.filter(InstanceIds=ids).stop()
ec2.instances.filter(InstanceIds=ids).terminate()
```

### Checking what instances are running
Boto3 collections come in handy when listing all your running instances as well. Every collection exposes a ``filter`` method that allows you to pass additional parameters to the underlying service API operation. The EC2 instances collection takes a parameter called ``Filters`` which is a list of names and values, for example:

Adapted (not in the official docs): the Boto 2 loop prints `instance.id` (Boto 2 `boto.ec2.instance.Instance` has `id`, not `instance_id`).

```
# Boto 2.x
reservations = ec2_connection.get_all_reservations(
    filters={'instance-state-name': 'running'})
for reservation in reservations:
    for instance in reservation.instances:
        print(instance.id, instance.instance_type)

# Boto3
# Use the filter() method of the instances collection to retrieve
# all running EC2 instances.
instances = ec2.instances.filter(
    Filters=[{'Name': 'instance-state-name', 'Values': ['running']}])
for instance in instances:
    print(instance.id, instance.instance_type)
```

### Checking health status of instances
It is possible to get scheduled maintenance information for your running instances. At the time of this writing Boto3 does not have a status resource, so you must drop down to the low-level client via ``ec2.meta.client``:

```
# Boto 2.x
for status in ec2_connection.get_all_instance_statuses():
    print(status)

# Boto3
for status in ec2.meta.client.describe_instance_status()['InstanceStatuses']:
    print(status)
```

### Working with EBS snapshots
Snapshots provide a way to create a copy of an EBS volume, as well as make new volumes from the snapshot which can be attached to an instance:

Adapted (not in the official docs): the Boto 2 `snapshot.create_volume` gets the Availability Zone `'us-west-2a'` (its `zone` parameter is an Availability Zone, not a Region), and both versions wait for the snapshot to complete and the volume to become available before the next step.

```
# Boto 2.x
import time
snapshot = ec2_connection.create_snapshot('volume-id', 'Description')
while snapshot.status != 'completed':
    time.sleep(15)
    snapshot.update()
volume = snapshot.create_volume('us-west-2a')
while volume.update() != 'available':
    time.sleep(5)
ec2_connection.attach_volume(volume.id, 'instance-id', '/dev/sdy')
ec2_connection.delete_snapshot(snapshot.id)

# Boto3
snapshot = ec2.create_snapshot(VolumeId='volume-id', Description='description')
snapshot.wait_until_completed()
volume = ec2.create_volume(SnapshotId=snapshot.id, AvailabilityZone='us-west-2a')
ec2.meta.client.get_waiter('volume_available').wait(VolumeIds=[volume.id])
ec2.Instance('instance-id').attach_volume(VolumeId=volume.id, Device='/dev/sdy')
snapshot.delete()
```

### Creating a VPC, subnet, and gateway
Creating VPC resources in Boto3 is very similar to Boto 2.x:

```
# Boto 2.x
vpc = vpc_connection.create_vpc('10.0.0.0/24')
subnet = vpc_connection.create_subnet(vpc.id, '10.0.0.0/25')
gateway = vpc_connection.create_internet_gateway()

# Boto3
vpc = ec2.create_vpc(CidrBlock='10.0.0.0/24')
subnet = vpc.create_subnet(CidrBlock='10.0.0.0/25')
gateway = ec2.create_internet_gateway()
```

### Attaching and detaching an elastic IP and gateway
Elastic IPs and gateways provide a way for instances inside of a VPC to communicate with the outside world:

Adapted (not in the official docs): `Address()` is given `connection=ec2_connection`.

```
# Boto 2.x
ec2_connection.attach_internet_gateway(gateway.id, vpc.id)
ec2_connection.detach_internet_gateway(gateway.id, vpc.id)

from boto.ec2.address import Address
address = Address(connection=ec2_connection)
address.allocation_id = 'eipalloc-35cf685d'
address.associate('i-71b2f60b')
address.disassociate()

# Boto3
gateway.attach_to_vpc(VpcId=vpc.id)
gateway.detach_from_vpc(VpcId=vpc.id)

address = ec2.VpcAddress('eipalloc-35cf685d')
address.associate(InstanceId='i-71b2f60b')
address.association.delete()
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/migrationec2.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/migrationec2.rst, tag 1.44.15; retrieved 2026-12-02)
- `delete_snapshot`, `snapshot.delete()` and `association.delete()` in the examples delete EC2 resources; run them only against resources you intend to remove.
- Adapted from the official docs: the EBS snapshot example waits before each dependent call, because `create_snapshot` and `create_volume` return while the snapshot is `pending` and the volume is `creating`. Boto3 uses the `Snapshot.wait_until_completed()` resource waiter (boto3 1.44.15 `boto3/data/ec2/2016-11-15/resources-1.json`, waiter `SnapshotCompleted`) and the `volume_available` client waiter (botocore `waiters-2.json`, `VolumeAvailable`); Boto 2 polls `Snapshot.update()` / `Volume.update()` and their `status` (boto 2.49.0 `boto/ec2/snapshot.py`, `boto/ec2/volume.py`).
- Adapted from the official docs: the Boto 2 `Address()` is created with `Address(connection=ec2_connection)` so that `associate()` and `disassociate()` have a connection (the official sample calls `Address()` without one).
- Adapted from the official docs: the Boto3 `VpcAddress.associate` call passes `InstanceId=` as a keyword argument (the official sample passes it positionally).
- Corrected from the official docs: the Boto 2 running-instances loop prints `instance.id`; the official sample uses `instance.instance_id`, which `boto.ec2.instance.Instance` does not define (boto 2.49.0 `boto/ec2/instance.py` sets `self.id` from `instanceId`: https://github.com/boto/boto/blob/2.49.0/boto/ec2/instance.py).
- Corrected from the official docs: the Boto 2 `snapshot.create_volume` call passes the Availability Zone `'us-west-2a'`; the official sample passes the Region `'us-west-2'`, but the parameter is `zone` ("The availability zone in which the Volume will be created", boto 2.49.0 `boto/ec2/snapshot.py`: https://github.com/boto/boto/blob/2.49.0/boto/ec2/snapshot.py). Use an Availability Zone of the connection's Region, the same one as the instance the volume is attached to.

## Related

- [boto3-developer-guide](./README.md)
- [migration](./migration.md)
