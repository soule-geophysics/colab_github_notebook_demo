*AI-generated draft (Claude, Anthropic) — for review. Adapted from the GEOL 333/714 Datasets page (Queens College, Fall 2026).*

<!--
HOW TO USE THIS TEMPLATE
One page in a Resources module listing every dataset the course uses. Add a row per dataset.
Each citation should match the dataset's provenance note in data/.
Delete this comment and the label line above once the text is yours.
Convert and paste: `uv run --with markdown python scripts/md_to_brightspace_html.py brightspace/datasets_page_template.md`.
-->

# Datasets

Each homework notebook loads its data automatically from a web address. You do not need to download anything unless the automatic load fails. The links below are the same files, for the upload fallback described on the Working in Colab page.

| Dataset | Used in | Description | Source and citation |
|---|---|---|---|
| [{{data.csv}}](https://raw.githubusercontent.com/{{OWNER}}/{{REPO}}/main/data/{{data.csv}}) | {{HW1}} | {{What the data are, in one line}} | {{Citation, with DOI}}. {{License}}. |
| [pendulum_synthetic.csv](https://raw.githubusercontent.com/soule-geophysics/colab_github_notebook_demo/main/data/pendulum_synthetic.csv) | Demo notebook | Synthetic pendulum timings, five lengths, five trials each | Synthetic, generated for this repository. CC BY 4.0. |
| USGS earthquake catalog (read from USGS, not stored) | Demo notebook | Magnitude 5 and larger earthquakes, January 2025 | U.S. Geological Survey (2017), ANSS Comprehensive Catalog, [doi:10.5066/F7MS3QZH](https://doi.org/10.5066/F7MS3QZH). Public domain. |

Each dataset also has a provenance note in the course repository, with the source, license, retrieval date, and any edits: [data folder](https://github.com/{{OWNER}}/{{REPO}}/tree/main/data).
