# PDF to Markdown - OpenClaw Skill

An OpenClaw skill for converting PDF documents to structured Markdown, JSON, or HTML using [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf).

## Features

- 📄 **Multiple Output Formats**: Markdown, JSON, HTML, Text
- 🔍 **Structure Preservation**: Maintains document hierarchy, headings, tables
- 📊 **Bounding Box Data**: JSON output includes coordinates for every element
- 🖼️ **OCR Support**: Handles scanned PDFs via hybrid mode
- 🚀 **Fast & Local**: 100% local processing, no cloud uploads

## Installation

### Prerequisites

- Java 11+ (Java 17+ recommended)
- Python 3.10+

### Quick Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/openclaw-pdf-to-markdown.git
cd openclaw-pdf-to-markdown

# Run setup script
bash scripts/setup.sh
```

### Manual Installation

```bash
# Install Java (macOS)
brew install openjdk@17

# Install Python package
pip install -U opendataloader-pdf
```

## Usage

### Command Line

```bash
python3 scripts/convert_pdf.py \
  -i document.pdf \
  -o output/ \
  -f markdown
```

### Python API

```python
import opendataloader_pdf

opendataloader_pdf.convert(
    input_path=["document.pdf"],
    output_dir="output/",
    format="markdown,json"
)
```

## Supported Formats

| Format | Description | Extension |
|--------|-------------|-----------|
| `markdown` | Clean text for LLM processing | `.md` |
| `json` | Structured data with metadata | `.json` |
| `html` | Web-ready formatted output | `.html` |
| `text` | Plain text extraction | `.txt` |

Combine formats: `markdown,json`

## Advanced: Hybrid Mode

For complex PDFs with tables, formulas, or scanned pages:

```bash
# Install hybrid dependencies
pip install -U "opendataloader-pdf[hybrid]"

# Start hybrid server
opendataloader-pdf-hybrid --port 5002

# Convert with hybrid mode
opendataloader-pdf --hybrid docling-fast document.pdf
```

## OpenClaw Integration

To use this skill in OpenClaw:

1. Copy the skill directory to your OpenClaw skills folder:
   ```bash
   cp -r pdf-to-markdown ~/.openclaw/workspace/skills/skills/
   ```

2. The skill will be automatically detected by OpenClaw based on the `SKILL.md` triggers

3. Use natural language to invoke:
   - "Convert this PDF to Markdown"
   - "Extract text from the PDF"
   - "Compare these two PDFs"

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Java not found | Install OpenJDK 17+ |
| Poor extraction quality | Use hybrid mode for complex layouts |
| Scanned PDF not readable | Enable OCR with `--force-ocr` |

## License

Apache-2.0 (same as OpenDataLoader PDF)

## Credits

- [OpenDataLoader PDF](https://github.com/opendataloader-project/opendataloader-pdf) - The underlying PDF processing engine
