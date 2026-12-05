---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gitsync-enable-comments-on-pull-requests.html
---

# Enable CloudFormation to post a summary of stack changes in pull requests

## Signature / Usage

This topic shows you how to enable CloudFormation to post a summary of stack changes in pull requests in your Git repository.

By enabling the comments on pull requests feature, you allow CloudFormation to post a comment that describes the differences between the current stack configuration and the proposed changes when the repo files are updated. This comment provides a summary of the resources that will be added, modified, or deleted, allowing you to perform a thorough code review before merging the pull request.

**To enable comments on pull requests for a new stack (console)**
When you create the stack, on the **Specify stack details** page, under **Template definition repository**, make sure the **Enable comment on pull request** toggle is switched on. This is the default setting for new stacks.

**To enable comments on pull requests for an existing stack (console)**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose the AWS Region that you created your stack in.

1. On the **Stacks** page, choose the running stack that you want to update.

1. Choose the **Git sync** tab, and then choose **Edit**.

1. On the **Edit Git sync settings** page, under **Template definition repository**, switch the **Enable comment on pull request** toggle on.

1. Choose **Update configuration**.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/git-sync-concepts-terms.html

```yaml
template-file-path: fargate-srvc/my-stack-template.yaml

parameters: 
    image: public.ecr.aws/lts/nginx:latest
    task_size: x-small
    max_capacity: 5
    port: 8080
    env: production
tags:
    cost-center: '123456'
    org: 'AWS'
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gitsync-enable-comments-on-pull-requests.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/gitsync-enable-comments-on-pull-requests.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/git-sync-concepts-terms.html (retrieved 2026-12-02): the source page has no code, so the stack deployment file example from the related Git sync concepts page is borrowed because the pull request comments summarize changes to the template and deployment files.

## Related

- [syncing-stacks-with-git-source-code](./README.md)
- [How Git sync works with CloudFormation](./git-sync-concepts-terms.md)
- [Prerequisites for syncing stacks to a Git repository using Git sync](./git-sync-prereq.md)
- [Create a stack from repository source code with Git sync](./git-sync-create-stack-from-repository-source-code.md)
- [Git sync status dashboard](./git-sync-status.md)
- [git-sync](../overview/git-sync.md)
