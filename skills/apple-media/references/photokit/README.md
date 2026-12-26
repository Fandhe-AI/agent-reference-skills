# PhotoKit

| Name | Description | Path |
|------|-------------|------|
| PHPhotoLibrary | Manages access and changes to the user's photo library; handles authorization and change blocks | [phphotolibrary.md](./phphotolibrary.md) |
| PHAsset | Immutable metadata object representing an image, video, or Live Photo in the Photos library | [phasset.md](./phasset.md) |
| PHAssetCollection | Represents a Photos grouping (album, smart album, moment); members fetched separately | [phassetcollection.md](./phassetcollection.md) |
| PHFetchResult | Lazily-loaded, thread-safe ordered list returned from Photos fetch methods | [phfetchresult.md](./phfetchresult.md) |
| PHFetchOptions | Configuration for filtering, sorting, and limiting Photos fetch results | [phfetchoptions.md](./phfetchoptions.md) |
| PHImageManager | Retrieves image and video data (thumbnails, full-size, AVAsset) for Photos assets | [phimagemanager.md](./phimagemanager.md) |
| PHCachingImageManager | PHImageManager subclass optimized for batch-preloading thumbnails in collection views | [phcachingimagemanager.md](./phcachingimagemanager.md) |
| PHAssetChangeRequest | Creates, deletes, or modifies assets inside a photo library change block | [phassetchangerequest.md](./phassetchangerequest.md) |
| PHPhotoLibraryChangeObserver | Protocol for receiving library-wide change notifications across all apps | [phphotolibrarychangeobserver.md](./phphotolibrarychangeobserver.md) |
| PHAuthorizationStatus | Enum of possible authorization states for photo library access | [phauthorizationstatus.md](./phauthorizationstatus.md) |
| PhotosPicker | SwiftUI view presenting the system photo picker (PhotosUI) | [photospicker.md](./photospicker.md) |
| PhotosPickerItem | Transferable placeholder for a PhotosPicker selection; used to load image/video data | [photospickeritem.md](./photospickeritem.md) |
| Background resource upload extension | App extension for system-managed background uploads; enabling and disabling it on `PHPhotoLibrary` | [background-resource-upload.md](./background-resource-upload.md) |
| PHAssetResourceUploadJob | Upload and download-only jobs and their change requests | [phassetresourceuploadjob.md](./phassetresourceuploadjob.md) |
