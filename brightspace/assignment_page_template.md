*AI-generated draft (Claude, Anthropic) — for review. Adapted from the GEOL 333/714 assignment pages (Queens College, Fall 2026).*

<!--
HOW TO USE THIS TEMPLATE
Edit the text below. Replace every {{...}} placeholder. Delete this comment and the label line above
once the text is yours.

Assignment settings in the Brightspace Assignments tool:
- Name: {{HW1: title}}
- Submission type: file submission, individual
- Allowed file type: .ipynb
- Turnitin or other similarity checking: off for notebook submissions
- Due date: {{date and time}}
- Attach the dataset CSV to the assignment (the upload fallback on the Working in Colab page uses it)
- Add the assignment to the week's Content module with Add Existing Activities, so the due date
  appears in the course calendar

To post the instructions: convert this file with
`uv run --with markdown python scripts/md_to_brightspace_html.py brightspace/assignment_page_template.md` and paste the HTML into the INSTRUCTIONS
field in the source code view. The Colab link below is already HTML. It opens in a new tab because
Colab does not load inside a Brightspace frame.
-->

# {{HW1: Title}}

**Due: {{Day, Month DD, YYYY, 11:59 PM}}.** Submit `{{HW1}}_LASTNAME.ipynb` to this assignment.

{{One or two sentences on what the student will do and what data they will use.}}

## Open the notebook

<a href="https://colab.research.google.com/github/{{OWNER}}/{{REPO}}/blob/main/notebooks/{{NOTEBOOK}}.ipynb" target="_blank" rel="noopener">Open {{HW1}} in Colab</a>

Then choose **File > Save a copy in Drive** and work in your copy. The Working in Colab page in the Resources module has the steps for opening, saving, and submitting.

## Data

The notebook loads `{{data.csv}}` automatically. The file is also attached to this assignment, in case the automatic load fails.

Data source: {{citation for the dataset, with DOI if it has one}}.

## Submit

1. **Runtime > Run all**, and check that every cell runs without an error.
2. **File > Download > Download .ipynb**.
3. Rename the file `{{HW1}}_LASTNAME.ipynb` and upload it here.
