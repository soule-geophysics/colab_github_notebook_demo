*AI-generated draft (Claude, Anthropic) — for review. All parameters and figures are derived from version-controlled scripts and data.*

# Colab notebook hosting demo

An example of how a course notebook can be stored on GitHub, run in Google Colab, and posted on Brightspace, with templates to copy.

## Ethical standards

This repository follows these standards. Each one is described in more detail where it applies.

- **Student privacy.** No student data of any kind is stored here: no names, IDs, submissions, or grades. Student work goes only to Brightspace. Colab runs under Google's terms, not a college agreement, so check the campus policy before requiring it, and offer a route for students who do not use a Google account. Answer keys and rubrics with answers stay out of public repositories, including their history. See notebook section 2 and `brightspace/working_in_colab_page_template.md`.
- **Safe use of shared code.** Students run a notebook despite Colab's warning only when it comes from the course's own Brightspace link, and they do not grant Drive or account access without a stated reason. See notebook section 2.
- **AI disclosure.** Every block of AI-drafted text starts with an AI disclosure label and is set in Courier New in the notebooks. Students state their own AI use. See notebook section 6.
- **Data citation and provenance.** Every dataset, including data read from an outside service, has a provenance note with its source, license, citation, retrieval date, and edits. Software is cited too. See notebook section 7 and `data/`.
- **Accessibility.** Figures have text descriptions, colors come from colorblind-safe scales, headings go in order, table headers are marked for screen readers, and link text names its destination. See `brightspace/README.md`.
- **Reproducibility.** The synthetic data, both notebooks, and the HTML conversion are built by scripts in `scripts/`, with tests in `tests/`. Package versions installed in notebooks are fixed.
- **Open licensing.** Text and data are CC BY 4.0, and code is MIT (see License below). Third-party data and software keep their own licenses, named in their citations.

To report a problem with any of these, open an issue on this repository.

## Contents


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
