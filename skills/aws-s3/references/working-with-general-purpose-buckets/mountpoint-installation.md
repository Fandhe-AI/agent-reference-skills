---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint-installation.html
---

# Installing Mountpoint

## Signature / Usage

You can download and install prebuilt packages of Mountpoint for Amazon S3 by using the command line. The instructions for downloading and installing Mountpoint vary, depending on which Linux operating system that you're using.

### Amazon Linux 2023 (AL2023)

Mountpoint is available directly in the Amazon Linux 2023 repository since AL2023 version 2023.9.20251110.

1. Install it by entering the following command:

   ```
   sudo dnf install mount-s3
   ```

1. Verify that Mountpoint for Amazon S3 is successfully installed:

   ```
   mount-s3 --version
   ```

   You should see output similar to the following:

   ```
   mount-s3 1.21.0+1.amzn2023
   ```

### Other RPM-based distributions (Fedora, CentOS, RHEL)

1. Copy the following download URL for your architecture.

   *x86\_64*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/x86_64/mount-s3.rpm
   ```

   *ARM64 (Graviton)*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/arm64/mount-s3.rpm
   ```

1. Download the Mountpoint for Amazon S3 package. Replace `{{download-link}}` with the appropriate download URL from the preceding step.

   ```
   wget {{download-link}}
   ```

1. (Optional) Verify the authenticity and integrity of the downloaded file. First, copy the appropriate signature URL for your architecture.

   *x86\_64*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/x86_64/mount-s3.rpm.asc
   ```

   *ARM64 (Graviton)*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/arm64/mount-s3.rpm.asc
   ```

   Next, see [Verifying the signature of the Mountpoint for Amazon S3 package](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint-installation.html#mountpoint-install-verify).

1. Install the package by using the following command:

   ```
   sudo yum install ./mount-s3.rpm
   ```

1. Verify that Mountpoint is successfully installed by entering the following command:

   ```
   mount-s3 --version
   ```

   You should see output similar to the following:

   ```
   mount-s3 1.21.0
   ```

### DEB-based distributions (Debian, Ubuntu)

1. Copy the download URL for your architecture.

   *x86\_64*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/x86_64/mount-s3.deb
   ```

   *ARM64 (Graviton)*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/arm64/mount-s3.deb
   ```

1. Download the Mountpoint for Amazon S3 package. Replace `{{download-link}}` with the appropriate download URL from the preceding step.

   ```
   wget {{download-link}}
   ```

1. (Optional) Verify the authenticity and integrity of the downloaded file. First, copy the signature URL for your architecture.

   *x86\_64*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/x86_64/mount-s3.deb.asc
   ```

   *ARM64 (Graviton)*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/arm64/mount-s3.deb.asc
   ```

   Next, see [Verifying the signature of the Mountpoint for Amazon S3 package](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint-installation.html#mountpoint-install-verify).

1. Install the package by using the following command:

   ```
   sudo apt-get install ./mount-s3.deb
   ```

1. Verify that Mountpoint for Amazon S3 is successfully installed by running the following command:

   ```
   mount-s3 --version
   ```

   You should see output similar to the following:

   ```
   mount-s3 1.21.0
   ```

### Other Linux distributions

1. Consult your operating system documentation to install the `FUSE` and `libfuse2` packages, which are required.

1. Copy the download URL for your architecture.

   *x86\_64*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/x86_64/mount-s3.tar.gz
   ```

   *ARM64 (Graviton)*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/arm64/mount-s3.tar.gz
   ```

1. Download the Mountpoint for Amazon S3 package. Replace `{{download-link}}` with the appropriate download URL from the preceding step.

   ```
   wget {{download-link}}
   ```

1. (Optional) Verify the authenticity and integrity of the downloaded file. First, copy the signature URL for your architecture.

   *x86\_64*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/x86_64/mount-s3.tar.gz.asc
   ```

   *ARM64 (Graviton)*:

   ```
   https://s3.amazonaws.com/mountpoint-s3-release/latest/arm64/mount-s3.tar.gz.asc
   ```

   Next, see [Verifying the signature of the Mountpoint for Amazon S3 package](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint-installation.html#mountpoint-install-verify).

1. Install the package by using the following command:

   ```
   sudo mkdir -p /opt/aws/mountpoint-s3 && sudo tar -C /opt/aws/mountpoint-s3 -xzf ./mount-s3.tar.gz
   ```

1. Add the `mount-s3` binary to your `PATH` environment variable. In your `$HOME/.profile` file, append the following line:

   ```
   export PATH=$PATH:/opt/aws/mountpoint-s3/bin
   ```

   Adapted (not in the official docs): `${HOME}` is quoted in the `source` command so that a home directory path with spaces is not word-split.

   Save the `.profile` file, and run the following command:

   ```
   source "${HOME}/.profile"
   ```

1. Verify that Mountpoint for Amazon S3 is successfully installed by running the following command:

   ```
   mount-s3 --version
   ```

   You should see output similar to the following:

   ```
   mount-s3 1.21.0
   ```

### Verifying the signature of the Mountpoint for Amazon S3 package

1. Install GnuPG (the `gpg` command). It is required to verify the authenticity and integrity of a downloaded Mountpoint for Amazon S3 package. GnuPG is installed by default on Amazon Linux Amazon Machine Images (AMIs). After you installGnuPG, proceed to step 2.

1. Download the Mountpoint public key by running the following command:

   ```
   wget https://s3.amazonaws.com/mountpoint-s3-release/public_keys/KEYS
   ```

1. Import the Mountpoint public key into your keyring by running the following command:

   ```
   gpg --import KEYS
   ```

1. Verify the fingerprint of the Mountpoint public key by running the following command:

   ```
   gpg --fingerprint mountpoint-s3@amazon.com
   ```

   Confirm that the displayed fingerprint string matches one of the following:

   ```
   8AEF E705 EBE3 29C0 948C  75A6 6F1C 3B3A EF4B 030B
   673F E406 1506 BB46 9A0E  F857 BE39 7A52 B086 DA5A (older key)
   ```

   If the fingerprint string doesn't match, do not finish installing Mountpoint, and contact [AWS Support](https://aws.amazon.com/premiumsupport/).

1. Download the package signature file. Replace `{{signature-link}}` with the appropriate signature link from the preceding sections.

   ```
   wget {{signature-link}}
   ```

1. Verify the signature of the downloaded package by running the following command. Replace `{{signature-filename}}` with the file name from the previous step.

   ```
   gpg --verify {{signature-filename}}
   ```

   For example, on RPM-based distributions, including Amazon Linux, enter the following command:

   ```
   gpg --verify mount-s3.rpm.asc
   ```

1. The output should include the phrase `Good signature`. If the output includes the phrase `BAD signature`, redownload the Mountpoint package file and repeat these steps. If the issue persists, do not finish installing Mountpoint, and contact [AWS Support](https://aws.amazon.com/premiumsupport/).

   The output may include a warning about a trusted signature. This does not indicate a problem. It only means that you have not independently verified the Mountpoint public key.

### Mountpoint for Amazon S3

Mountpoint for Amazon S3 is a high-throughput open source file client for mounting an Amazon S3 bucket as a local file system. With Mountpoint, your applications can access objects stored in Amazon S3 through file system operations, such as open and read. Mountpoint automatically translates these operations into S3 object API calls, giving your applications access to the elastic storage and throughput of Amazon S3 through a file interface.

Mountpoint for Amazon S3 is [available for production use on your large-scale read-heavy applications](https://aws.amazon.com/blogs/aws/mountpoint-for-amazon-s3-generally-available-and-ready-for-production-workloads/): data lakes, machine learning training, image rendering, autonomous vehicle simulation, extract, transform, and load (ETL), and more.

Mountpoint supports basic file system operations, and can read files up to 50 TB in size. It can list and read existing files, and it can create new ones. It cannot modify existing files or delete directories, and it does not support symbolic links or file locking. Mountpoint is ideal for applications that do not need all of the features of a shared file system and POSIX-style permissions but require Amazon S3's elastic throughput to read and write large S3 datasets. For details, see [Mountpoint file system behavior](https://github.com/awslabs/mountpoint-s3/blob/main/doc/SEMANTICS.md) on GitHub. For workloads that require full POSIX support, we recommend [Amazon FSx for Lustre](https://aws.amazon.com/fsx/lustre/) and its [support for linking Amazon S3 buckets](https://docs.aws.amazon.com/fsx/latest/LustreGuide/create-dra-linked-data-repo.html).

Mountpoint for Amazon S3 is available only for Linux operating systems. You can use Mountpoint to access S3 objects in all storage classes except S3 Glacier Flexible Retrieval, S3 Glacier Deep Archive, S3 Intelligent-Tiering Archive Access Tier, and S3 Intelligent-Tiering Deep Archive Access Tier.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint-installation.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint-installation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Mountpoint for Amazon S3" (decision 2026-12-02).
- Adapted (not in the official docs): `source $HOME/.profile` is quoted as `source "${HOME}/.profile"`.

## Related

- [working-with-general-purpose-buckets](./README.md)
- [delete-bucket](./delete-bucket.md)
- [mountpoint-usage](./mountpoint-usage.md)
- [mountpoint-troubleshooting](./mountpoint-troubleshooting.md)
