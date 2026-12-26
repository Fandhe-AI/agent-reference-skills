# AIDL (Android Interface Definition Language)

An IDL for defining a programming interface that both a service and its clients agree on for IPC, letting clients from other applications bind to and multithread against a service.

## Signature / Usage

```aidl
// IRemoteService.aidl
package com.example.android;

interface IRemoteService {
    int getPid();
    void basicTypes(int anInt, long aLong, boolean aBoolean, float aFloat,
            double aDouble, String aString);
}
```

```kotlin
// Implement the generated Stub and expose it from onBind()
class RemoteService : Service() {
    private val binder = object : IRemoteService.Stub() {
        override fun getPid(): Int = Process.myPid()
        override fun basicTypes(
            anInt: Int, aLong: Long, aBoolean: Boolean,
            aFloat: Float, aDouble: Double, aString: String,
        ) { /* ... */ }
    }

    override fun onBind(intent: Intent): IBinder = binder
}
```

Client that binds to the service, calls it off the main thread, and unbinds:

```kotlin
class BindingActivity : ComponentActivity() {

    private var remoteService: IRemoteService? = null
    private var shouldUnbind = false
    private var serviceCallJob: Job? = null

    private val connection = object : ServiceConnection {
        override fun onServiceConnected(className: ComponentName, service: IBinder) {
            // Cast the IBinder to the generated AIDL interface.
            remoteService = IRemoteService.Stub.asInterface(service)
            callRemoteService()
        }

        override fun onServiceDisconnected(className: ComponentName) {
            // Called when the connection with the service disconnects unexpectedly.
            serviceCallJob?.cancel()
            remoteService = null
        }
    }

    override fun onStart() {
        super.onStart()
        val intent = Intent(this, RemoteService::class.java)
        // Always call unbindService() after bindService(), even if bindService() returns false
        // or throws SecurityException.
        shouldUnbind = true
        try {
            if (!bindService(intent, connection, Context.BIND_AUTO_CREATE)) {
                Log.w(TAG, "Failed to bind to RemoteService")
            }
        } catch (e: SecurityException) {
            Log.e(TAG, "Permission denied while binding to service", e)
        }
    }

    override fun onStop() {
        super.onStop()
        serviceCallJob?.cancel()
        if (shouldUnbind) {
            try {
                unbindService(connection)
            } catch (e: IllegalArgumentException) {
                Log.w(TAG, "Service connection was not registered", e)
            }
            shouldUnbind = false
            remoteService = null
        }
    }

    private fun callRemoteService() {
        val service = remoteService ?: return
        serviceCallJob?.cancel()
        serviceCallJob = lifecycleScope.launch(Dispatchers.IO) {
            try {
                val pid = service.pid
                Log.d(TAG, "Remote service PID: $pid")
            } catch (e: DeadObjectException) {
                // Thrown when the remote process terminated or the connection broke.
                Log.e(TAG, "Service connection broke", e)
            } catch (e: RemoteException) {
                Log.e(TAG, "Remote call failed", e)
            } catch (e: SecurityException) {
                // Thrown when the client and service have conflicting AIDL definitions.
                Log.e(TAG, "Conflicting AIDL definitions or missing permission", e)
            }
        }
    }

    private companion object {
        const val TAG = "BindingActivity"
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Supported primitives | `int`, `long`, `char`, `boolean`, `float`, `double` | — | `short` is not supported. |
| Supported collections | `List`, `Map`, `String`, `CharSequence`, arrays | — | `List`/`Map` elements must themselves be supported types; a `List` is received as `ArrayList`, a `Map` as `HashMap`; parameterized generics like `Map<String,Integer>` are not supported. |
| Directional tags | `in`, `out`, `inout` | `in` | Required on non-primitive parameters; primitives/`String`/`IBinder`/AIDL interfaces default to `in` only. |
| `oneway` | keyword | — | Marks a method as non-blocking for remote callers; local calls remain synchronous. |
| `YourInterface.Stub` | generated class | — | Base class to implement on the service side. |
| `YourInterface.Stub.asInterface(IBinder)` | generated static method | — | Converts a raw `IBinder` into the typed interface on the client side. |

## Notes

- Use AIDL only if you need cross-application IPC **and** true multithreaded handling of concurrent calls; otherwise prefer a plain [Bound service](./bound-service.md) `Binder` (same process) or [Messenger](./messenger.md) (cross-process, single-threaded queue).
- Local-process calls execute on the caller's thread; remote-process calls are dispatched from a thread pool and must be implemented thread-safe. Calls from the same remote object arrive in order.
- Parcelable objects can be declared directly in `.aidl` files (API 29+) or implemented manually via `Parcel`/`Parcelable.Creator`.
- After first release, an AIDL interface must remain backward compatible — clients copy the `.aidl` file, and breaking changes break other apps.
- IPC calls are synchronous by default; if the service can take more than a few milliseconds, call it from a separate thread, not the activity's main thread.
- Always call `unbindService()` after `bindService()`, even if `bindService()` returns `false` or throws `SecurityException`.
- Trap `DeadObjectException` (connection broken) and `SecurityException` (mismatched interface definitions) on remote calls.
- Save the `.aidl` file under `src/main/aidl/` in a subdirectory matching its package name (e.g. `src/main/aidl/com/example/android/`). In Android Gradle plugin 8.0 and higher, set `aidl = true` in the module's `buildFeatures` block; the interface file is generated under `build/generated/`.
- For a `Bundle` argument containing parcelables, set its class loader (`Bundle.setClassLoader()`) before reading, then read with `BundleCompat.getParcelable(bundle, key, Class)`; otherwise a `ClassNotFoundException` occurs.
- Source: https://developer.android.com/develop/background-work/services/aidl (fetched 2026-12-26)

## Related

- [Bound service](./bound-service.md)
- [Messenger](./messenger.md)
