*AI-generated draft (Claude, Anthropic) — for review. Adapted from the GEOL 333/714 Working in Colab page (Queens College, Fall 2026).*

<!--
HOW TO USE THIS TEMPLATE
Edit the text below. Replace every {{...}} placeholder. Delete this comment and the label line above
once the text is yours.
To post it: create a Content topic named "Working in Colab" in a Resources module, convert this file with
`uv run --with markdown python scripts/md_to_brightspace_html.py brightspace/working_in_colab_page_template.md`, and paste the HTML into the
Brightspace editor's source code view.
-->

# Working in Colab

Every homework notebook in this course runs in Google Colab, in your web browser. You do not install anything. This page covers the steps that are the same for every assignment. Each assignment page gives what is specific to that homework.

## Your Google account

Colab is a Google service. Your CUNY login does not work on it. Any Google account works, including a personal Gmail account.

Use one Google account for this course, and check which one is active. If you are signed in to more than one, your saved copy goes to the Drive of the account active in that browser window. Before you save, click the profile icon at the top right of the Colab window and check the email address it shows.

## Your privacy

Colab is run by Google under Google's terms of service, not under an agreement with the college. Your notebook copies, and any files you upload, are stored in your own Google Drive.

- Do not put personal information in a notebook, beyond your name in the file name.
- Submit your work only through Brightspace. Do not post it in a public place.
- If you cannot or prefer not to use a Google account, tell me. You can download the notebook and run it in Jupyter on a lab computer or your own computer, and submit it the same way.

Colab is free. You do not need a paid plan for this course. Colab includes an AI assistant (Gemini). {{Say whether students may use it, following the course AI policy.}}

## Opening the notebook

1. Open the notebook from the link on its assignment page. It opens in a new tab, in a read-only view.
2. Colab warns that the notebook was not authored by Google and asks you to review it before running. The warning appears for every notebook from outside Google. This notebook is {{your instructor's / mine}}, and all of its code is on your screen. Choose to run it anyway.

Do this only for notebooks opened from a link on this course's Brightspace pages. Do not bypass the warning for notebooks from other sources. If a notebook asks for access to your Google Drive or your Google account, do not grant it unless the assignment says why it is needed.

## Saving your copy

1. Choose **File > Save a copy in Drive**. Anything you type in the read-only view is not saved.
2. Work only in your copy. It saves automatically.
3. Rename your copy `HWn_LASTNAME.ipynb`, with the homework number in place of `n` and your last name in place of `LASTNAME`.

## Running cells

- Click a cell and press **Shift+Enter** to run it. The output prints below the cell.
- Run cells in order, top to bottom. Later cells use values from earlier ones.
- **Runtime > Run all** runs the whole notebook from the top. Use it when something looks wrong, and once more before you submit.

## When the data do not load

The notebook loads its data from a web address. If that address is unreachable:

1. Download the CSV file attached to the assignment page.
2. In Colab, click the **Files** icon in the left sidebar and drag the CSV into the file panel.
3. Change the `DATA_URL` line to the file name (for example `DATA_URL = "data.csv"`) and choose **Runtime > Run all**.

Colab deletes uploaded files when the session ends. If the file has disappeared, upload it again. Your code and answers stay in your saved copy.

## Submitting

1. Choose **Runtime > Run all** and check that every cell runs without an error.
2. Choose **File > Download > Download .ipynb**.
3. Upload the file to the assignment on Brightspace by the due date.

## Getting help

{{Where students ask questions: a discussion topic, office hours, email.}}
