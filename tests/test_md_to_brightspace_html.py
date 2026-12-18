import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from md_to_brightspace_html import convert


def test_comments_removed():
    assert "secret" not in convert("Text\n\n<!-- secret note -->\n\nMore")


def test_external_link_opens_new_tab():
    html = convert("[Colab](https://colab.research.google.com/x)")
    assert 'target="_blank" rel="noopener"' in html


def test_brightspace_link_stays_in_frame():
    html = convert("[Week 2](https://brightspace.cuny.edu/d2l/le/content/1/View)")
    assert "target=" not in html


def test_existing_target_untouched():
    src = '<a href="https://example.org" target="_blank" rel="noopener">x</a>'
    assert convert(src).count("target=") == 1


def test_table_styled_with_header_scope():
    html = convert("| a | b |\n|---|---|\n| 1 | 2 |\n")
    assert '<table style="' in html
    assert html.count('scope="col"') == 2
    assert html.count("<td style=") == 2
