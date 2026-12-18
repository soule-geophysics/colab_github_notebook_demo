"""Build notebooks/homework_template.ipynb, a blank homework notebook.

The template runs as it stands: it loads the synthetic pendulum data in this
repository, so its setup, data, self-check and plotting cells can be tested.
Replace the {{...}} placeholders and the pendulum example with an assignment.
"""

from pathlib import Path

import nbformat as nbf
from notebook_common import BADGE, BRANCH, OWNER, REPO, md

NB_PATH = "notebooks/homework_template.ipynb"
COLAB_URL = (
    f"https://colab.research.google.com/github/{OWNER}/{REPO}/blob/{BRANCH}/{NB_PATH}"
)
RAW_CSV = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{BRANCH}/data/pendulum_synthetic.csv"

cells = [
    md(
        "**Template notes (delete this cell before posting).** "
        "Replace every `{{...}}` placeholder. "
        "The pendulum example shows one worked part; replace it with your own parts. "
        "When the text of a cell is yours, delete that cell's label and Courier New span. "
        "Keep answer keys out of this notebook and out of any public repository. "
        "Change the badge link below to the notebook's own path."
    ),
    nbf.v4.new_markdown_cell(f"[![Open In Colab]({BADGE})]({COLAB_URL})"),
    md(
        "> **Do this first: File > Save a copy in Drive.**\n"
        "> You are viewing a shared notebook. Anything you type here is not saved.\n"
        "> Work only in your copy, and rename it `{{HW1}}_LASTNAME.ipynb`."
    ),
    md(
        "# {{HW1: Title}}\n\n"
        "**Course:** {{course number and title, semester}}  \n"
        "**Instructor:** {{name and email}}  \n"
        "**Due:** {{Day, Month DD, YYYY, 11:59 PM}}  \n"
        "**Submit:** this notebook, renamed `{{HW1}}_LASTNAME.ipynb`, to the {{HW1}} assignment on Brightspace  \n"
        "**Estimated time:** {{about 2 hours}}\n\n"
        "## What you will do\n\n"
        "1. {{Load the dataset and summarize it.}}\n"
        "2. {{Plot it.}}\n"
        "3. {{Fit a model and report a value with its uncertainty.}}\n"
        "4. {{Reflect on the assumptions behind the model.}}\n\n"
        "## What you will hand in\n\n"
        "This notebook, with every code cell run and every *(Your answer)* cell filled in.\n\n"
        "## Use of AI tools\n\n"
        "{{Your course AI policy in one or two sentences. "
        "Colab includes a built-in AI assistant (Gemini); say whether students may use it.}} "
        "If you used an AI tool, say in one sentence in the Reflection section what you used it for."
    ),
    md(
        "## Setup\n\n"
        "NumPy, pandas, and Plotly come with Colab. "
        "If the assignment needs a package Colab does not include, install it in this cell with `%pip install`."
    ),
    nbf.v4.new_code_cell(
        "# %pip install -q {{package}}   # remove the # if the assignment needs a package Colab lacks\n\n"
        "import numpy as np\n"
        "import pandas as pd\n"
        "import plotly.express as px"
    ),
    md(
        "## Data source and citation\n\n"
        "{{One sentence on what the data are and who collected them.}}\n\n"
        "> {{Full citation, with DOI if the dataset has one.}}\n\n"
        "**If the data do not load:** download `{{data.csv}}` from the assignment page, "
        "click the **Files** icon in the left sidebar, drag the file into the panel, "
        'and change the `DATA_URL` line to `DATA_URL = "{{data.csv}}"`.'
    ),
    nbf.v4.new_code_cell(
        f'DATA_URL = "{RAW_CSV}"\ndf = pd.read_csv(DATA_URL)\ndf.head()'
    ),
    md(
        "## Part 1: {{Title}}\n\n"
        "{{What this part asks and why. Define any term the student may not know.}}"
    ),
    nbf.v4.new_code_cell(
        "# Example part: fit period squared against length (replace with your own)\n"
        'df["period_sq_s2"] = df["period_s"] ** 2\n'
        '(slope, intercept), cov = np.polyfit(df["length_m"], df["period_sq_s2"], 1, cov=True)\n'
        "slope_err = np.sqrt(cov[0, 0])\n"
        "g = 4 * np.pi**2 / slope\n"
        "g_err = g * slope_err / slope\n"
        'print(f"g = {g:.2f} ± {g_err:.2f} m/s^2")\n\n'
        'fig = px.scatter(df, x="length_m", y="period_sq_s2",\n'
        '                 labels={"length_m": "Length (m)", "period_sq_s2": "Period squared (s²)"},\n'
        '                 title="Period squared against length")\n'
        "fig.show()"
    ),
    md(
        "**Figure description:** {{What the figure shows: axes, units, what each marker or line is.}}"
    ),
    md(
        "**Self-check.** Run the cell below. Each line should print `OK`. "
        "If a line prints `CHECK`, look at the cells above it before you answer the questions."
    ),
    nbf.v4.new_code_cell(
        "checks = {\n"
        '    "data loaded": len(df) > 0,\n'
        '    "g between 9 and 11 m/s^2": 9 < g < 11,   # {{replace with a range for your result}}\n'
        "}\n"
        "for name, passed in checks.items():\n"
        '    print("OK   " if passed else "CHECK", name)'
    ),
    md(
        "**Question 1.1.** {{Question text. Ask for a value with its units and uncertainty.}}"
    ),
    nbf.v4.new_markdown_cell("*(Your answer):*"),
    md(
        "## Reflection\n\n"
        "{{A question about the assumptions behind the method, or what the data did and did not show.}}\n\n"
        "If you used an AI tool, say in one sentence what you used it for."
    ),
    nbf.v4.new_markdown_cell("*(Your answer):*"),
    md(
        "## How to submit\n\n"
        "1. **Runtime > Run all**, and check that every cell runs without an error.\n"
        "2. Check that every *(Your answer)* cell is filled in.\n"
        "3. **File > Download > Download .ipynb**.\n"
        "4. Rename the file `{{HW1}}_LASTNAME.ipynb` and upload it to the {{HW1}} assignment on Brightspace."
    ),
]

nb = nbf.v4.new_notebook(cells=cells)
nb.metadata["colab"] = {"provenance": []}
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3"}
out = Path(__file__).resolve().parents[1] / NB_PATH
nbf.write(nb, out)
print(f"wrote {out}")
