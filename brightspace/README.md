*AI-generated draft (Claude, Anthropic) — for review. Based on the page-building practice of GEOL 333/714 at Queens College (Fall 2026).*

# Brightspace page templates

| File | Brightspace page |
|---|---|
| `working_in_colab_page_template.md` | Resources page on opening, saving, and submitting Colab notebooks (once per course) |
| `course_schedule_template.md` | Course Schedule page |
| `week_page_template.md` | One page per week, first topic in the week's module |
| `assignment_page_template.md` | Instructions for one assignment, with its Colab link and settings |
| `start_here_page_template.md` | First page students open: first-week steps, course layout, where to get help |
| `datasets_page_template.md` | One Resources page listing every dataset with its link and citation |

Two related templates live elsewhere in the repository: `notebooks/homework_template.ipynb` (a blank homework notebook) and `data/provenance_note_template.md` (a blank provenance note for a dataset).

## From markdown to Brightspace

Each page is written in markdown and kept in this repository. Markdown files are easy to edit and to compare between semesters, and git keeps their history. The Brightspace editor takes HTML, not markdown. Pasting the markdown text directly shows the `#`, `**`, and `|` characters on the page.

To post a page:

1. Edit the markdown file and replace every `{{...}}` placeholder.
2. Convert it to an HTML fragment:
   ```
   uv run --with markdown python scripts/md_to_brightspace_html.py brightspace/week_page_template.md
   ```
   The fragment is written next to the markdown file, with the extension `.html`.
3. In Brightspace, open the topic or assignment, open the editor's source code view (the `</>` button, sometimes under the `...` menu), and paste the whole fragment.
4. Save, then open the page as a student would (View as Student, or the preview) and click each link once.

When the page changes, edit the markdown, convert again, and paste again. The markdown file stays the source. Edits made only in Brightspace are lost the next time the page is pasted.

## HTML rules for Brightspace

The conversion script applies the first four rules. The others are for anything written as HTML by hand.

- **Paste a fragment, not a full document.** No `<html>`, `<head>`, or `<body>` tags. Brightspace supplies them.
- **Links that leave Brightspace open in a new tab.** Brightspace shows each page inside a frame. Colab, YouTube, and many other sites refuse to load inside a frame and show an error instead. Write external links as `<a href="..." target="_blank" rel="noopener">`. Links to other Brightspace pages can stay in the frame.
- **Styles go on the element.** Brightspace does not load outside style sheets, and a `<style>` block may be removed. Write the style on the element itself, for example `<table style="border-collapse:collapse;">`. Without it, tables show no borders.
- **Notes to yourself go in HTML comments** (`<!-- ... -->`). The script removes them, so they never reach students.
- **Table header cells carry `scope="col"`.** Screen readers use it to read each cell with its column name.
- **Headings go in order.** One `#` heading per page, then `##`, then `###`. Do not skip a level to get a smaller font. Screen readers use headings to move through a page.
- **Every image has alt text** that says what the image shows: `![Map of the survey lines](figure.png)` in markdown, or `alt="..."` in HTML.
- **Link text names the destination.** "Open HW1 in Colab", not "click here".
- **Check the page after pasting.** The editor sometimes changes pasted HTML. If a link stops opening in a new tab, check the `target` attribute in the source code view.

## AI disclosure on these pages

Each template starts with the AI disclosure label because the template text was drafted with Claude. When you rewrite the text in your own words, delete the label. Section 6 of the demo notebook describes the labeling practice.
