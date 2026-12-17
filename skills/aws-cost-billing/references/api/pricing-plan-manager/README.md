# PricingPlanManager API (pricing-plan-manager)

| Name | Description | Path |
|---|---|---|
| `ApprovePaidSubscription` | Approves a subscription that is in `PENDING_APPROVAL` status, activating it and starting billing. | [operations-1.md](operations-1.md#approvepaidsubscription) |
| `AssociateResourcesToSubscription` | Adds one or more resources to an existing subscription. | [operations-1.md](operations-1.md#associateresourcestosubscription) |
| `CancelSubscription` | Cancels a flat-rate pricing subscription. | [operations-1.md](operations-1.md#cancelsubscription) |
| `CancelSubscriptionChange` | Cancels a pending scheduled change on a subscription, such as a pending downgrade or cancellation. | [operations-1.md](operations-1.md#cancelsubscriptionchange) |
| `CreateSubscription` | Creates a flat-rate pricing subscription for the specified resources. | [operations-1.md](operations-1.md#createsubscription) |
| `DisassociateResourcesFromSubscription` | Removes one or more resources from an existing subscription. | [operations-1.md](operations-1.md#disassociateresourcesfromsubscription) |
| `GetSubscription` | Returns the details of a flat-rate pricing subscription, including its current status, associated resources, and any ... | [operations-1.md](operations-1.md#getsubscription) |
| `ListSubscriptions` | Returns a summary of all flat-rate pricing subscriptions in the calling account. | [operations-1.md](operations-1.md#listsubscriptions) |
| `UpdateSubscription` | Changes the plan tier of an existing subscription. | [operations-1.md](operations-1.md#updatesubscription) |
| Data types | Structures, unions, enums and errors referenced by the operations of `pricing-plan-manager`. | [shapes-1.md](shapes-1.md) |
