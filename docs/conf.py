"""Configuration file for the Sphinx documentation builder."""

from datetime import datetime
from typing import Any

project = "First Automated Chart"
year = datetime.now().year
copyright = f"{year} palewire"
author = "palewire"

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "palewire"
pygments_style = "sphinx"

html_sidebars: dict[Any, Any] = {}
html_theme_options: dict[Any, Any] = {
    "canonical_url": "https://palewi.re/docs/first-automated-chart/",
    "nosidebar": True,
}

autodoc_member_order = "bysource"
autodoc_default_options = {
    "members": True,
    "member-order": "bysource",
    "special-members": "__init__",
    "undoc-members": True,
    "show-inheritance": True,
}

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinxcontrib.mermaid",
]

# Turn headings into link targets so the table of contents links work.
myst_heading_anchors = 2

# Three links in the tutorial text point at missing targets (the contents list
# for "Get started with a Jupyter notebook" and "Create a scheduled chart", and
# a doubled parenthesis around the JupyterLab Desktop link). The tutorial text
# is left as written, so the warning is silenced until those links are fixed.
suppress_warnings = ["myst.xref_missing"]
