---
name: pdf-to-markdown
description: Convert PDF files to Markdown, JSON, or HTML using OpenDataLoader PDF. Use when the user needs to extract text and structure from PDF documents, compare PDF versions, make PDF content readable/editable for LLM processing, or analyze PDF content. Triggers on phrases like "PDF to markdown", "extract PDF text", "read this PDF", "compare PDFs", "convert PDF", or any task requiring PDF content extraction and analysis.
---

# PDF to Markdown

Convert PDF files into structured Markdown, JSON, or HTML using the [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf) library.

## Overview

This skill enables extraction of text, structure, and metadata from PDF documents. It supports:
- **Markdown output**: Clean, readable text for LLM processing
- **JSON output**: Structured data with bounding boxes and element types
- **HTML output**: Formatted web display
- **Text output**: Plain text extraction

## Requirements

- **Java 11+** (Java 17+ recommended)
- **Python 3.10+**
- **OpenDataLoader PDF** Python package

## Quick Start

### Option 1: Direct Usage via Skill

When this skill is triggered, use the conversion script:

```bash
python3 scripts/convert_pdf.py \
  -i /path/to/input.pdf \
  -o /path/to/output_dir \
  -f markdown
```

### Option 2: Python API

```python
import opendataloader_pdf

opendataloader_pdf.convert(
    input_path=["document.pdf"],
    output_dir="output/",
    format="markdown,json"
)
```

## Supported Formats

| Format | Use Case | File Extension |
|--------|----------|----------------|
| `markdown` | LLM-readable text, RAG chunks | `.md` |
| `json` | Structured data with bounding boxes | `.json` |
| `html` | Web display with styling | `.html` |
| `text` | Plain text extraction | `.txt` |

Combine formats with commas: `markdown,json`

## Installation

### Automated Setup

Run the setup script to install dependencies:

```bash
bash scripts/setup.sh
```

### Manual Setup

1. **Install Java** (if not already installed):
   ```bash
   # macOS
   brew install openjdk@17
   
   # Ubuntu/Debian
   sudo apt-get install openjdk-17-jdk
   ```

2. **Install Python package**:
   ```bash
   pip install -U opendataloader-pdf
   ```

3. **(Optional) For scanned PDFs/OCR**:
   ```bash
   pip install -U "opendataloader-pdf[hybrid]"
   ```

## Workflow for PDF Processing

### Single PDF Conversion

1. Receive PDF file path from user
2. Create output directory
3. Run conversion with desired format
4. Read and analyze the extracted content
5. Answer user's question based on the extracted text

### Comparing Two PDF Versions

1. Convert both PDFs to text/Markdown
2. Use diff or manual comparison to identify changes
3. Present differences in a structured format

### Batch Processing

For multiple PDFs, pass a list or folder:

```python
import opendataloader_pdf

opendataloader_pdf.convert(
    input_path=["file1.pdf", "file2.pdf", "folder/"],
    output_dir="output/",
    format="markdown"
)
```

## Advanced Features

### Hybrid Mode (for complex/scanned PDFs)

For documents with complex tables, formulas, or scanned pages:

```bash
# Install hybrid dependencies
pip install -U "opendataloader-pdf[hybrid]"

# Start hybrid server
opendataloader-pdf-hybrid --port 5002

# Convert with hybrid mode
opendataloader-pdf --hybrid docling-fast document.pdf
```

### OCR for Scanned Documents

```bash
opendataloader-pdf-hybrid --port 5002 --force-ocr
opendataloader-pdf --hybrid docling-fast scanned.pdf
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `Java not found` | Install OpenJDK 17+: `brew install openjdk@17` (macOS) or `apt-get install openjdk-17-jdk` (Linux) |
| `ModuleNotFoundError` | Run `pip install -U opendataloader-pdf` |
| Poor text extraction | Try hybrid mode for complex layouts |
| Scanned PDF not readable | Enable OCR with `--force-ocr` |

## References

- [OpenDataLoader PDF GitHub](https://github.com/opendataloader-project/opendataloader-pdf)
- [OpenDataLoader Documentation](https://opendataloader.org/)
