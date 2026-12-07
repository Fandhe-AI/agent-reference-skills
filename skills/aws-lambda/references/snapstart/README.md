# snapstart

| Name | Description | Path |
| --- | --- | --- |
| Improving startup performance with Lambda SnapStart | Lambda SnapStart can provide as low as sub-second startup performance, typically with no changes to your Event Function code. | [snapstart.md](./snapstart.md) |
| Activating and managing Lambda SnapStart | Use the Lambda console, the AWS CLI, or the Lambda API to activate SnapStart on a Lambda function. | [snapstart-activate.md](./snapstart-activate.md) |
| Handling uniqueness with Lambda SnapStart | To maintain randomness when working with Lambda SnapStart, use a CSPRNG and avoid caching random values during initialization. | [snapstart-uniqueness.md](./snapstart-uniqueness.md) |
| Lambda SnapStart runtime hooks for Python | Use Python runtime hooks to implement code before creating a Lambda function snapshot or after restoring a snapshot. | [snapstart-runtime-hooks-python.md](./snapstart-runtime-hooks-python.md) |
| Implementing SnapStart hooks for container images | Implement the SnapStart Runtime API contract in your custom runtime or container image to participate in the SnapStart lifecycle. | [snapstart-runtime-hooks-custom.md](./snapstart-runtime-hooks-custom.md) |
| Monitoring for Lambda SnapStart | CloudWatch records the Init Duration and Restore Duration for Lambda SnapStart functions. | [snapstart-monitoring.md](./snapstart-monitoring.md) |
| Maximize Lambda SnapStart performance | Learn how to optimize function performance with Lambda SnapStart. | [snapstart-best-practices.md](./snapstart-best-practices.md) |
| Troubleshooting SnapStart errors for Lambda Event Functions | Resolve common issues that occur when creating and invoking Lambda function snapshots. | [snapstart-troubleshooting.md](./snapstart-troubleshooting.md) |
