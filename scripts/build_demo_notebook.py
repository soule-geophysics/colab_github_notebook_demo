"""Build notebooks/colab_github_demo.ipynb from the cell text below.

Set OWNER and REPO to the GitHub location before publishing; they fill the
Open-in-Colab link and the raw data URL.
"""

from pathlib import Path

import nbformat as nbf

OWNER = "soule-geophysics"
REPO = "colab_github_notebook_demo"
BRANCH = "main"
NB_PATH = "notebooks/colab_github_demo.ipynb"

COLAB_URL = (
    f"https://colab.research.google.com/github/{OWNER}/{REPO}/blob/{BRANCH}/{NB_PATH}"
)
RAW_CSV = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{BRANCH}/data/pendulum_synthetic.csv"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"

LABEL = (
    "*AI-generated draft (Claude, Anthropic) — for review. "
    "All parameters and figures are derived from version-controlled scripts and data.*"
)


def md(text: str) -> nbf.NotebookNode:
    """Markdown cell in Courier New, per the AI-text disclosure convention."""
    body = (
        f"<span style=\"font-family: 'Courier New', monospace;\">\n\n{text}\n\n</span>"
    )
    return nbf.v4.new_markdown_cell(body)


cells = [
    nbf.v4.new_markdown_cell(f"{LABEL}\n\n[![Open In Colab]({BADGE})]({COLAB_URL})"),
    md(
        "# Hosting a notebook on GitHub and running it in Colab\n\n"
        "This notebook shows five steps:\n\n"
        "1. Opening a notebook stored on GitHub in Google Colab.\n"
        "2. Posting the notebook and its assignment on Brightspace.\n"
        "3. Installing a Python package that Colab does not include.\n"
        "4. Loading a data file stored in the same GitHub repository.\n"
        "5. Loading data directly from a public data repository (the USGS earthquake catalog).\n\n"
        "The last two sections describe how AI-drafted text is labeled and how datasets are cited.\n\n"
        "Students need a free Google account and a web browser. Nothing is installed on their computers."
    ),
    md(
        "## 1. Opening a GitHub notebook in Colab\n\n"
        "Colab opens any notebook in a public GitHub repository from a URL with this pattern:\n\n"
        "```\nhttps://colab.research.google.com/github/<owner>/<repo>/blob/<branch>/<path to notebook>\n```\n\n"
        f"For this notebook the URL is:\n\n```\n{COLAB_URL}\n```\n\n"
        "The badge at the top of this notebook is the same link. "
        "Section 2 shows where the link goes on Brightspace.\n\n"
        "When a student opens the link, Colab shows a read-only copy. "
        "The student chooses **File > Save a copy in Drive** and works in that copy. "
        "To submit, the student chooses **File > Download > Download .ipynb** and uploads the file to the Brightspace assignment. "
        "The copy on GitHub never changes, so every student starts from the same version."
    ),
    md(
        "## 2. Posting the notebook on Brightspace\n\n"
        "Brightspace holds the links, the assignment, and the grades. Colab only runs the code. "
        "These steps follow the setup used in GEOL 333/714 at Queens College on CUNY Brightspace. "
        "The `brightspace/` folder of this repository holds markdown templates to edit: "
        "a Working in Colab page, a course schedule, a week page, and an assignment page. "
        "Its README explains how a markdown page becomes HTML for the Brightspace editor, "
        "and `scripts/md_to_brightspace_html.py` does the conversion.\n\n"
        "**A Working in Colab page, once per course.** "
        "One Content page in a Resources module explains the Colab steps that are the same for every assignment. "
        "Each assignment page then carries only what is specific to that assignment. "
        "The page covers:\n\n"
        "- Colab is a Google service. A CUNY login does not work on it. A personal Google account does.\n"
        "- Students should use one Google account. With several signed in, **Save a copy in Drive** saves to the default account. "
        "The account in use is shown at the top right of the Colab window.\n"
        "- Colab warns that the notebook was not authored by Google. "
        "The warning appears for every notebook from outside Google. Students choose to run it anyway.\n"
        "- **File > Save a copy in Drive**, then work only in the copy.\n"
        "- How to submit.\n\n"
        "**The Colab link.** "
        "The Colab URL from section 1 goes in the assignment instructions and on the week's Content page. "
        "Colab refuses to load inside a frame, so the link must open in a new tab. "
        "In the Brightspace HTML editor, switch to the source code view and write the link this way:\n\n"
        "```html\n"
        '<a href="https://colab.research.google.com/github/OWNER/REPO/blob/main/notebooks/NOTEBOOK.ipynb"\n'
        '   target="_blank" rel="noopener">Open HW1 in Colab</a>\n'
        "```\n\n"
        "**The assignment.** In the Brightspace Assignments tool:\n\n"
        "- Submission type: file submission, individual.\n"
        "- Allowed file type: `.ipynb`.\n"
        "- Turnitin or other similarity checking: off for notebook submissions.\n"
        "- Attach the dataset CSV to the assignment. "
        "If the data URL is unreachable, students download the file from the assignment and upload it to Colab.\n"
        "- Add the assignment to the week's Content module with **Add Existing Activities**. "
        "The due date then appears in the course calendar.\n\n"
        "**Submissions.** "
        "Students choose **File > Download > Download .ipynb** and upload the file, named `HWn_LASTNAME.ipynb`. "
        "The uploaded file is a fixed copy of the work at the time of submission. "
        "A link to a Drive copy would not be fixed, because the student can keep editing it after the deadline."
    ),
    md(
        "## 3. Installing a package Colab does not include\n\n"
        "Colab includes NumPy, pandas, Matplotlib, Plotly, SciPy, and many other common packages. "
        "A package that is not included can be installed with `%pip install` at the top of the notebook. "
        "The install lasts only for the current session, so the cell runs again each time the notebook is opened. "
        "The example below installs ObsPy, a seismology package."
    ),
    nbf.v4.new_code_cell(
        "%pip install -q obspy\n\nimport obspy\nprint('ObsPy', obspy.__version__)"
    ),
    md(
        "## 4. Data stored in the GitHub repository\n\n"
        "Small files (up to a few tens of megabytes) can live in the repository next to the notebook. "
        "The notebook reads them from their raw GitHub URL. "
        "The file here is a synthetic pendulum dataset: five string lengths, five trials each."
    ),
    nbf.v4.new_code_cell(
        "import numpy as np\n"
        "import pandas as pd\n"
        "import plotly.express as px\n\n"
        f'DATA_URL = "{RAW_CSV}"\n\n'
        "try:\n"
        "    df = pd.read_csv(DATA_URL)\n"
        "except Exception:\n"
        "    # Fallback when the notebook runs from a local copy of the repository\n"
        '    df = pd.read_csv("../data/pendulum_synthetic.csv")\n\n'
        "df.head()"
    ),
    nbf.v4.new_code_cell(
        'df["period_sq_s2"] = df["period_s"] ** 2\n'
        'slope, intercept = np.polyfit(df["length_m"], df["period_sq_s2"], 1)\n'
        "g = 4 * np.pi**2 / slope\n"
        'print(f"slope = {slope:.3f} s^2/m, g = {g:.2f} m/s^2")\n\n'
        'fig = px.scatter(df, x="length_m", y="period_sq_s2",\n'
        '                 labels={"length_m": "Length (m)", "period_sq_s2": "Period squared (s²)"},\n'
        '                 title="Pendulum: period squared against length")\n'
        "x = np.array([df.length_m.min(), df.length_m.max()])\n"
        'fig.add_scatter(x=x, y=slope * x + intercept, mode="lines", name="least-squares fit")\n'
        "fig.show()"
    ),
    md(
        "## 5. Data from a public data repository\n\n"
        "Larger or continually updated datasets stay with the agency that maintains them. "
        "The notebook requests them by URL. "
        "This cell asks the USGS earthquake catalog for all magnitude 5 and larger earthquakes in January 2025 and returns them as a CSV table. "
        "USGS catalog data are in the public domain. "
        "The dates are fixed, so the query asks for the same events each time. "
        "USGS revises the catalog as events are reviewed, so the count can change slightly over time.\n\n"
        "Data source: U.S. Geological Survey (2017), Advanced National Seismic System (ANSS) "
        "Comprehensive Catalog, https://doi.org/10.5066/F7MS3QZH. "
        "Provenance note: `data/usgs_comcat_2025_01_m5_PROVENANCE.md`."
    ),
    nbf.v4.new_code_cell(
        "USGS_URL = (\n"
        '    "https://earthquake.usgs.gov/fdsnws/event/1/query"\n'
        '    "?format=csv&starttime=2025-01-01&endtime=2025-02-01&minmagnitude=5"\n'
        ")\n"
        "quakes = pd.read_csv(USGS_URL)\n"
        'print(len(quakes), "earthquakes")\n\n'
        'fig = px.scatter_geo(quakes, lat="latitude", lon="longitude", color="depth",\n'
        '                     color_continuous_scale="Viridis", hover_name="place",\n'
        '                     labels={"depth": "Depth (km)"},\n'
        '                     title="USGS catalog: M5+ earthquakes, January 2025")\n'
        "fig.show()"
    ),
    md(
        "## 6. Disclosing AI use\n\n"
        "Text drafted with an AI tool is marked in two ways. "
        "First, the block of text begins with an italic label, the same one at the top of this notebook:\n\n"
        "```\n" + LABEL + "\n```\n\n"
        "Second, the AI-drafted text is set in Courier New. "
        "A reader can tell AI-drafted text from the instructor's own text by its typeface. "
        "In a notebook, the label is the first line of the markdown cell. "
        "The text of the cell is wrapped in a span that sets the font:\n\n"
        "```\n<span style=\"font-family: 'Courier New', monospace;\">\n\n"
        "Text drafted with an AI tool goes here.\n\n</span>\n```\n\n"
        "In a web page or PDF, the body font is set to Courier New. "
        "The README of the repository also states which parts were drafted with an AI tool. "
        "Code and code comments do not carry the label. "
        "When the instructor rewrites a passage substantially, the label and the Courier New font are removed from it.\n\n"
        "Students follow a parallel rule. "
        "A student who used an AI tool states in one sentence at the end of the assignment what it was used for."
    ),
    md(
        "## 7. Citing datasets\n\n"
        "Every dataset a notebook uses has a provenance note in the `data/` folder. "
        "The note is named after the dataset, for example `pendulum_synthetic_PROVENANCE.md`. "
        "It records:\n\n"
        "- the source: who collected or published the data,\n"
        "- the license or terms of use,\n"
        "- the citation, with a DOI when the publisher provides one,\n"
        "- the exact query or download URL and the date the data were retrieved,\n"
        "- any edits made to the data, and the script that made them,\n"
        "- the columns and their units.\n\n"
        "A dataset read from an outside service also gets a provenance note, even though no copy is stored in the repository. "
        "The USGS catalog in section 5 is an example. "
        "In the notebook, each dataset is cited in the cell that loads it. "
        "All datasets are listed again in the Sources cell at the end.\n\n"
        "When a data provider asks for a specific citation, that citation is used as written. "
        "Many providers list one on the dataset's landing page. "
        "For a dataset with a DOI, `https://doi.org` returns a formatted citation:\n\n"
        '```\ncurl -sL -H "Accept: text/x-bibliography; style=apa" https://doi.org/10.5066/F7MS3QZH\n```'
    ),
    md(
        "## Sources\n\n"
        "- Pendulum data: synthetic, generated by `scripts/make_pendulum_synthetic.py` in this repository. "
        "Provenance note: `data/pendulum_synthetic_PROVENANCE.md`.\n"
        "- Earthquake data: U.S. Geological Survey (2017), Advanced National Seismic System (ANSS) "
        "Comprehensive Catalog, https://doi.org/10.5066/F7MS3QZH (public domain). "
        "Provenance note: `data/usgs_comcat_2025_01_m5_PROVENANCE.md`."
    ),
]

nb = nbf.v4.new_notebook(cells=cells)
nb.metadata["colab"] = {"provenance": []}
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3"}
out = Path(__file__).resolve().parents[1] / NB_PATH
nbf.write(nb, out)
print(f"wrote {out}")
