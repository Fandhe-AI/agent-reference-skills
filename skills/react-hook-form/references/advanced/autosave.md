# Autosave

Advanced Usage: https://react-hook-form.com/advanced-usage/autosave

## Signature / Usage

Some forms save as the user works, instead of waiting for a submit button: a settings page, a document editor, or a long application form. There are two common designs:

| Design                                  | Use                                                                                   |
| --------------------------------------- | ------------------------------------------------------------------------------------- |
| Save the whole form after a short pause | [`subscribe`](../api/useform-subscribe.md) with a debounce, as in the `useAutosave` hook  |
| Save each field when the user leaves it | The `onBlur` option of [`register`](../api/useform-register.md), as in the per-field save |

Both designs mark the saved values as the new baseline, so `formState.isDirty` tells you whether anything is still unsaved.

### Save the whole form after a pause

`subscribe` runs a callback when values change, without re-rendering the form. The hook below waits until the user pauses, saves, and handles a change made while a save is still in progress:

Adapted (not in the official docs): `delay` is kept in a ref so that changing it does not restart the effect while a request is in flight, a `disposed` flag stops a queued save from starting after unmount, and an `unsaved` status covers edits the server does not have yet.

```tsx
// use-autosave.ts
import { useEffect, useRef, useState } from "react"
import type { FieldValues, UseFormReturn } from "react-hook-form"

type AutosaveStatus = "idle" | "unsaved" | "saving" | "saved" | "error"

export function useAutosave<T extends FieldValues>(
  form: UseFormReturn<T>,
  save: (values: T) => Promise<void>,
  delay = 1000
): AutosaveStatus {
  const { subscribe, getValues, resetDefaultValues } = form
  const [status, setStatus] = useState<AutosaveStatus>("idle")

  // Use the latest save function and delay without restarting the subscription.
  const saveRef = useRef(save)
  const delayRef = useRef(delay)
  useEffect(() => {
    saveRef.current = save
    delayRef.current = delay
  })

  useEffect(() => {
    let timer: ReturnType<typeof setTimeout> | undefined
    let saving = false
    let changedWhileSaving = false
    let disposed = false

    const run = async () => {
      // One save at a time. Save again once the current save finishes.
      if (saving) {
        changedWhileSaving = true
        return
      }
      saving = true
      // A deep copy: getValues() shares nested objects with the form,
      // so later typing would change `sent` too.
      const sent = structuredClone(getValues())
      setStatus("saving")

      try {
        await saveRef.current(sent)
        // The sent values become the new defaults. Values typed during the
        // save differ from them, so they stay dirty and are saved next.
        resetDefaultValues(sent)
        const current = JSON.stringify(getValues())
        setStatus(current === JSON.stringify(sent) ? "saved" : "unsaved")
      } catch {
        // The form stays dirty, so the next change tries again.
        setStatus("error")
      } finally {
        saving = false
        if (changedWhileSaving && !disposed) {
          changedWhileSaving = false
          // This save sends the latest values, so drop the pending timer.
          clearTimeout(timer)
          void run()
        }
      }
    }

    const unsubscribe = subscribe({
      formState: { values: true, isDirty: true },
      callback: ({ isDirty }) => {
        clearTimeout(timer)
        // Updating the defaults after a save also runs this callback. Skip it
        // when nothing is left to save.
        if (isDirty) {
          setStatus("unsaved")
          timer = setTimeout(run, delayRef.current)
        } else if (!saving) {
          // The user changed the values back before they were sent.
          setStatus((status) => (status === "unsaved" ? "saved" : status))
        }
      },
    })

    return () => {
      disposed = true
      clearTimeout(timer)
      unsubscribe()
    }
  }, [subscribe, getValues, resetDefaultValues])

  return status
}
```

Use it in any form, and show the status so the user knows their work is safe:

Adapted (not in the official docs): the form also shows the `unsaved` status that the adapted hook returns.

```tsx
import { useForm } from "react-hook-form"
import { useAutosave } from "./use-autosave"

type Settings = { displayName: string; bio: string }

async function saveSettings(values: Settings) {
  const response = await fetch("/api/settings", {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(values),
  })
  if (!response.ok) throw new Error("Request failed")
}

export function SettingsForm({ settings }: { settings: Settings }) {
  const form = useForm<Settings>({ defaultValues: settings })
  const status = useAutosave(form, saveSettings)

  return (
    <form noValidate onSubmit={(event) => event.preventDefault()}>
      <label htmlFor="displayName">Display name</label>
      <input id="displayName" {...form.register("displayName")} />

      <label htmlFor="bio">Bio</label>
      <textarea id="bio" {...form.register("bio")} />

      <p aria-live="polite">
        {status === "unsaved" && "Unsaved changes."}
        {status === "saving" && "Saving…"}
        {status === "saved" && "All changes saved."}
        {status === "error" && "We couldn't save your changes."}
      </p>
    </form>
  )
}
```

How it fits together:

- **Debounce.** Each change restarts the timer, so typing a word sends one request, not one per key.
- **A change during a save.** If the timer fires while a request is in flight, the hook waits for it and saves again. Requests never overlap, so an older request can't finish after a newer one and overwrite it on the server.
- **Edits made during a save.** [`resetDefaultValues(sent)`](../api/useform-resetdefaultvalues.md) makes the values that were sent the new defaults, without changing what is on screen. Anything the user typed after the request started differs from the new defaults, so it stays dirty and is saved next. Calling `reset(serverResponse)` instead would replace those newer edits. `sent` is a deep copy because `getValues()` shares nested objects with the form.
- **Errors and touched fields.** `resetDefaultValues` only changes the defaults and the dirty state. Validation errors, touched fields, and the submit state are kept.
- **Leaving the page.** Changes from the last `delay` milliseconds are not saved if the component unmounts first, and neither is a change still waiting for the current save to finish. Keep the delay short, or [warn before the page unloads](./editing-saved-data.md) while the form is dirty.
- **Validation.** The hook saves drafts whether or not they are valid. To save only valid values, skip the save when `await form.trigger()` returns `false`. Note that `trigger` also shows the errors.

To save only the fields that changed, add `dirtyFields: true` to the subscription and build the request body in `run` with the `getDirtyValues` helper from [Editing saved data](./editing-saved-data.md), for example `getDirtyValues(form.formState.dirtyFields, sent)`. Keep passing the full `sent` object to `resetDefaultValues`.

### Save each field when it loses focus

When each field is independent, save it on its own as the user leaves it. `register` accepts an `onBlur` callback, which runs when the field loses focus. Validate the field with [`trigger`](../api/useform-trigger.md) before saving it:

Adapted (not in the official docs): saves for one field are queued so that requests do not overlap, and the saved values are kept in a ref so that one save does not restore another field's old default.

```tsx
import { useRef } from "react"
import { useForm } from "react-hook-form"

type Profile = { name: string; email: string }
type FieldName = keyof Profile

export function ProfileFields({
  profile,
  saveField,
}: {
  profile: Profile
  saveField: (name: FieldName, value: string) => Promise<void>
}) {
  const {
    register,
    trigger,
    getValues,
    resetDefaultValues,
    setError,
    formState,
  } = useForm<Profile>({ mode: "onBlur", defaultValues: profile })
  // Subscribe to errors and dirtyFields.
  const { errors, dirtyFields } = formState

  // The values the server has, and the last queued save of each field.
  const saved = useRef(profile)
  const queue = useRef<Partial<Record<FieldName, Promise<void>>>>({})

  const save = async (name: FieldName) => {
    if (!(await trigger(name))) return

    const value = getValues(name)
    if (value === saved.current[name]) return
    try {
      await saveField(name, value)
      // The saved value becomes the field's default. If the user typed in
      // the field again during the save, that newer text stays dirty.
      saved.current = { ...saved.current, [name]: value }
      resetDefaultValues(saved.current)
    } catch {
      setError(name, { type: "server", message: "We couldn't save this." })
    }
  }

  const saveOnBlur = (name: FieldName) => () => {
    // Start after the field's previous save, then read the latest value.
    queue.current[name] = (queue.current[name] ?? Promise.resolve()).then(() =>
      save(name)
    )
  }

  return (
    <form noValidate onSubmit={(event) => event.preventDefault()}>
      <label htmlFor="name">Name</label>
      <input
        id="name"
        {...register("name", {
          required: "Enter your name.",
          onBlur: saveOnBlur("name"),
        })}
      />
      {errors.name && <p role="alert">{errors.name.message}</p>}

      <label htmlFor="email">Email</label>
      <input
        id="email"
        type="email"
        {...register("email", {
          pattern: { value: /\S+@\S+/, message: "Enter a valid email." },
          onBlur: saveOnBlur("email"),
        })}
      />
      {errors.email && <p role="alert">{errors.email.message}</p>}
      {Object.keys(dirtyFields).length > 0 && <p>Unsaved changes</p>}
    </form>
  )
}
```

A field that was not changed, or that fails validation, is not saved. If the user edits a field again while it is being saved, the next save starts after the current one and sends the value the field has then.

### Keep a draft in the browser

To protect work against a closed tab without a server request, save the values to `localStorage` and restore them as the default values. Use the same hook with a different save function. The draft then becomes the baseline: `isDirty` means "differs from the saved draft", and `reset()` returns to the draft, not to the server's data.

Adapted (not in the official docs): the submitted values are remembered, so a save that was still waiting when the form was submitted does not write the draft again, and a draft edited during the submission is kept.

```tsx
const DRAFT_KEY = "application-draft"

function readDraft(): Application {
  const saved = localStorage.getItem(DRAFT_KEY)
  return saved ? JSON.parse(saved) : emptyApplication
}

// Read the draft once, on the first render.
const [draft] = useState(readDraft)
const form = useForm<Application>({ defaultValues: draft })
const submitted = useRef("")
useAutosave(
  form,
  async (values) => {
    const json = JSON.stringify(values)
    // These values are already submitted, so there is no draft to keep.
    if (json === submitted.current) localStorage.removeItem(DRAFT_KEY)
    else localStorage.setItem(DRAFT_KEY, json)
  },
  500
)

const onSubmit = async (values: Application) => {
  await submitApplication(values)
  submitted.current = JSON.stringify(values)
  // Keep the draft if the form changed while it was being submitted.
  if (JSON.stringify(form.getValues()) === submitted.current) {
    localStorage.removeItem(DRAFT_KEY)
  }
}
```

`localStorage` only exists in the browser. With server rendering, read the draft in an effect and load it with [`reset`](../api/useform-reset.md). Store only values that can be turned into JSON. A `File` or a `Date`, for example, does not survive the round trip unchanged. To warn about unsaved changes before the page unloads, see [Editing saved data](./editing-saved-data.md).

## Notes

- Source: https://react-hook-form.com/advanced-usage/autosave (documentation master 13edd13, fetched 2026-12-26)
- Adapted from the official examples: `useAutosave` does not start a queued save after cleanup, and the per-field example queues saves for each field and builds the new defaults from a ref. The hook also reads `delay` from a ref, reports an `unsaved` status, and drops the pending timer when it saves again right after a request so that the same values are not sent twice. The browser draft example does not write back values that are already submitted.

## Related

- [useform-subscribe](../api/useform-subscribe.md)
- [useform-resetdefaultvalues](../api/useform-resetdefaultvalues.md)
- [editing-saved-data](./editing-saved-data.md)
