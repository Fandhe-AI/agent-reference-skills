---
source: https://docs.docker.com/reference/compose-file/profiles/
---

# Profiles

Profiles let you run only the parts of your Compose application that you need for a given environment or task, such as development, testing, or debugging. Add a `profiles` attribute to a service or job; it takes a list of profile names.

## Signature / Usage

```yaml
services:
  web:
    image: web_image

  test_lib:
    image: test_lib_image
    profiles:
      - test

  coverage_lib:
    image: coverage_lib_image
    depends_on:
      - test_lib
    profiles:
      - test

  debug_lib:
    image: debug_lib_image
    depends_on:
      - test_lib
    profiles:
      - debug
```

Outcomes for the example:

- No profile enabled: only `web`.
- `test` enabled: `test_lib`, `coverage_lib`, and `web` (always enabled).
- `debug` enabled: `web` and `debug_lib`, but not `test_lib` / `coverage_lib`; the model is invalid regarding the `depends_on` constraint of `debug_lib`.
- `debug` and `test` enabled: all four services.
- Explicitly running `test_lib`: `test_lib` and the `test` profile are active even if not enabled.
- Explicitly running `coverage_lib`: `coverage_lib` and profile `test` are active, and `test_lib` is pulled in by `depends_on`.
- Explicitly running `debug_lib`: the model is invalid, since `debug_lib` and `test_lib` have no common `profiles`.
- Explicitly running `debug_lib` with profile `test` enabled: profile `debug` is automatically enabled and `test_lib` is pulled in, starting both.

## Notes

- No `profiles` attribute: the service or job is always enabled. With `profiles`: it is enabled only when at least one of its profiles is active.
- Compose ignores a service or job whose profiles are all inactive. The exception is when you name it in a command, for example `docker compose run <name>`; then its profiles are activated.
- Profiles only affect services and jobs. All other top-level elements, such as networks, volumes, configs, and secrets, are always active.
- A service can only reference another service in an active profile. References made with `links`, `depends_on`, or `service:<name>` don't activate the profile of the service they point to, and Compose returns an error if that profile is inactive. A `depends_on` entry with `required: false` is ignored instead. With `extends`, the extending service inherits the `profiles` of the service it extends, so it is inactive when none of them is active.
- Jobs (experimental) support `profiles` with the same rules; see the Jobs top-level element page.
- Source: https://docs.docker.com/reference/compose-file/profiles/ (docker/docs @ ae91be2, retrieved 2026-12-10 JST). The page title changed from "Learn how to use profiles in Docker Compose" to "Profiles".
- Docker Compose (container orchestration), not Jetpack Compose: see android-compose-ui / android-compose-components / android-compose-graphics-animation.

## Related

- [Jobs top-level element](./jobs.md)
- [services: image / build / command / identity attributes](./services-image-command.md)
- [services: depends_on / healthcheck / restart / lifecycle hooks](./services-lifecycle.md)
