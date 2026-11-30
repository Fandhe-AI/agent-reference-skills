---
source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp
---

# PCI DSS compliance on Google Cloud: example architectures

Example architectures for environments that comply with SAQ A, SAQ A-EP and SAQ D: the payment-processing flow, the customer-facing flow, the internal flow, and the monitoring and logging data flow.

## Signature / Usage

### Architecture overview

- The source illustrates the approaches to implementing an environment that complies with SAQ A, SAQ A-EP, and SAQ D (payment processing customer-facing flow, payment-processing internal flow, and monitoring and logging data flow, below).

### SAQ A

- The most basic architecture: payments are processed by a third party and no card data is accessed by merchant apps or pages.
- Flow: (1) the customer selects items and proceeds to check out; (2) the checkout app redirects the customer to a third-party payment processor; (3) the customer enters card information into a payment form that the third-party processor owns and maintains; (4) the processor checks the card information and charges or declines it; (5) the processor sends the customer back to the merchant app with transaction details; (6) the merchant app sends a verification request to the processor to confirm the transaction; (7) the processor responds to verify the details.
- Important: "PCI DSS supports third-party payment processors in an `<iframe>` under SAQ A, based on the security provided by a browser's same-origin policy. This policy restricts DOM access to the `<iframe>` from the parent page."
- Payment processing customer-facing flow: the app presents an `<iframe>` hosted by the processor; your app cannot access or monitor its contents because of cross-origin resource sharing limitations; the processor accepts or declines, then sends the customer back; your app checks the transaction response and never accessed or handled card information.
- Payment-processing internal flow (SAQ A & A-EP): the payment-processing app receives and parses the processor's response and sends some or all of it to the core app, then is finished with the transaction; the core app notifies customers.

### SAQ A-EP

- Centered on a payment-processing app on Compute Engine VM instances in a secure private network that use secure channels to communicate with services outside the network.
- Flow: (1) the customer enters card information into a payment form that your company owns and maintains; (2) on submit, the form information is securely passed to a third-party payment processor; (3) the processor checks and charges or declines; (4) the processor sends a response to your payment app, which passes a message to your core app.
- All interactions are logged and monitored with Cloud Logging and Cloud Monitoring.
- Customer-facing: the site presents a form hosted by your payment app; on submit the form goes directly to the processor, which accepts or declines and sends the customer back; the customer might not see the processor, but your app didn't access any card information on the server side.

### SAQ D

- Also centered on a payment-processing app on Compute Engine VMs in a secure private network using secure channels to outside services.
- Flow: (1) the customer enters card information into a form your company owns and maintains; (2) your payment app receives the form information; (3) your payment app validates the payment information and securely passes it to a third-party payment processor through a backend API; (4) the processor checks and charges or declines; (5) the processor responds to your payment app, which passes a message to your core app.
- Logged and monitored with Logging and Monitoring.
- Customer-facing: the customer is securely routed to the form through an HTTPS load balancer; your payment-processing app securely sends the information to the third-party processor, which accepts or declines and returns a response to the app.
- Internal flow: your payment-processing app validates the card information, sends it to the processor through a backend API, receives and processes the response, and sends some or all of it to the core app; the core app notifies the customer and delivers the product.

### Monitoring and logging data flow

- The source gives a diagram ("Monitoring and logging flow") with no further text.

## Options / Props

| Architecture | Who owns the payment form | Where card data goes | Compute |
|---|---|---|---|
| SAQ A | Third-party processor (`<iframe>` or redirect) | Directly to the processor; never to merchant apps or pages | Merchant app only checks the transaction response |
| SAQ A-EP | Your company | Form goes directly from the customer to the processor; no server-side access | Payment app on Compute Engine VMs |
| SAQ D | Your company | Your payment app receives, validates and sends via backend API | Payment app on Compute Engine VMs behind an HTTPS load balancer |

## Notes

- Source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.

## Related

- [pci-dss-compliance-in-gcp-overview.md](./pci-dss-compliance-in-gcp-overview.md)
- [pci-dss-compliance-in-gcp-environment-setup.md](./pci-dss-compliance-in-gcp-environment-setup.md)
