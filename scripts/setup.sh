#!/bin/bash
# Setup script for OpenDataLoader PDF skill

set -e

echo "=== OpenDataLoader PDF Skill Setup ==="
echo

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oE '[0-9]+\.[0-9]+' | head -1)
REQUIRED_VERSION="3.10"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "Error: Python 3.10+ required, found $PYTHON_VERSION"
    exit 1
fi

echo "✓ Python version: $PYTHON_VERSION"

# Check Java
if command -v java &> /dev/null; then
    JAVA_VERSION=$(java -version 2>&1 | grep -oE '"[0-9]+\.[0-9]+.*"' | head -1 | tr -d '"')
    echo "✓ Java found: $JAVA_VERSION"
else
    echo "✗ Java not found"
    echo
    echo "Please install Java 11+ first:"
    echo "  macOS: brew install openjdk@17"
    echo "  Ubuntu/Debian: sudo apt-get install openjdk-17-jdk"
    exit 1
fi

# Install opendataloader-pdf
echo
echo "Installing opendataloader-pdf..."
pip install -U opendataloader-pdf

echo
echo "✓ Setup complete!"
echo
echo "You can now use the skill:"
echo "  python3 scripts/convert_pdf.py -i input.pdf -o output/ -f markdown"
