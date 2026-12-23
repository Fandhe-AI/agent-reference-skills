---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html
---

# The branding editor and customizing managed login

## Signature / Usage

The branding editor is a visual design and editing tool for your managed login webpages. It's built into the Amazon Cognito console. In the branding editor, you start with a preview of your login pages and can proceed into a quick-setup option or a detailed view with advanced options. You can modify and preview style parameters or add a custom background image and logo. You can configure light mode and dark mode.

To begin, create a style that you can apply to your user pool or an app client.

**To get started with the branding editor**

1. [Create a domain](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-assign-domain.html) from the **Domain** tab, or update your existing domain. Under **Branding version**, set your domain to use **Managed login**.

1. You don't have to remove the style that your app client already displays. When you assign another style, Amazon Cognito replaces the assignment in one step. To change the style of an app client that you have already set up, open the **App clients** menu, select your app client, and choose a style under **Managed login style**.

1. Navigate to the **Managed login** menu in your user pool. If you haven't already, follow the prompt to select a [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html) that includes managed login. You can also select **Preview this feature** if you want to check out the branding editor without making changes.

1. Under **Styles**, choose **Create a style**.

1. Enter a **Style name**, choose the app clients that you want to display your style, and select **Create**. You can choose more than one app client, create a new one, or create the style without app clients.

1. The Amazon Cognito console launches the branding editor. When your style has more than one app client, choose the app client that the preview and the editor represent. Your edits apply to the style itself, so they affect every app client that displays it.

1. Choose a tab where you want to start editing, or select **Launch editor** and enter [quick setup](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html#branding-designer-quick-setup). The following tabs are available:  
**Components**  
Configure styles for headers, footers, and individual UI elements.

1. To make choices about initial settings, enter quick setup. Select **Change settings category** and choose **Quick setup**. When you select **Proceed**, the branding editor launches with a set of basic options for you to configure.

### Text and localization

You can't modify or localize text in the branding editor. Instead, add a `lang` query parameter to the URL that you distribute to users. This parameters causes your managed login pages to be localized into one of several available languages. For more information, see [Managed login localization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#managed-login-localization). 

### Quick setup

The **Launch branding editor** button loads a visual editor for your managed login configuration where you can select from a variety of primary customization options. As you make selections, Amazon Cognito renders your managed login changes in a preview window. To return to the detailed settings menu, select the **Change settings category** button.

**How should the page background look?**    
**Background type**  
The **Show image** checkbox indicates whether you want a background image or to set a solid background color.  

1. To use an image, select **Show image** and choose a background image for light and dark modes. You can also set a dark-mode and light-mode **Page background color** for areas of the background that aren't covered by the image.

1. To use only a color for the background, deselect **Show image** and choose a light-mode and dark-mode **Page background color**.

### Detailed settings

In the detailed settings view, you can modify individual components in the **Foundation** and **Components**. The **Preview** tab displays a preview of managed login in the current context with your customizations.

To enter the visual editor for a component, choose the edit icon in the tile for the component. From the theme studio editor, you can switch between components with the **Change setting category** button.

### API and SDK operations for managed login branding

You can also apply branding to a managed login style with the API operations [CreateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html) and [UpdateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateManagedLoginBranding.html). These operations are ideal for creating identical or slightly modified versions of a branding style for another app client or user pool. Query the managed login branding of an existing style with the API operation [DescribeManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DescribeManagedLoginBranding.html), then modify the output as needed and apply it to another resource.

The `UpdateManagedLoginBranding` operation changes the settings of a style. It doesn't change the app clients that display the style. To change the style that an app client displays, assign the other style with `AssociateManagedLoginBranding`. You don't have to delete the current style and create a new one.

To work with the styles in a user pool, list them with [ListManagedLoginBrandings](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ListManagedLoginBrandings.html). The response has a summary of each style, including the `ManagedLoginBrandingName` that you set in your create or update request. Give your styles names that describe the applications they serve, for example `retail-apps`, so that you can tell them apart in the response. To find the app clients that display a style, pass its ID to [ListManagedLoginBrandingAssociations](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ListManagedLoginBrandingAssociations.html).

Setting up managed login branding in an API or SDK request requires that your settings be embedded in a JSON file that's converted to a `Document` datatype. The following is guidance for images that you can add and for generating programmatic requests to configure a branding style.

#### Share one style between app clients

When several app clients in a user pool present the same managed login pages, assign them one style instead of maintaining a copy of your settings for each one. An update to the style then applies to every app client that displays it. You can assign a style to a maximum of 100 app clients. For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

##### Amazon Cognito console

**To assign a style to more app clients**

1. In your user pool, choose the **Managed login** menu. Under **Styles**, choose the style that you want to share.

1. Under **App clients**, choose **Assign app clients**.

1. Select the app clients that you want to display the style, then choose **Assign**. The app clients that you assigned now display the style in managed login, and later updates to the style apply to all of them.

To stop an app client from displaying the style, select it under **App clients** and choose **Remove**. The app client then has no style, and its managed login pages are unavailable until you assign one.

> [!NOTE]
> You can assign a style to a maximum of 100 app clients. For more information about the limit, see [Amazon Cognito user pools resource quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#resource-quotas-cup).

##### Amazon Cognito user pools API

Omit `ClientId` from your [CreateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html) request to create a style that no app client displays yet. The following is an example JSON request body that creates a named style with the default settings that Amazon Cognito provides:

```json
{
   "ManagedLoginBrandingName": "retail-apps",
   "UseCognitoProvidedValues": true,
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

Replace the example values with your own:
- `ManagedLoginBrandingName`: a name that identifies the style when you list the styles in your user pool.
- `UseCognitoProvidedValues`: specifies whether the style applies the default settings that Amazon Cognito manages. When you set this to `true`, omit `Settings` and `Assets`.
- `UserPoolId`: the ID of your user pool.

Record the `ManagedLoginBrandingId` from the response, then assign the style to each app client with an `AssociateManagedLoginBranding` request. The following is an example JSON request body:

```json
{
   "ClientId": "1example23456789",
   "ManagedLoginBrandingId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
   "UserPoolId": "us-east-1_EXAMPLE"
}
```

Replace the example values with your own:
- `ClientId`: the ID of the app client that you want to display the style.
- `ManagedLoginBrandingId`: the ID of the style, from the `CreateManagedLoginBranding` response.
- `UserPoolId`: the ID of your user pool.

To move an app client to a different style, send an `AssociateManagedLoginBranding` request with the other style's ID. To remove a style from an app client without replacing it, send a `DisassociateManagedLoginBranding` request. The app client has no style until you assign one, and its managed login pages are unavailable.

> [!NOTE]
> You can delete a style that has no app clients or one app client. To delete a style that several app clients display, first remove the other assignments. This restriction prevents the deletion of a style from changing the managed login pages of app clients that you didn't intend to change.
>
> Deleting an app client doesn't delete the style that it displayed. The style remains in your user pool, and you can assign it to other app clients or delete it.

#### Image assets

[CreateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html) and [UpdateManagedLoginBranding](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateManagedLoginBranding.html) include an `Assets` parameter. This parameter is an array of image files in base64-encoded binary format.

> [!NOTE]
> Programmatic requests that create or update branding style must have a request size of no more than 2 MB. The assets in your request might make it exceed this limit. If this is the case, break your request up into multiple `UpdateManagedLoginBranding` requests for groups of parameters that don't exceed the maximum request size. These requests don't result in unspecified parameters being set to default, so you can send partial requests without any effect on existing settings.

Some assets have limitations on the filetypes that you can submit.

| Asset | Accepted file extensions | 
| --- | --- | 
| FAVICON\_ICO | ico | 
| FAVICON\_SVG | svg | 
| EMAIL\_GRAPHIC | png, svg, jpeg | 
| SMS\_GRAPHIC | png, svg, jpeg | 
| AUTH\_APP\_GRAPHIC | png, svg, jpeg | 
| PASSWORD\_GRAPHIC | png, svg, jpeg | 
| PASSKEY\_GRAPHIC | png, svg, jpeg | 
| PAGE\_HEADER\_LOGO | png, svg, jpeg | 
| PAGE\_HEADER\_BACKGROUND | png, svg, jpeg | 
| PAGE\_FOOTER\_LOGO | png, svg, jpeg | 
| PAGE\_FOOTER\_BACKGROUND | png, svg, jpeg | 
| PAGE\_BACKGROUND | png, svg, jpeg | 
| FORM\_BACKGROUND | png, svg, jpeg | 
| FORM\_LOGO | png, svg, jpeg | 
| IDP\_BUTTON\_ICON | ico, svg | 

Files of the SVG type support the following attributes and elements.

##### Attributes

```
accent-height, accumulate, additivive, alignment-baseline, ascent, attributename, attributetype, azimuth, basefrequency, baseline-shift, begin, bias, by, class, clip, clip-path, clip-rule, color, color-interpolation, color-interpolation-filters, color-profile, color-rendering, cx, cy, d, dx, dy, diffuseconstant, direction, display, divisor, dur, edgemode, elevation, end, fill, fill-opacity, fill-rule, filter, filterunits, flood-color, flood-opacity, font-family, font-size, font-size-adjust, font-stretch, font-style, font-variant, font-weight, fx, fy, g1, g2, glyph-name, glyphref, gradientunits, gradienttransform, height, href, id, image-rendering, in, in2, k, k1, k2, k3, k4, kerning, keypoints, keysplines, keytimes, lang, lengthadjust, letter-spacing, kernelmatrix, kernelunitlength, lighting-color, local, marker-end, marker-mid, marker-start, markerheight, markerunits, markerwidth, maskcontentunits, maskunits, max, mask, media, method, mode, min, name, numoctaves, offset, operator, opacity, order, orient, orientation, origin, overflow, paint-order, path, pathlength, patterncontentunits, patterntransform, patternunits, points, preservealpha, preserveaspectratio, r, rx, ry, radius, refx, refy, repeatcount, repeatdur, restart, result, rotate, scale, seed, shape-rendering, specularconstant, specularexponent, spreadmethod, stddeviation, stitchtiles, stop-color, stop-opacity, stroke-dasharray, stroke-dashoffset, stroke-linecap, stroke-linejoin, stroke-miterlimit, stroke-opacity, stroke, stroke-width, style, surfacescale, tabindex, targetx, targety, transform, text-anchor, text-decoration, text-rendering, textlength, type, u1, u2, unicode, values, viewbox, visibility, vert-adv-y, vert-origin-x, vert-origin-y, width, word-spacing, wrap, writing-mode, xchannelselector, ychannelselector, x, x1, x2, xmlns, y, y1, y2, z, zoomandpan
```

##### Elements

```
svg, a, altglyph, altglyphdef, altglyphitem, animatecolor, animatemotion, animatetransform, audio, canvas, circle, clippath, defs, desc, ellipse, filter, font, g, glyph, glyphref, hkern, image, line, lineargradient, marker, mask, metadata, mpath, path, pattern, polygon, polyline, radialgradient, rect, stop, style, switch, symbol, text, textpath, title, tref, tspan, video, view, vkern, feBlend, feColorMatrix, feComponentTransfer, feComposite, feConvolveMatrix, feDiffuseLighting, feDisplacementMap, feDistantLight, feFlood, feFuncA, feFuncB, feFuncG, feFuncR, feGaussianBlur, feMerge, feMergeNode, feMorphology, feOffset, fePointLight, feSpecularLighting, feSpotLight, feTile, feTurbulence
```

## Options / Props

| Term | Description |
| --- | --- |
| Preview | See how your current selections look in your managed login pages. |
| Foundation | Set an overall theme, configure links to external identity providers, and style form fields. |

### Quick setup

| Term | Description |
| --- | --- |
| What should be the overall look and feel? | Configure basic theme settings for managed login. |
| Display mode | Choose a light-mode, dark-mode, or adaptive experience for your managed login. The adaptive settings defers to the user's browser preference when Amazon Cognito renders managed login. When you choose a browser-adaptive mode, you can choose different colors and logo images for light and dark mode. |
| Spacing | Set the default spacing between elements in the page. |
| Border radius | Set the rounding depth of the outer border of elements. |
| How should forms look? | Configure settings for the form elements of managed login. Examples of form items are login and code prompts. |
| Horizontal alignment | Set the horizontal alignment of form fields. |
| Form logo | Set the positioning of your logo image. |
| Logo image | Choose a logo image file to include in the form element for light and dark modes. To upload an image, select the **Logo image** dropdown, choose **Add new asset**, and add a logo file. |
| Primary branding color | Set a theme color for light and dark modes. This color is applied as the background color to all elements classified as primary. |
| How should headers look? | Choose whether you want to include a header in your managed login pages. The header can contain a logo image. |
| Header logo | Set the position of the logo image in your header. |
| Logo image | Choose a logo position and a logo image file to include in the header. To upload an image, select the **Logo image** dropdown, choose **Add new asset**, and add a logo file. |
| Header background color | Set the light and dark mode colors for the background of the header. |

### Foundation

| Term | Description |
| --- | --- |
| App style | Configure the basics of your managed login configuration. This category has settings for the overall theme, text spacing, and the page header and footer. |
| Display mode | Choose a light-mode, dark-mode, or adaptive experience for your managed login pages. When you choose a browser-adaptive mode, you can choose different colors and logo images for light and dark mode. |
| Spacing | Set the default spacing between elements in the page. |
| Authentication behavior | Configure styles for the buttons that connect your users to external identity providers (IdPs). This section includes the option **Domain search input** to have managed login prompt users for an email address and match them with their [SAML identity provider identifier](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managing-saml-idp-naming.html). |
| Form behavior | Configure styles for input forms: the positioning of inputs, colors, and alignment of elements. |

### Components

| Term | Description |
| --- | --- |
| Buttons | Styles for buttons that Amazon Cognito renders on managed login pages. |
| Divider | Styles for divider lines and boundaries between managed login elements like the input form and the external-provider sign-in selector. |
| Dropdown | Styles for dropdown menus. |
| Favicon | Styles for the image that Amazon Cognito provides for the tab and bookmark icon. |
| Focus rings | Styles for the highlights that indicate a currently selected input. |
| Form container | Styles for the elements that bound a form. |
| Global footer | Styles for the footer that Amazon Cognito displays at the bottom of managed login pages. |
| Global header | Styles for the header that Amazon Cognito displays at the top of managed login pages. |
| Indications | Styles for error and success messages. |
| Option controls | Styles for checkboxes, multi-selects, and other input prompts. |
| Page background | Styles for the overall background of managed login. |
| Inputs | Styles for form-field input prompts. |
| Link | Styles for hyperlinks in managed login pages. |
| Text for page | Styles for in-page text. |
| Text for field | Styles for the text around form inputs. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-brandingeditor.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- Mechanical change: heading levels are shifted under the template sections; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); tabbed sections are written as sub-sections or italic labels named after the tabs; callouts are written as GitHub alerts; links to in-page anchors that have no heading in this skill page are written as absolute links to the source page; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- The generated pages under `references/api/` are built from `api-models-aws` commit `5f67801665323ce243c208079783ed895324e99a` (2026-11-30): they have no `AssociateManagedLoginBranding`, `DisassociateManagedLoginBranding`, `ListManagedLoginBrandings` or `ListManagedLoginBrandingAssociations` operation and mark `ClientId` of `CreateManagedLoginBranding` as required, while https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html (retrieved 2026-12-24) shows `ClientId` as `Required: No`.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Omitted: the "Tools for managed login branding operations" section (its introduction, the "To update branding in the user pools API" procedure and the example `DescribeManagedLoginBrandingByClient` request body), because the procedure sends the response body with only the top-level `ManagedLoginBranding` element removed, while the response syntax of https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DescribeManagedLoginBrandingByClient.html (retrieved 2026-12-24) includes `CreationDate`, `LastModifiedDate` and `UseCognitoProvidedValues`, which are not all in the request syntax of https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateManagedLoginBranding.html (retrieved 2026-12-24), and that page states for `UseCognitoProvidedValues`: "When you specify `true` for this option, you must also omit values for `Settings` and `Assets` in the request."
- Omitted: the empty **Foundation** and **Components** headings under Detailed settings.

## Related

- [README](./README.md)
- [User pool managed login](./cognito-user-pools-managed-login.md)
- [Configuring a user pool domain](./cognito-user-pools-assign-domain.md)
- [Using the Amazon Cognito prefix domain for managed login](./cognito-user-pools-assign-domain-prefix.md)
- [Using your own domain for managed login](./cognito-user-pools-add-custom-domain.md)
- [Apply branding to managed login pages](./managed-login-branding.md)
