# cyrodracs_demo_docs

Documentation of the cyrodracs demo (backend `../cyrodracs_demo`, web app
`../cyrodracs_demo_frontend`, DBs `../cyrodracs_db`). The framework docs are
`../cyrodracs_docs`. This site is the template for an application's docs:
keep it small and hold only the demo's own facts.

- **One tool set:** this repo has no docs tools of its own. `docs/conf.py`
  loads the Sphinx extensions from `../cyrodracs_docs/docs/_ext`; `build.sh`
  (`setup|build|serve|check [--strict]|verified PAGE|clean`, serve port
  8002) uses `../cyrodracs_docs/.venv` and its PlantUML jar;
  `!include style.iuml` finds `../cyrodracs_docs/docs/diagrams/style.iuml`.
  Change tools there, never copy them here.
- **The rules of `../cyrodracs_docs/CLAUDE.md` for guide pages apply:**
  current state only, source is the code, no spec IDs (linking a spec file
  of the framework, `` `testing.md` ``, is fine), `covers:` / `verified:`
  front matter on every page but the start page.
- **What goes here:** the demo's model, data and tools, how to run it, its
  tests, its known limits. **What does not:** the framework's concepts and
  guides (framework docs; they may use the demo as their example) and
  framework-side facts such as the gate steps (framework page "The demo
  app"). The demo has no specs; its open points are in the framework's spec
  `frameworkSeparation.md`.
- The class diagram `docs/diagrams/demo-model.puml` (package `demo.model`,
  shown on `model.md`) is updated with the model; `limits.md` with the
  limits page of the dump.
- **Done rule:** when the demo's code changes, `./build.sh check` lists the
  STALE pages; re-read the changed code, update the page, then
  `./build.sh verified <page>`.
- `./build.sh build` and `./build.sh check --strict` must pass.
- Commit and push only when the user says so.

Workspace overview: `../CLAUDE.md`.
