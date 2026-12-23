---
source: https://firebase.google.com/docs/crashlytics/debug-anr-errors
---

# Debug ANR errors

Meaning of the thread tags that Crashlytics adds to Application Not Responding (ANR) reports of Android apps.

## Signature / Usage

Example of an `IO Root blocking` main thread:

```text
Thread main(THREAD_STATE_TIMED_WAITING)
   sun.misc.Unsafe.park( Unsafe.java:0 )
   java.util.concurrent.locks.LockSupport.parkNanos( LockSupport.java:230 )
   android.database.sqlite.SQLiteConnectionPool.waitForConnection( SQLiteConnectionPool.java:756 )

   ...

   android.app.ActivityThread.main( ActivityThread.java:8192 )
```

## Options / Props

| Tag | Meaning | Recommendation |
| --- | --- | --- |
| `Triggered ANR` | Thread that was blocked too long; not necessarily the cause | Look at the other tagged threads |
| `Deadlocked` | Part of a deadlock that led to the ANR | Check the locks and resources that the threads hold |
| `IO Root blocking` | Slow I/O blocked the triggering thread | Move I/O off the main thread; find it with Strict Mode |
| `Root blocking` | Blocked the triggering thread | Move CPU-heavy work and I/O to background threads |
| `Unknown root cause` | The triggering thread was idle; the information is not sufficient | Look for places where the main thread can be busy for more than 5 seconds |
| `Waiting for binder call` | A binder call blocked the triggering thread | Treat binder calls like I/O: use a background thread or cache results |

## Notes

- An ANR occurs when the UI thread does not respond for more than 5 seconds.
- A thread with both `Root blocking` and `Triggered ANR` was not blocked by another thread.
- Crashlytics reports ANRs from devices with Android 11 or later.
- Source: https://firebase.google.com/docs/crashlytics/debug-anr-errors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Troubleshooting](./troubleshooting.md)
- [Alerts](./alerts.md)
