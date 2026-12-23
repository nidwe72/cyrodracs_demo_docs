"""Sphinx configuration for the documentation of the cyrodracs demo.

The template for an application's docs (playground phase DF2, decision QD = D):
the extensions, the static files, the PlantUML jar and the diagram style come
from the sibling repo cyrodracs_docs, the shared docs tools; this site has
none of its own. The workspace is found
as everywhere else ($CYRODRACS_WORKSPACE, else the first folder above this
one holding cyrodracs_db/; cyrodracs_docs dev/howtos.md, "Find the workspace
from a script or test").
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _workspace() -> Path:
    env = os.environ.get("CYRODRACS_WORKSPACE")
    if env:
        if not Path(env).is_dir():
            sys.exit(f"conf.py: CYRODRACS_WORKSPACE={env} is not a folder")
        return Path(env).resolve()
    for d in HERE.parents:
        if (d / "cyrodracs_db").is_dir():
            return d
    sys.exit("conf.py: workspace not found (no cyrodracs_db/ above this folder; set CYRODRACS_WORKSPACE)")


TOOLS = _workspace() / "cyrodracs_docs"  # the framework docs repo: the shared docs tools
if not (TOOLS / "docs" / "_ext" / "specids.py").is_file():
    sys.exit(f"conf.py: the docs tools are missing: {TOOLS}/docs/_ext (clone cyrodracs_docs next to cyrodracs_demo_docs)")
sys.path.insert(0, str(TOOLS / "docs" / "_ext"))

project = "cyrodracs demo"
author = "cyrodracs"
language = "en"

extensions = [
    "myst_parser",
    "sphinxcontrib.plantuml",
    # from cyrodracs_docs/docs/_ext (see there); only what an app's guide
    # pages need: the demo has no specs of its own
    "specrefs",  # spec file references link to the framework site; no spec IDs in guides
    "guidemeta",  # covers/verified front matter of guide pages
]

source_suffix = {".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "diagrams/*.iuml"]

# --- MyST (as in cyrodracs_docs) ----------------------------------------------
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "attrs_inline",
]
myst_heading_anchors = 4
highlight_language = "text"
suppress_warnings = ["misc.highlighting_failure"]

# --- PlantUML: the sibling's jar; !include style.iuml finds the sibling's style
plantuml = (f"java -Djava.awt.headless=true "
            f"-Dplantuml.include.path={TOOLS / 'docs' / 'diagrams'} "
            f"-jar {TOOLS / 'tools' / 'plantuml.jar'}")
plantuml_output_format = "svg_img"

# --- HTML / Furo: static files (diagram zoom) from the sibling ------
html_theme = "furo"
html_title = "cyrodracs demo docs"
html_static_path = [str(TOOLS / "docs" / "_static")]
html_js_files = ["diagram-zoom.js"]
html_css_files = ["diagram-zoom.css"]


# The framework's docs site: a spec file named on a page (`testing.md`)
# resolves against its specs and links to its built HTML (or to its serve URL
# under ./build.sh serve). The demo has no specs of its own.
specrefs_sibling = {
    "name": "cyrodracs_docs",
    "title": "cyrodracs docs",
    "label": "Framework specs",
    "root": str(TOOLS),
    "serve_url": "http://127.0.0.1:8000",  # cyrodracs_docs/build.sh serve
    "index": "specs/specifications.html",
}
