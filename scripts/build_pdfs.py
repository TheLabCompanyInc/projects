"""Rebuild the PDF of each project guide into pdf/<domain>/<name>.pdf.

Usage (from anywhere; needs Google Chrome and `pip install markdown`):
  python3 scripts/build_pdfs.py                      # every guide
  python3 scripts/build_pdfs.py ml-systems/03-speculative-decoding.md   # just these
"""
import glob
import html
import os
import subprocess
import sys
import tempfile

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-size: 20pt; margin: 0 0 4pt; } h2 { font-size: 14pt; margin: 18pt 0 6pt; border-bottom: 1px solid #ddd; padding-bottom: 2pt; }
h3 { font-size: 12pt; margin: 16pt 0 4pt; page-break-after: avoid; }
a { color: #0b5cad; text-decoration: none; } ul, ol { padding-left: 18pt; } li { margin: 2pt 0; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 8pt 0; } th, td { border: 1px solid #ccc; padding: 4pt 6pt; text-align: left; vertical-align: top; } th { background: #f3f3f3; }
tr { page-break-inside: avoid; }
"""


def build(md_path, pdf_path):
    text = open(md_path).read()
    title = text.splitlines()[0].lstrip('# ').strip()
    body = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    page = (f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<style>{CSS}</style></head><body>{body}</body></html>")
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(page)
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf_path}', f'file://{f.name}'],
                   check=True, capture_output=True)
    os.unlink(f.name)


def main():
    os.chdir(ROOT)
    guides = sys.argv[1:] or sorted(glob.glob('*/[0-9][0-9]-*.md'))
    for md in guides:
        domain, name = md.split('/')[0], os.path.basename(md)[:-3]
        if domain == 'old':
            continue
        out = os.path.join('pdf', domain, name + '.pdf')
        build(md, out)
        print(out)


if __name__ == '__main__':
    main()
