# Installation Guide

Complete step-by-step guide to install and configure Smart Document Analyzer.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Operating System-Specific Installation](#operating-system-specific-installation)
3. [Python Environment Setup](#python-environment-setup)
4. [Verify Installation](#verify-installation)
5. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- Python 3.8 or higher
- 2GB RAM
- 500MB disk space
- Internet connection (for downloading dependencies)

### Recommended Requirements
- Python 3.10 or higher
- 4GB+ RAM
- 1GB+ disk space
- Tesseract 5.0 or higher

---

## Operating System-Specific Installation

### Windows Installation

#### Step 1: Install Tesseract OCR

**Option A: Using Installer (Recommended)**

1. Download the installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (e.g., `tesseract-ocr-w64-setup-v5.x.x.exe`)
3. Choose installation directory (default: `C:\Program Files\Tesseract-OCR`)
4. Complete the installation

**Option B: Using Chocolatey**

```bash
choco install tesseract
```

#### Step 2: Install Python Dependencies

```bash
# Open Command Prompt or PowerShell
cd path\to\smart-document-analyzer

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install Python packages
pip install -r requirements.txt

# Download SpaCy model
python -m spacy download en_core_web_sm
```

#### Step 3: Configure Tesseract Path (if needed)

If Tesseract is not in the default path, you need to configure it in `main.py`:

```python
import pytesseract
pytesseract.pytesseract.pytesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

---

### macOS Installation

#### Step 1: Install Tesseract OCR

**Using Homebrew (Recommended)**

```bash
# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Tesseract
brew install tesseract

# Install additional language data (optional)
brew install tesseract-lang
```

**Using MacPorts**

```bash
sudo port install tesseract
```

#### Step 2: Install Python Dependencies

```bash
# Navigate to project directory
cd path/to/smart-document-analyzer

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install Python packages
pip install -r requirements.txt

# Download SpaCy model
python -m spacy download en_core_web_sm
```

---

### Linux Installation

#### Step 1: Install Tesseract OCR

**Ubuntu/Debian**

```bash
# Update package manager
sudo apt-get update

# Install Tesseract
sudo apt-get install tesseract-ocr

# Install additional language data (optional)
sudo apt-get install tesseract-ocr-all

# Verify installation
tesseract --version
```

**Fedora/RHEL**

```bash
# Install Tesseract
sudo dnf install tesseract

# Optional language packages
sudo dnf install tesseract-langpack-*
```

**Arch Linux**

```bash
# Install Tesseract
sudo pacman -S tesseract

# Optional language packs
sudo pacman -S tesseract-data-*
```

#### Step 2: Install Python Dependencies

```bash
# Navigate to project directory
cd path/to/smart-document-analyzer

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install system dependencies for OpenCV
sudo apt-get install python3-opencv libatlas-base-dev libjasper-dev libtiff5-dev libjasper-dev libjpeg-dev libpng-dev libharfbuzz0b libwebp6 libtiff5 libjasper1 libopenjp2-7 libopenjp2-tools libharfbuzz0b libwebp6

# Install Python packages
pip install -r requirements.txt

# Download SpaCy model
python -m spacy download en_core_web_sm
```

---

## Python Environment Setup

### Create Virtual Environment

It's strongly recommended to use a virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Install Python Packages

```bash
# Upgrade pip
pip install --upgrade pip

# Install from requirements.txt
pip install -r requirements.txt

# Verify installation
pip list
```

### Download SpaCy Language Models

```bash
# English (default)
python -m spacy download en_core_web_sm

# Spanish
python -m spacy download es_core_news_sm

# French
python -m spacy download fr_core_news_sm

# German
python -m spacy download de_core_news_sm

# Portuguese
python -m spacy download pt_core_news_sm
```

---

## Verify Installation

### Quick Verification

```bash
# Test import
python -c "import pytesseract; import cv2; import spacy; print('All imports successful!')"

# Test Tesseract
tesseract --version

# Test SpaCy
python -m spacy info en_core_web_sm
```

### Run Example Script

```bash
# Run example usage
python example_usage.py

# Or run main application
python main.py --help
```

### Test with Sample Image

```bash
# Create test image (or use your own)
# Then run analysis
python main.py -i sample_images/test.jpg -o output/ --format all
```

---

## Troubleshooting

### Tesseract Not Found

**Error**: `TesseractNotFoundError: tesseract is not installed or it's not in your PATH`

**Solution**:
1. Verify Tesseract is installed: `tesseract --version`
2. Add Tesseract to PATH (Windows):
   - Search for "Environment Variables"
   - Add `C:\Program Files\Tesseract-OCR` to PATH
3. Or configure path in Python:
   ```python
   import pytesseract
   pytesseract.pytesseract.pytesseract_cmd = r'path/to/tesseract.exe'
   ```

### SpaCy Model Not Found

**Error**: `OSError: [E050] Can't find model 'en_core_web_sm'`

**Solution**:
```bash
python -m spacy download en_core_web_sm
```

### OpenCV Issues

**Error**: `ImportError: libGL.so.1: cannot open shared object file`

**Solution** (Linux):
```bash
sudo apt-get install libgl1-mesa-glx
```

### Pillow Installation Issues

**Error**: `pip install Pillow` fails

**Solution**:
```bash
# Linux: Install development headers
sudo apt-get install python3-dev libjpeg-dev zlib1g-dev

# Then reinstall
pip install --force-reinstall Pillow
```

### Virtual Environment Not Activating

**Solution**:
```bash
# Windows - Use powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Or use command prompt
venv\Scripts\activate.bat
```

### Permission Denied Errors

**Solution**:
```bash
# macOS/Linux
sudo chown -R $USER /path/to/smart-document-analyzer

# Or install in user directory
pip install --user -r requirements.txt
```

---

## Docker Installation (Optional)

For containerized deployment:

```bash
# Create Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.10-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    libsm6 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy project files
COPY . .

# Install Python dependencies
RUN pip install -r requirements.txt && \
    python -m spacy download en_core_web_sm

ENTRYPOINT ["python", "main.py"]
EOF

# Build image
docker build -t smart-document-analyzer .

# Run container
docker run -v $(pwd)/input:/app/input -v $(pwd)/output:/app/output smart-document-analyzer -i input/document.jpg -o output/
```

---

## Upgrade Instructions

To upgrade to a newer version:

```bash
# Update pip
pip install --upgrade pip

# Update dependencies
pip install --upgrade -r requirements.txt

# Update SpaCy models
python -m spacy download en_core_web_sm --upgrade
```

---

## Next Steps

After successful installation:

1. Read the [README.md](README.md) for full documentation
2. Run `example_usage.py` to explore features
3. Check the [Quick Start](README.md#quick-start-) section
4. Review the [API Documentation](README.md#module-documentation-)

---

## Getting Help

If you encounter issues:

1. Check this [Troubleshooting](#troubleshooting) section
2. Review the [README.md](README.md)
3. Open an issue on GitHub with:
   - Your operating system and version
   - Python version (`python --version`)
   - Error message and traceback
   - Steps to reproduce the issue

---

**Last Updated**: 2024-01-15
