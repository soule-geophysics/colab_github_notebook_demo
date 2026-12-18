*AI-generated draft (Claude, Anthropic) — for review. All parameters and figures are derived from version-controlled scripts and data.*

# Colab notebook hosting demo

One example notebook that shows how a course notebook can be stored on GitHub and run in Google Colab.

- `notebooks/colab_github_demo.ipynb` covers the Colab link to post on Brightspace, the student save and submit steps, installing a package with `%pip install`, reading a data file from this repository, and reading data from the USGS earthquake catalog.
- `data/pendulum_synthetic.csv` is a small synthetic dataset. Its provenance note is next to it.
- `scripts/` holds the scripts that build the dataset and the notebook.

This repository was developed using Anthropic tools. The notebook, scripts, and text were drafted with Claude (Anthropic). AI-drafted text carries the label above and, in the notebook, the Courier New typeface. Section 5 of the notebook describes this practice.

Each dataset has a provenance note in `data/`, including the USGS catalog data the notebook reads from USGS. Section 6 of the notebook describes how datasets are cited.

To reuse it, copy the repository, put your notebooks in `notebooks/` and your small data files in `data/`, and post each notebook's Colab link on Brightspace.

## License

Text, data, and figures in this repository are licensed CC BY 4.0 (see `LICENSE`). The code, including the code in the notebook, is licensed under the MIT License (see `LICENSE-CODE`).
