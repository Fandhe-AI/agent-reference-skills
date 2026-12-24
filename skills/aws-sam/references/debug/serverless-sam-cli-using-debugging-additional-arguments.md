---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-debugging-additional-arguments.html
---

# Pass multiple runtime arguments when debugging with AWS SAM

## Signature / Usage

You may choose to pass additional runtime arguments with AWS SAM to inspect issues and troubleshoot variables more effectively. Doing this provides added control and flexibility to your debugging process, which can help you with customized runtime configurations and environments.

To pass additional runtime arguments when you're debugging your function, use the environment variable `DEBUGGER_ARGS`. This passes a string of arguments directly into the run command that the AWS SAM CLI uses to start your function.

For example, if you want to load a debugger like iKPdb at the runtime of your Python function, you could pass the following as `DEBUGGER_ARGS: -m ikpdb --ikpdb-port=5858 --ikpdb-working-directory=/var/task/ --ikpdb-client-working-directory=/myApp --ikpdb-address=0.0.0.0`. This would load iKPdb at runtime with the other arguments you’ve specified.

In this case, your full AWS SAM CLI command would be:

Adapted (not in the official docs): `DEBUGGER_ARGS` is set for `sam local invoke` instead of `echo`, and `--event -` is added.

```
echo {} | DEBUGGER_ARGS="-m ikpdb --ikpdb-port=5858 --ikpdb-working-directory=/var/task/ --ikpdb-client-working-directory=/myApp --ikpdb-address=0.0.0.0" sam local invoke --event - -d 5858 myFunction
```

You can pass debugger arguments to the functions of all runtimes.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-debugging-additional-arguments.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-debugging-additional-arguments.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source writes `DEBUGGER_ARGS="..." echo {} | sam local invoke ...`; https://www.gnu.org/software/bash/manual/html_node/Environment.html (retrieved 2026-12-24) states "These assignment statements affect only the environment seen by that command.", so the variable would reach `echo` and not `sam`. https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.html (retrieved 2026-12-24) states "To input JSON from `stdin`, you must pass in the value '-'." for the `--event` option.

## Related

- [README](./README.md)
- [Validate your AWS SAM applications with CloudFormation Linter](./validate-cfn-lint.md)
- [Locally debug functions with AWS SAM](./serverless-sam-cli-using-debugging.md)
