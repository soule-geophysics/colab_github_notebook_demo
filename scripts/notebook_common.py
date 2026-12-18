"""Settings and helpers shared by the notebook build scripts."""

import nbformat as nbf

OWNER = "soule-geophysics"
REPO = "colab_github_notebook_demo"
BRANCH = "main"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"

LABEL = (
    "*AI-generated draft (Claude, Anthropic) — for review. "
    "All parameters and figures are derived from version-controlled scripts and data.*"
)


def md(text: str) -> nbf.NotebookNode:
    """Markdown cell with the AI label as its first line and its text in Courier New."""
    body = (
        f"{LABEL}\n\n"
        f"<span style=\"font-family: 'Courier New', monospace;\">\n\n{text}\n\n</span>"
    )
    return nbf.v4.new_markdown_cell(body)
