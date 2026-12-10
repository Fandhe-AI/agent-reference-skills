# hosting-a-static-website

| Name | Description | Path |
| --- | --- | --- |
| Website endpoints | Configure an Amazon S3 bucket for website hosting to make it available through the AWS Region-specific website endpoint. | [websiteendpoints.md](./websiteendpoints.md) |
| Enabling website hosting | Enable website hosting through the Amazon S3 console. | [enablewebsitehosting.md](./enablewebsitehosting.md) |
| Configuring an index document | Configure your Amazon S3 bucket as a website by providing the name of an index document, which is the root of a website, often called the default page. | [indexdocumentsupport.md](./indexdocumentsupport.md) |
| Configuring a custom error document | Configure your Amazon S3 bucket as a website by providing a custom error document of HTTP response codes. | [customerrordocsupport.md](./customerrordocsupport.md) |
| Setting permissions for website access | Configure your Amazon S3 bucket as a website by granting access permissions to the website through a bucket policy. | [websiteaccesspermissionsreqd.md](./websiteaccesspermissionsreqd.md) |
| (Optional) Logging web traffic | An optional step to configure web traffic logging for your static website. | [loggingwebsitetraffic.md](./loggingwebsitetraffic.md) |
| (Optional) Configuring a webpage redirect | Configure your bucket as a website by setting up redirect locations where you can redirect requests for an object to another object. | [how-to-page-redirect.md](./how-to-page-redirect.md) |
| Using cross-origin resource sharing (CORS) | Cross-origin resource sharing (CORS) defines a way for client web applications that are loaded in one domain to interact with resources in a different domain. | [cors.md](./cors.md) |
| Elements of a CORS configuration | Create an XML or JSON CORS configuration on your bucket. | [managecorsusing.md](./managecorsusing.md) |
| Configuring cross-origin resource sharing (CORS) | Enable cross-origin resource sharing by setting a CORS configuration on your bucket using the AWS Management Console, the REST API, or the AWS SDKs. | [enabling-cors-examples.md](./enabling-cors-examples.md) |
| Testing CORS | Testing your CORS Configuration using curl. | [testing-cors.md](./testing-cors.md) |
| Troubleshooting CORS | Troubleshoot common problems encountered when you configure CORS for your bucket. | [cors-troubleshooting.md](./cors-troubleshooting.md) |
| Tutorial: Configuring a static website on Amazon S3 | Walk through a code example of how to configure a bucket for website hosting using the Amazon S3 website endpoint. | [hostingwebsiteons3setup.md](./hostingwebsiteons3setup.md) |
| Speeding up your website with Amazon CloudFront | Walk through an example of how to set up Amazon CloudFront to speed up a static website on Amazon S3. | [website-hosting-cloudfront-walkthrough.md](./website-hosting-cloudfront-walkthrough.md) |
| Cleaning up your example resources | In Amazon S3, delete the AWS resources that you don't need. | [getting-started-cleanup.md](./getting-started-cleanup.md) |
| Deploying a static website to AWS Amplify Hosting from an S3 general purpose bucket | Learn how to deploy a static website using Amplify Hosting. | [website-hosting-amplify.md](./website-hosting-amplify.md) |
