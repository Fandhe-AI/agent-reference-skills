---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.html
---

# Installing Docker to use with the AWS SAM CLI

## Signature / Usage

Docker is an application that runs containers on your machine. With Docker, AWS SAM can provide a local environment similar to AWS Lambda as a container to build, test, and debug your serverless applications.

> [!NOTE]
> Docker is required only for testing your applications locally and for building deployment packages using the `--use-container` option.

### Installing Docker

Follow these instructions to install Docker on your operating system.

#### Linux

Docker is available on many different operating systems, including most modern Linux distributions, such as CentOS, Debian, and Ubuntu. For information about installing Docker on your particular operating system, see [Get Docker](https://docs.docker.com/get-docker/) on the Docker Docs website.

**To install Docker on Amazon Linux 2 or Amazon Linux 2023**

1. Update the installed packages and package cache on your instance.

   ```
   $ sudo yum update -y
   ```

1. Install the most recent Docker Community Edition package.
   - For Amazon Linux 2, run the following:

     ```
     $ sudo amazon-linux-extras install docker
     ```
   - For Amazon Linux 2023, run the following:

     ```
     $ sudo yum install -y docker
     ```

1. Start the Docker service.

   ```
   $ sudo service docker start
   ```

1. Add the `ec2-user` to the `docker` group so that you can run Docker commands without using **sudo**.

   ```
   $ sudo usermod -a -G docker ec2-user
   ```

1. Pick up the new `docker` group permissions by logging out and logging back in again. To do this, close your current SSH terminal window and reconnect to your instance in a new one. Your new SSH session should have the appropriate `docker` group permissions.

   Alternatively, to apply the new group permissions to your current terminal session without logging out, run the following command:

   ```
   $ newgrp docker
   ```

1. Verify that the `ec2-user` can run Docker commands without using **sudo**.

   ```
   $ docker ps
   ```

   You should see the following output, confirming that Docker is installed and running:

   ```
    CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
   ```

> [!NOTE]
> On Linux, to build and run Lambda Event Functions with a different instruction set architecture than your host machine, there are additional steps to configure Docker.

If you run into issues installing Docker, see [Troubleshooting installation errors](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html#sam-cli-troubleshoot-install). Or, see the [Troubleshooting](https://docs.docker.com/engine/install/linux-postinstall/#troubleshooting) section of **Post-installation steps for Linux** on the Docker Docs website.

#### macOS

> [!NOTE]
> Docker Desktop is officially supported, but starting with AWS SAM CLI version 1.47.0, you can use alternatives as long as they use the Docker runtime.

1. Install Docker

   The AWS SAM CLI supports Docker running on macOS Sierra 10.12 or later. For how to install Docker, see [Install Docker Desktop for Mac](https://docs.docker.com/docker-for-mac/install/) on the Docker Docs website.

1. Configure your shared drives

   The AWS SAM CLI requires that the project directory, or any parent directory, is listed in a shared drive. This may require file sharing. For more information, see the [Volume mounting requires file sharing](https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/#volume-mounting-requires-file-sharing-for-any-project-directories-outside-of-home) troubleshooting topic at *Docker docs*.

1. Verify the installation

   After Docker is installed, verify that it's working. Also confirm that you can run Docker commands from the command line (for example, `docker ps`). You don't need to install, fetch, or pull any containers—the AWS SAM CLI does this automatically as required.

If you run into issues installing Docker, for more troubleshooting tips, see the [Troubleshoot and diagnose](https://docs.docker.com/docker-for-mac/troubleshoot/) section of the Docker Docs website.

#### Windows

> [!NOTE]
> AWS SAM officially supports Docker Desktop. However, starting with AWS SAM CLI version 1.47.0, you can use alternatives as long as they use the Docker runtime.

1. Install Docker.

   Docker Desktop supports the most recent Windows operating system. For legacy versions of Windows, the Docker Toolbox is available. Choose your version of Windows for the correct Docker installation steps:
   - To install Docker for Windows 10, see [Install Docker Desktop for Windows](https://docs.docker.com/docker-for-windows/install/) on the Docker Docs website.
   - To install Docker for earlier versions of Windows, see [The Docker Toolbox](https://github.com/docker-archive/toolbox) on the Docker Toolbox GitHub repository.

1. Configure your shared drives.

   The AWS SAM CLI requires that the project directory, or any parent directory, is listed in a shared drive. In some cases, you must share your drive for Docker to function properly.

1. Verify the installation.

   After Docker is installed, verify that it's working. Also confirm that you can run Docker commands from the command line (for example, **docker ps**). You don't need to install, fetch, or pull any containers—the AWS SAM CLI does this automatically as required.

If you run into issues installing Docker, for more troubleshooting tips, see the [Troubleshoot and diagnose](https://docs.docker.com/docker-for-mac/troubleshoot/) section of the Docker Docs website.

### Next steps

For how to install the AWS SAM CLI, see [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; a space just inside a link text is removed; apart from the omissions below, the wording is unchanged.
- Omitted: the sentence with the example command for running `arm64` functions on an `x86_64` machine, because the command runs a third-party image that is not pinned to a digest with `--privileged`. See https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.html#install-docker-instructions-linux.

## Related

- [README](./README.md)
- [Installing Finch to use with the AWS SAM CLI](./install-finch.md)
- [AWS SAM CLI troubleshooting](./sam-cli-troubleshooting.md)
- [Install the AWS SAM CLI](../getting-started/install-sam-cli.md)
