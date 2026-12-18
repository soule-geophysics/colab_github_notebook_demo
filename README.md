*AI-generated draft (Claude, Anthropic) — for review. All parameters and figures are derived from version-controlled scripts and data.*

# Colab notebook hosting demo

One example notebook that shows how a course notebook can be stored on GitHub and run in Google Colab.

- `notebooks/colab_github_demo.ipynb` covers the Colab link, posting the notebook and its assignment on Brightspace, the student save and submit steps, installing a package with `%pip install`, reading a data file from this repository, and reading data from the USGS earthquake catalog.
- `notebooks/homework_template.ipynb` is a blank homework notebook: header, setup, data loading with an upload fallback, a worked example part, a self-check cell, answer cells, a reflection with the AI-use sentence, and submission steps.
- `data/pendulum_synthetic.csv` is a small synthetic dataset. Its provenance note is next to it. `data/provenance_note_template.md` is a blank provenance note.
- `brightspace/` holds markdown templates to edit and post on Brightspace: a Start Here page, a Working in Colab page, a course schedule, a week page, an assignment page, and a datasets page. Its README explains how the pages become HTML and which HTML rules Brightspace needs. Section 2 of the notebook explains the setup.
- `scripts/` holds the scripts that build the dataset and the notebook, and `md_to_brightspace_html.py`. That script converts a markdown page to HTML for Brightspace.

This repository was developed using Anthropic tools. The notebook, scripts, and text were drafted with Claude (Anthropic). AI-drafted text carries the label above and, in the notebook, the Courier New typeface. Section 6 of the notebook describes this practice.

Each dataset has a provenance note in `data/`, including the USGS catalog data the notebook reads from USGS. Section 7 of the notebook describes how datasets are cited.

To reuse it, copy the repository, put your notebooks in `notebooks/` and your small data files in `data/`, and post each notebook's Colab link on Brightspace.

## License

Text, data, and figures in this repository are licensed CC BY 4.0 (see `LICENSE`). The code, including the code in the notebook, is licensed under the MIT License (see `LICENSE-CODE`).
