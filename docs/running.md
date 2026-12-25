---
covers:
  cyrodracs_demo:
    - pom.xml
    - dev-app.sh
    - tools/ensure-framework.sh
    - src/main/java/demo/DemoApplication.java
    - src/main/resources/application.properties
  cyrodracs_demo_frontend:
    - pubspec.yaml
    - lib/main.dart
    - tools/prepare-build.sh
    - tools/update-lock.sh
    - start-frontend.sh
verified:
  cyrodracs_demo: 83b4efd
  cyrodracs_demo_frontend: 818860b
---

# Running the demo

## The dev app

```bash
cyrodracs_demo/dev-app.sh start    # backend on 8091, web app on http://localhost:8384
cyrodracs_demo/dev-app.sh status   # what listens on 8091 / 8384
cyrodracs_demo/dev-app.sh stop     # stop both
cyrodracs_demo/dev-app.sh reset    # build the dev database again from the dump
cyrodracs_demo/dev-app.sh dump     # write the dump back from the dev database
```

The demo runs next to photracs' dev app (8090 / 8383) and never touches
those ports. `start` builds the dev database `cyrodracs_db/demo.db` from
the dump when it is missing, runs `tools/ensure-framework.sh`, builds the
backend jar and the web app only when their code (for the backend also
the installed framework jar) changed, runs the backend
from its own copy `cyrodracs_demo/.cache/dev-backend.jar` (so builds and
tests never touch the running jar) and serves the web app, built on the
library's working copy. The backend's log is `cyrodracs_demo/backend.log`.

The backend's settings are in
`cyrodracs_demo/src/main/resources/application.properties`: port 8091, the
name `cyrodracs demo`, the model package `demo.model`, the dev database
`cyrodracs_db/demo.db` and its own bootstrap file
`cyrodracs_db/demoBootstrap.db` (never photracs' bootstrap file: the
bootstrap file, once created, decides which database the backend opens).

For hot reload, `cyrodracs_demo_frontend/start-frontend.sh` opens Chrome
and talks to the backend on 8091.

## Framework version and the private switches

The demo finds the framework exactly as photracs does (framework docs,
Developer Guide, "Framework vs. application", "Repos, versions and
releases"). Committed is a **release**: `pom.xml` names
`com.github.nidwe72.cyrodracs:cyrodracs:vX.Y.Z` and, for its tests,
`cyrodracs-test-support` from JitPack; `pubspec.yaml` names the library tag
`vX.Y.Z`, with a committed `pubspec.lock`. So a clone of the demo alone
builds (`./mvnw package -DskipTests`).

For local work, git-ignored private switches point the builds at the
workspace:

- `cyrodracs_demo/tools/ensure-framework.sh` installs the framework from
  `../cyrodracs` when it changed and writes `cyrodracs_demo/.mvn/maven.config`
  and the browser tests' `ui-tests/.mvn/maven.config`;
- `cyrodracs_demo_frontend/tools/prepare-build.sh` writes
  `pubspec_overrides.yaml` (path `../cyrodracs_frontend`), and
  `prepare-build.sh --restore` puts the committed lock back.

After moving the web app to a new library tag, `tools/update-lock.sh` makes
the lock against that tag offline. Both sides always name the same version;
the framework gate checks that. Never commit the switches.

## Build and test

```bash
cyrodracs_demo/tools/ensure-framework.sh && (cd cyrodracs_demo && ./mvnw test)
cyrodracs_demo/ui-tests/run.sh             # the browser tests, see "Tests"
cyrodracs_demo_docs/build.sh build         # this site
```

The tests and their databases are described on {doc}`tests` and
{doc}`data`.

## This site

```bash
./build.sh setup              # once: sets up the shared tools in ../cyrodracs_docs
./build.sh build              # strict HTML build -> docs/_build/html/index.html
./build.sh serve              # live reload on http://127.0.0.1:8002
./build.sh check [--strict]   # spec references and the pages against the code
./build.sh verified <page>    # after re-reading a page against the code
```

The framework site serves on 8000 and photracs' docs on 8001.
