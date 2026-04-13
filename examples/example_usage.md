# Example Usage

## Basic Conversion

```bash
# Convert a PDF to Markdown
python3 ../scripts/convert_pdf.py -i report.pdf -o output/ -f markdown

# Convert to multiple formats
python3 ../scripts/convert_pdf.py -i report.pdf -o output/ -f markdown,json
```

## Python Script Example

```python
import opendataloader_pdf

# Single file
opendataloader_pdf.convert(
    input_path=["document.pdf"],
    output_dir="output/",
    format="markdown"
)

# Multiple files
opendataloader_pdf.convert(
    input_path=["file1.pdf", "file2.pdf"],
    output_dir="output/",
    format="markdown,json"
)

# Folder
opendataloader_pdf.convert(
    input_path=["documents/"],
    output_dir="output/",
    format="markdown"
)
```

## OpenClaw Integration

When using this skill in OpenClaw, simply ask:

- "Convert this PDF to Markdown"
- "Extract text from my document.pdf"
- "Compare these two PDF files"

OpenClaw will automatically invoke the skill and process the PDFs.
