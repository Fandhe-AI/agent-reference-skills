# Photo Picker

Built-in system UI (`ActivityResultContracts.PickVisualMedia` / `PickMultipleVisualMedia`) that lets users grant access to selected images and videos without a broad storage permission.

## Signature / Usage

```kotlin
// Single item
val pickMedia = registerForActivityResult(PickVisualMedia()) { uri: Uri? ->
    if (uri != null) {
        Log.d("PhotoPicker", "Selected URI: $uri")
    }
}
pickMedia.launch(PickVisualMediaRequest(PickVisualMedia.ImageOnly))

// Multiple items (max 5)
val pickMultipleMedia = registerForActivityResult(PickMultipleVisualMedia(5)) { uris ->
    Log.d("PhotoPicker", "Number of items selected: ${uris.size}")
}
pickMultipleMedia.launch(PickVisualMediaRequest(PickVisualMedia.ImageAndVideo))
```

Preselect previously granted items in the multi-select picker by overriding `createIntent`. Preselection needs API level 36 or higher, or Android 11 (API level 30) with SDK Extensions 15; this example imports from the beta `androidx.photopicker:photopicker-activity` artifact:

```kotlin
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.provider.MediaStore
import androidx.photopicker.activity.PickMultipleVisualMedia
import androidx.photopicker.activity.PickVisualMediaRequest

class PreselectedPickMultipleVisualMedia(
    maxItems: Int,
    private val preSelectedUris: ArrayList<Uri>,
) : PickMultipleVisualMedia(maxItems) {
    override fun createIntent(
        context: Context,
        input: PickVisualMediaRequest,
    ): Intent {
        return super.createIntent(context, input).apply {
            putParcelableArrayListExtra(
                MediaStore.EXTRA_PICKER_PRE_SELECTION_URIS,
                preSelectedUris,
            )
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `PickVisualMedia` | `ActivityResultContract<PickVisualMediaRequest, Uri?>` | — | Contract for selecting a single image/video. |
| `PickMultipleVisualMedia(maxItems)` | `ActivityResultContract<PickVisualMediaRequest, List<Uri>>` | — | Contract for selecting multiple items, capped by `maxItems`. |
| `PickVisualMedia.ImageOnly` / `VideoOnly` / `ImageAndVideo` | media type | — | Restricts selectable media type. |
| `PickVisualMedia.SingleMimeType(mimeType)` | media type | — | Restricts to one specific MIME type (e.g. `"image/gif"`). |
| `PickVisualMediaRequest.Builder().setMediaCapabilitiesForTranscoding(...)` | builder (API 33+) | — | Requests HDR video transcoding to a target capability set. |
| `PickVisualMedia.isPhotoPickerAvailable(context)` | `(Context) -> Boolean` | — | Checks whether the system photo picker is available on-device. |
| `MediaStore.getPickImagesMaxLimit` | platform method | — | Returns the maximum number of items you can request in multi-select. |
| `MediaStore.EXTRA_PICKER_PRE_SELECTION_URIS` | intent extra (API 36+, or Android 11+ with SDK Extensions 15) | — | Previously granted URIs that appear already selected when the picker opens. |

## Notes

- Native availability: Android 11+ (API level 30+) with Modular System Components; backported to Android 4.4+ (API level 19+) via Google Play services.
- If the photo picker is unavailable, the contract automatically falls back to `ACTION_OPEN_DOCUMENT`. In that case, the system ignores the specified maximum item limit.
- Preselection: `PickVisualMediaRequest.Builder` doesn't expose a direct setter, so extend `PickMultipleVisualMedia` and add the extra in `createIntent` (the guide's example imports it from `androidx.photopicker.activity`). Pass only `MediaStore` content URIs previously returned from `MediaStore.ACTION_PICK_IMAGES` in multi-select mode, and no more than the picker's configured limit.
- Requires `androidx.activity` v1.7.0+ for the basic contracts. For ordered selection, accent color, default tab, and HDR transcoding, use `androidx.activity` 1.13.0 or higher (stable 1.13.1).
- `androidx.photopicker:photopicker-activity:1.0.0-beta01` (beta; package `androidx.photopicker.activity`) is what the current guide uses for the full feature set, including selection constraints, highlighting, aspect ratio customization, and opt-in location metadata (`PickVisualMediaRequest.Builder.setLocationMetadataAccessRequested(true)`, API 37.1, or API 33 with SDK Extensions 23). There is no stable release.
- Persist access to a returned `Uri` with `contentResolver.takePersistableUriPermission(uri, Intent.FLAG_GRANT_READ_URI_PERMISSION)`; capped at 5,000 media grants per app.
- No `READ_MEDIA_IMAGES` / `READ_MEDIA_VIDEO` permission is required since access is scoped to user-selected items.
- Source: https://developer.android.com/training/data-storage/shared/photo-picker/standard (retrieved 2026-12-26)

## Related

- [MediaStore](./mediastore.md)
- [Storage Access Framework](./storage-access-framework.md)
- [Uri permission grants](./uri-permissions.md)
