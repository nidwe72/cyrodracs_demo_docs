# cyrodracs demo documentation

The **cyrodracs demo** is a small contact book built on the framework
cyrodracs: persons and organisations, their addresses and phone numbers,
countries, tags and employments, and the events that organisations hold
with the registrations of persons. Everybody knows this domain, so the demo
shows the framework's ideas without any special knowledge. It is the
framework's own application: the framework's Spring tests and its browser
tests run in it, and the framework gate runs it on every change.

The demo is also the **template for a new application**: a backend repo, a
thin web app, browser tests and this small docs site on the shared docs
tools, the same layout photracs has. This site holds only the demo's own
facts. The framework itself, its concepts and its Administrator and
Developer Guides are in the framework docs (`cyrodracs_docs`).

| Repository | What |
|---|---|
| `cyrodracs_demo` | the backend: a Maven project on the framework jar, boot class `demo.DemoApplication`, the entities in `demo.model`, the database dump `db/demo.sql` with `db/demo-db.sh`, `dev-app.sh`, its tests and the browser tests in `ui-tests/` |
| `cyrodracs_demo_frontend` | the thin Flutter web app: `lib/main.dart` calls `runCyrodracsApp(fallbackName: 'cyrodracs demo')`, everything else comes from the framework's library `cyrodracs_frontend` |
| `cyrodracs_demo_docs` | this documentation |

All repos sit next to each other in one workspace folder, with the
databases in `cyrodracs_db/`. Every script finds the workspace the same way:
`$CYRODRACS_WORKSPACE`, else the first folder above it that holds
`cyrodracs_db/`.

```{toctree}
:caption: Guide
:maxdepth: 2

running
model
data
tests
limits
```
