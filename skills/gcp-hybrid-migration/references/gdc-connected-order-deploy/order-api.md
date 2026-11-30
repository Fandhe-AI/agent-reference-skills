---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/order
---

# Order hardware with the GDC Hardware Management API

Preview: place a Distributed Cloud connected order programmatically with the GDC Hardware Management API (`gdchardwaremanagement`, `v1alpha`): an `Order` resource plus the `Site`, `Zone` and `Hardware` resources it references, using the Python client library. The Console flow, prerequisites and network information are on [order.md](./order.md).

## Signature / Usage

An order must include a point of contact for order management and delivery, the delivery site address, the hardware configuration and the network configuration. The `Order` resource name is `projects/PROJECT_ID/locations/REGION/orders/ORDER_ID`, where `ORDER_ID` is a unique ID; use lowercase letters, numbers and dashes, otherwise failed order creation calls can generate duplicate orders.

### Set up your environment

Set up a Python development environment, enable the GDC Hardware Management API on the target project (see [order.md](./order.md)), and install the client library:

```bash
python3 -m pip install google-cloud-gdchardwaremanagement
```

### Create the order

You need the **GDC Hardware Management Admin** (`roles/gdchardwaremanagement.admin`) role in the project. Create an `Order` resource:

```python
import datetime
from google.cloud import gdchardwaremanagement_v1alpha
from google.protobuf.timestamp_pb2 import Timestamp
from google.type import postal_address_pb2

client = gdchardwaremanagement_v1alpha.GDCHardwareManagementClient()

contact = gdchardwaremanagement_v1alpha.Contact(
    given_name="John",
    family_name="Customer",
    email="jcustomer@example.com",
    phone="+1 123 456 7890",
)

organization_contact = gdchardwaremanagement_v1alpha.OrganizationContact(
    address=postal_address_pb2.PostalAddress(
        organization="Example Organization",
        address_lines=["1800 Amphibious Blvd."],
        locality="Mountain View",
        administrative_area="CA",
        postal_code="94045",
        region_code="US",
    ),
    contacts=[contact],
)

order = gdchardwaremanagement_v1alpha.Order(
    organization_contact=organization_contact,
    customer_motivation="I like Google Distributed Cloud!",
    fulfillment_time=Timestamp(
        seconds=int(datetime.datetime(2024, 11, 22, 9, 0).timestamp()),
    ),
    region_code="US",
)

create_order_response = client.create_order(
    request=gdchardwaremanagement_v1alpha.CreateOrderRequest(
        parent="projects/myProject/locations/us-east1",
        order_id="myOrderID",
        order=order,
    ),
).result()
```

The order is now in `DRAFT` state; its resource name is in `create_order_response.name`.

### Create the site

```python
site = gdchardwaremanagement_v1alpha.Site(
    organization_contact=organization_contact,
    google_maps_pin_uri="https://maps.app.goo.gl/z7bE8z8fffg6Sri46",
)

create_site_response = client.create_site(
    request=gdchardwaremanagement_v1alpha.CreateSiteRequest(
        parent="projects/myProject/locations/us-east1",
        site_id="mySite",
        site=site,
    ),
).result()
```

### Create the zone

```python
zone = gdchardwaremanagement_v1alpha.Zone(
    contacts=[contact],
    network_config=gdchardwaremanagement_v1alpha.ZoneNetworkConfig(
        management_ipv4_subnet=gdchardwaremanagement_v1alpha.Subnet(
            address_range="192.0.2.0/24",
            default_gateway_ip_address="192.0.2.1",
        ),
        machine_mgmt_ipv4_range="192.0.2.8/29",
        kubernetes_ipv4_subnet=gdchardwaremanagement_v1alpha.Subnet(
            address_range="203.0.113.0/24",
            default_gateway_ip_address="203.0.113.1",
        ),
        kubernetes_node_ipv4_range="203.0.113.8/29",
        kubernetes_control_plane_ipv4_range="203.0.113.16/29",
    ),
)

create_zone_response = client.create_zone(
    request=gdchardwaremanagement_v1alpha.CreateZoneRequest(
        parent="projects/myProject/locations/us-east1",
        zone_id="myZone",
        zone=zone,
    ),
).result()
```

### Create the hardware

Specify a unique `hardware_id` for each machine in your deployment. The `Hardware` resource references the `Order`, `Site` and `Zone` resources.

```python
from google.type import date_pb2

hardware = gdchardwaremanagement_v1alpha.Hardware(
    order=create_order_response.name,
    site=create_site_response.name,
    zone=create_zone_response.name,
    config=gdchardwaremanagement_v1alpha.HardwareConfig(
        sku="projects/myProject/locations/us-east1/skus/gdce-server-l",
        power_supply=gdchardwaremanagement_v1alpha.types.PowerSupply.POWER_SUPPLY_AC,
    ),
    physical_info=gdchardwaremanagement_v1alpha.HardwarePhysicalInfo(
        power_receptacle=gdchardwaremanagement_v1alpha.types.HardwarePhysicalInfo.PowerReceptacleType.NEMA_5_15,
        network_uplink=gdchardwaremanagement_v1alpha.types.HardwarePhysicalInfo.NetworkUplinkType.RJ_45,
        voltage=gdchardwaremanagement_v1alpha.types.HardwarePhysicalInfo.Voltage.VOLTAGE_110,
        amperes=gdchardwaremanagement_v1alpha.types.HardwarePhysicalInfo.Amperes.AMPERES_15,
    ),
    installation_info=gdchardwaremanagement_v1alpha.HardwareInstallationInfo(
        rack_location="Floor 2, Room 201, Row 7, Rack 3",
        power_distance_meters=2,
        switch_distance_meters=2,
        rack_unit_dimensions=gdchardwaremanagement_v1alpha.Dimensions(
            width_inches=19,
            height_inches=1.75,
            depth_inches=30,
        ),
        rack_space=gdchardwaremanagement_v1alpha.RackSpace(
            start_rack_unit=12,
            end_rack_unit=12,
        ),
        rack_type=gdchardwaremanagement_v1alpha.types.HardwareInstallationInfo.RackType.FOUR_POST,
    ),
    requested_installation_date=date_pb2.Date(year=2024, month=11, day=22),
)

create_hardware_response = client.create_hardware(
    request=gdchardwaremanagement_v1alpha.CreateHardwareRequest(
        parent="projects/myProject/locations/us-east1",
        hardware_id="machineHardwareID",
        hardware=hardware,
    ),
).result()
```

### Submit the order

```python
submit_order_response = client.submit_order(
    request=gdchardwaremanagement_v1alpha.SubmitOrderRequest(
        name=create_order_response.name,
        type_=gdchardwaremanagement_v1alpha.types.SubmitOrderRequest.Type.INFO_COMPLETE,
    ),
).result()
```

## Options / Props

### Resources

| Resource | Purpose |
|---|---|
| `Order` | Requests the creation of one or more zones. Standard CRUD operations. Name is a path with the project ID and region |
| `Site` | Physical location of the hardware, with the contact who coordinates access for delivery and maintenance (may differ from the order contact) |
| `Hardware` | Instantiates a connected SKU and represents a server or rack; references the `Order`, `Site` and `Zone`. List SKUs with the `ListSkus` API call |
| `Zone` | Network configuration of the machines and associated clusters; covers one or more racks or all server machines at your location |
| `Comment` | Comments from involved parties, nested under the `Order`; readable and writable in the API and the Google Cloud console |

### Order lifecycle operations

| Operation | Behavior |
|---|---|
| Create and submit | Create and submit at once, or build gradually in `DRAFT` state. Once the status changes from `DRAFT` to `SUBMITTED` or `INFO_COMPLETE`, most field values become read-only |
| Check status | Submitted with type `INFO_COMPLETE` and a signed contract: `ACCEPTED`, `BUILDING`, `SHIPPING`, `INSTALLING`, `COMPLETED`. `Zone` and `Hardware` states update in lockstep |
| Resolve issues | The order enters `ADDITIONAL_INFO_NEEDED` if Google needs information or you have not signed a contract; resolve through comments |
| Delete an unsubmitted order | `DELETE` call |
| Modify a submitted order | `PATCH` on order, site and zone; editable fields below |
| Cancel a submitted order | Add a comment requesting the cancellation |

### Fields editable after submission

| Resource | Editable fields |
|---|---|
| All resources | `display_name`, `labels` |
| Order | `organization_contact` |
| Site | `access_times`, most fields of `organization_contact` but not the site address |
| Hardware | `requested_installation_date`, if at least one holds: the new date is more than 45 days from now; or the new date is later than the current one and `estimated_installation_date` is empty; or the new date is later than the current one and `estimated_installation_date` is at least 7 days from now |

### Errors

| Error | Check |
|---|---|
| `400 FAILED_PRECONDITION` | The request is valid for the operation, for example an `Order` with missing fields or deleting a `Hardware` associated with a submitted `Order` |
| `400 INVALID_ARGUMENT` | Field names, value types, missing values, or an invalid `updateMask` in a `PATCH` |
| `401 UNAUTHENTICATED` | Authentication configuration (Application Default Credentials) |
| `403 PERMISSION_DENIED` | Service account privileges and credentials not expired |
| `404 NOT_FOUND` | Resource names and paths in the request URL |

## Notes

- Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support." The API version in the examples is `v1alpha`.
- Submit type `INFO_COMPLETE` means you provided all required information in the `Zone` and `Hardware` resources; if values are missing the submission fails with an error message. Submit with `INFO_PENDING` to start a conversation with Google without fully populating the order (skips these validations).
- Testing: to submit a test order, contact Google to get access to a sandbox environment. After access is granted, use a test SKU identifiable by the `fake-` prefix. Test orders progress through the stages but do not trigger monetary charges or a hardware shipment. Real orders trigger hardware shipment and billing; try the flow with a test order in a disposable project first.
- The examples hardcode `myProject`, `us-east1`, sample contact data and installation dates from 2024; replace them with your own values.
- Source inconsistency: the source recommends "a unique order ID value consisting of lowercase letters, numbers, and dashes", but its `CreateOrderRequest` example uses `order_id="myOrderID",` (upper-case letters). Kept as the source writes it; use a lower-case ID.
- Recommended: one Google Cloud project per administrative domain with no cross-project dependencies; map each zone to the region hosting its dependencies or to its nearest supported region (region list on [order.md](./order.md)).
- The source gives the `Order` name format in a block whose text contains stray backticks; the resource name is written here as inline code without them.
- Zone networks, subnetworks and clusters are covered by `gcp-networking`. The machine-generated IAM pages for `gdchardwaremanagement` are in `gcp-hybrid-migration`; REST reference: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/reference/hardware/rest
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/order (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [order.md](./order.md)
- [requirements.md](./requirements.md)
- [machines.md](./machines.md)
