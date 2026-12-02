# Lambda MicroVMs API (lambda-microvms)

| Name | Description | Path |
|---|---|---|
| `CreateMicrovmAuthToken` | Creates an authentication token for accessing a running MicroVM. | [operations-1.md](operations-1.md#createmicrovmauthtoken) |
| `CreateMicrovmImage` | Creates a MicroVM image from the specified code artifact and base image. | [operations-1.md](operations-1.md#createmicrovmimage) |
| `CreateMicrovmShellAuthToken` | Creates a shell authentication token for interactive shell access to a running MicroVM. | [operations-1.md](operations-1.md#createmicrovmshellauthtoken) |
| `DeleteMicrovmImage` | Deletes a MicroVM image. | [operations-1.md](operations-1.md#deletemicrovmimage) |
| `DeleteMicrovmImageVersion` | Deletes a specific version of a MicroVM image. | [operations-1.md](operations-1.md#deletemicrovmimageversion) |
| `GetMicrovm` | Retrieves the details of a specific MicroVM, including its state, endpoint, image information, and configuration. | [operations-1.md](operations-1.md#getmicrovm) |
| `GetMicrovmImage` | Retrieves the details of a MicroVM image, including its state, versions, and configuration. | [operations-1.md](operations-1.md#getmicrovmimage) |
| `GetMicrovmImageBuild` | Retrieves the details of a specific MicroVM image build, including its state, target architecture, and snapshot ... | [operations-1.md](operations-1.md#getmicrovmimagebuild) |
| `GetMicrovmImageVersion` | Retrieves the details of a specific version of a MicroVM image, including its configuration, state, and build ... | [operations-1.md](operations-1.md#getmicrovmimageversion) |
| `ListManagedMicrovmImageVersions` | Lists versions of a managed MicroVM image. | [operations-1.md](operations-1.md#listmanagedmicrovmimageversions) |
| `ListManagedMicrovmImages` | Lists AWS managed MicroVM images available for use as base images. | [operations-1.md](operations-1.md#listmanagedmicrovmimages) |
| `ListMicrovmImageBuilds` | Lists builds for a MicroVM image version with optional filtering by architecture and chipset. | [operations-1.md](operations-1.md#listmicrovmimagebuilds) |
| `ListMicrovmImageVersions` | Lists versions of a MicroVM image. | [operations-1.md](operations-1.md#listmicrovmimageversions) |
| `ListMicrovmImages` | Lists MicroVM images in the account with optional name filtering. | [operations-1.md](operations-1.md#listmicrovmimages) |
| `ListMicrovms` | Lists MicroVMs in the account with optional filtering by image and version. | [operations-1.md](operations-1.md#listmicrovms) |
| `ListTags` | Lists the tags associated with a Lambda MicroVM resource. | [operations-1.md](operations-1.md#listtags) |
| `ResumeMicrovm` | Resumes a suspended MicroVM, restoring it to RUNNING state with all state intact. | [operations-1.md](operations-1.md#resumemicrovm) |
| `RunMicrovm` | Runs a new MicroVM from the specified image. | [operations-1.md](operations-1.md#runmicrovm) |
| `SuspendMicrovm` | Suspends a running MicroVM, preserving its full memory and disk state. | [operations-1.md](operations-1.md#suspendmicrovm) |
| `TagResource` | Adds tags to a Lambda MicroVM resource. | [operations-1.md](operations-1.md#tagresource) |
| `TerminateMicrovm` | Terminates a MicroVM. | [operations-1.md](operations-1.md#terminatemicrovm) |
| `UntagResource` | Removes tags from a Lambda MicroVM resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateMicrovmImage` | Updates the configuration of a MicroVM image and triggers a new version build. | [operations-1.md](operations-1.md#updatemicrovmimage) |
| `UpdateMicrovmImageVersion` | Updates the status of a specific MicroVM image version. | [operations-1.md](operations-1.md#updatemicrovmimageversion) |
| Data types | Structures, unions, enums and errors referenced by the operations of `lambda-microvms`. | [shapes-1.md](shapes-1.md) |
