from datetime import datetime

extensions = ["palewire", "sphinx_multitoc_numbering", "myst_parser"]
templates_path = ["_templates"]
source_suffix = ".md"
master_doc = "index"

project = "First GitHub Scraper"
year = datetime.now().year
copyright = f"{year} palewire"

exclude_patterns = ["_build"]

html_theme = "palewire"
html_sidebars = {
    "**": [
        "about.html",
        "navigation.html",
    ]
}
html_baseurl = "https://palewi.re/docs/first-github-scraper/"
html_static_path = ["_static"]

pygments_style = "sphinx"

myst_heading_anchors = 2
