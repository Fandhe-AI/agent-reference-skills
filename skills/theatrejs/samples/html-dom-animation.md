# HTML DOM Animation

Animate HTML/SVG elements by connecting Theatre.js prop values to DOM style properties.

Adapted (not in the official docs): the browser-bundles version is updated from the pre-release pin in the official guide to 0.7.2.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <style>
    body { margin: 0; background: black; color: white; font-family: sans-serif; }
  </style>
</head>
<body>
  <h1 id="heading" style="text-align: center">Welcome</h1>
  <script type="module">
    import 'https://cdn.jsdelivr.net/npm/@theatre/browser-bundles@0.7.2/dist/core-and-studio.js'

    const { core, studio } = Theatre
    studio.initialize()

    const project = core.getProject('HTML Animation')
    const sheet = project.sheet('Sheet 1')

    const obj = sheet.object('Heading', {
      y: 0,
      opacity: core.types.number(1, { range: [0, 1] }),
    })

    const el = document.getElementById('heading')
    obj.onValuesChange(({ y, opacity }) => {
      el.style.transform = `translateY(${y}px)`
      el.style.opacity = opacity
    })

    // Play after export: replace core-and-studio.js with core-only.min.js
    // and pass { state: projectState } to getProject
    project.ready.then(() => {
      sheet.sequence.play({ iterationCount: Infinity, range: [0, 6] })
    })
  </script>
</body>
</html>
```

## Notes

- The `core-and-studio` CDN bundle includes both `@theatre/core` and `@theatre/studio`; swap it for `core-only.min.js` in production
- `onValuesChange` receives the current value of every prop whenever the values change, making direct DOM style mutation straightforward
- Any CSS-animatable property (transform, opacity, color, etc.) can be driven this way — no framework required
- `range` in `sequence.play` limits playback to a subsection of the timeline (in seconds)
- Adapted: the CDN URL pins the stable 0.7.2 release.
- Source: https://www.theatrejs.com/docs/latest/getting-started/with-html-svg (fetched 2026-12-24) and https://cdn.jsdelivr.net/npm/@theatre/browser-bundles@0.7.2/dist/core-and-studio.js
