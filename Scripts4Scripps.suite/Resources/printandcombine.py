#!/usr/bin/env python3
"""Render two HTML documents into a single PDF using WeasyPrint."""

import argparse
from pathlib import Path

from weasyprint import HTML


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print two HTML documents as a single PDF."
    )
    parser.add_argument("first_html", type=Path, help="first HTML input file")
    parser.add_argument("second_html", type=Path, help="second HTML input file")
    parser.add_argument("output_pdf", type=Path, help="output PDF file")
    args = parser.parse_args()

    for html_file in (args.first_html, args.second_html):
        if not html_file.is_file():
            parser.error(f"HTML input file does not exist: {html_file}")

    first_document = HTML(filename=str(args.first_html)).render()
    second_document = HTML(filename=str(args.second_html)).render()
    pages = first_document.pages + second_document.pages
    first_document.copy(pages).write_pdf(str(args.output_pdf))


if __name__ == "__main__":
    main()
print("PDF created successfully.")