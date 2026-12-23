# cyrodracs_demo_docs

Documentation of the cyrodracs demo, the small contact book on the
framework [cyrodracs](https://github.com/nidwe72/cyrodracs): what the demo
is, its model, its database dump, how to run it, its tests and its known
limits. Sphinx + MyST (Markdown) + Furo, built locally only.

It is also the template for an application's docs: a site with only the
application's own facts, on the shared docs tools of the framework. The
framework, its concepts and its guides are documented in the sibling repo
[cyrodracs_docs](https://github.com/nidwe72/cyrodracs_docs). This site has
no tools of its own: `docs/conf.py` loads the Sphinx extensions from
`../cyrodracs_docs/docs/_ext`, `build.sh` uses that repo's `.venv` and
PlantUML jar, and diagrams include its `style.iuml`. It does not build
without it.

## Usage

```bash
./build.sh setup   # once: sets up the tools in ../cyrodracs_docs
./build.sh build   # strict HTML build -> docs/_build/html/index.html
./build.sh serve   # live reload on http://127.0.0.1:8002 (framework site 8000, photracs docs 8001)
./build.sh check   # spec references resolve, and the pages match the code
                   # (drift check, --strict: STALE fails)
./build.sh verified running   # after re-reading a page against the code
./build.sh clean
```

The workspace (the folder holding all repos and `cyrodracs_db/`) is found as
in every script of the project: `$CYRODRACS_WORKSPACE`, else the first folder
above this one that holds `cyrodracs_db/`.

## Layout

| Path | Content |
|---|---|
| `docs/index.md` | Start page: what the demo is, its repositories |
| `docs/running.md` | The dev app, framework version and private switches, build and test commands |
| `docs/model.md` | The entities of `demo.model` and their class diagram |
| `docs/data.md` | The dump `db/demo.sql` and `db/demo-db.sh` |
| `docs/tests.md` | The demo's own tests, the framework's tests in the demo, the browser tests |
| `docs/limits.md` | The known gaps (the demo's limits page) |
| `docs/diagrams/demo-model.puml` | Class diagram of `demo.model` (`style.iuml` comes from the sibling) |
| `docs/conf.py` | Sphinx configuration on the sibling's extensions |

## Related repositories

`cyrodracs_demo` (backend, tests, browser tests), `cyrodracs_demo_frontend`
(web app), and the framework: `cyrodracs`, `cyrodracs_frontend`,
`cyrodracs_docs`.

## History

New repository of playground phase DF2 (2026-12-23, decision QD = D); no
imported history. Its pages were moved here from the framework's guide page
`dev/demo-app.md` in `cyrodracs_docs` (earlier history there:
`git -C ../cyrodracs_docs log -- docs/dev/demo-app.md`), which now only
points here.
