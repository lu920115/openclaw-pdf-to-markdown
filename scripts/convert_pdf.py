#!/Users/guoguo/.openclaw/workspace/.venvs/pdf-to-markdown/bin/python3
"""Wrapper script to convert PDF to Markdown/JSON/HTML using opendataloader-pdf."""

import argparse
import os
import sys

try:
    import opendataloader_pdf
except ImportError as e:
    print("Error: opendataloader_pdf is not installed. Run: pip install -U opendataloader-pdf", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Convert PDF to structured formats.")
    parser.add_argument("-i", "--input", required=True, help="Path to input PDF file.")
    parser.add_argument("-o", "--output", required=True, help="Path to output directory.")
    parser.add_argument("-f", "--format", default="markdown", help="Output format: markdown, json, html, text. Default: markdown")
    args = parser.parse_args()

    input_path = os.path.abspath(args.input)
    output_dir = os.path.abspath(args.output)

    if not os.path.isfile(input_path):
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    try:
        opendataloader_pdf.convert(
            input_path=[input_path],
            output_dir=output_dir,
            format=args.format,
        )
        # List output files
        output_files = sorted(os.listdir(output_dir))
        print(f"Conversion complete. Output files in {output_dir}:")
        for f in output_files:
            print(f"  - {f}")
    except Exception as e:
        print(f"Error during conversion: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
