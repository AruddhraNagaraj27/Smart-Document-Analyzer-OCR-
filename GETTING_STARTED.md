# Getting Started - Smart Document Analyzer

Complete guide to get up and running with all three interfaces!

## 🎯 Quick Start (5 Minutes)

### Step 1: Extract & Navigate
```bash
unzip smart-document-analyzer.zip
cd smart-document-analyzer
```

### Step 2: Install System Dependency (Tesseract)

**Windows:**
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Run installer, keep default path: `C:\Program Files\Tesseract-OCR`

**macOS:**
```bash
brew install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr
```

### Step 3: Setup Python Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt

# Download language model
python -m spacy download en_core_web_sm
```

### Step 4: Launch!
```bash
python launcher.py
```

---

## 🖥️ Desktop GUI Interface

**Best for:** Beginners, visual users, single document analysis

### Launch Desktop GUI:
```bash
python gui_app.py
```

### Features:
- 🖱️ Click to upload documents
- 📊 Real-time statistics
- 🏷️ View entities in organized tabs
- 🔎 Browse patterns
- 💾 Export results to multiple formats
- ⚙️ Configure language and options

### How to Use:
1. Click "📁 Browse File" to select a document image
2. Choose language (default: English)
3. Select output format (JSON, HTML, etc.)
4. Click "🔍 Analyze Document"
5. View results in tabs:
   - 📈 Statistics
   - 📖 Extracted Text
   - 🏷️ Named Entities
   - 🔎 Patterns (emails, phones, URLs)
6. Click "💾 Export Results" to save

### Screenshot Features:
```
Left Panel:
- File browser
- Language selector
- Format options
- Preprocessing toggle
- Confidence toggle
- Analyze button
- Export button

Right Panel (Tabs):
- Statistics Dashboard
- Extracted Text Display
- Entity Explorer
- Pattern Finder
```

---

## 🌐 Web Dashboard

**Best for:** Modern interface, multiple users, sharing results

### Launch Web Server:
```bash
python web_app.py
```

### Access Dashboard:
Open browser and go to: **http://localhost:5000**

### Features:
- 🎨 Beautiful modern UI
- 📤 Drag & drop upload
- 🖼️ Image preview
- ⚙️ Advanced settings
- 📊 Live statistics
- 🔗 Tabbed results view
- 💾 Download results in multiple formats
- 📱 Mobile responsive

### How to Use:
1. Open http://localhost:5000 in your browser
2. Drag & drop image or click to upload
3. Choose language and output format
4. Toggle preprocessing and confidence options
5. Click "🔍 Analyze Document"
6. View results in tabs:
   - 📊 Quick Statistics
   - 📖 Extracted Text
   - 🏷️ Named Entities
   - 🔎 Pattern Detection
7. Download results as JSON, HTML, or Text

### Sharing Results:
- Share the HTML report via email or web
- Export JSON for programmatic access
- Save text for quick reference

---

## 💻 Command Line Interface

**Best for:** Power users, batch processing, automation, scripts

### Basic Usage:
```bash
# Analyze single document
python main.py -i document.jpg -o output/

# Batch process directory
python main.py -b /path/to/images/ -o output/

# With confidence scores
python main.py -i document.jpg -o output/ --confidence

# Different language
python main.py -i document.jpg -o output/ --lang hin

# No preprocessing (faster)
python main.py -i document.jpg -o output/ --no-preprocess

# Get help
python main.py --help
```

### Complete Command Reference:
```
Options:
  -i, --image FILE          Input image file
  -b, --batch DIRECTORY     Batch process directory
  -o, --output DIRECTORY    Output directory (default: output/)
  --lang LANG              OCR language code (default: eng)
  --format FORMAT          Output format: json, txt, html, all (default: all)
  --confidence             Extract OCR confidence scores
  --no-preprocess          Skip image preprocessing
```

### Available Languages:
```
eng   - English (default)
hin   - Hindi
spa   - Spanish
fra   - French
deu   - German
por   - Portuguese
ita   - Italian
rus   - Russian
jpn   - Japanese
kor   - Korean
... and 90+ more
```

### Output Files:
```
output/
├── analysis_result.json      # Structured data
├── analysis_result.html      # Visual report
├── analysis_result.txt       # Text report
└── extracted_text.txt        # Raw text
```

---

## 🐍 Python API Usage

**Best for:** Integration into your own projects, custom workflows

### Simple Example:
```python
from main import SmartDocumentAnalyzer

# Initialize
analyzer = SmartDocumentAnalyzer(lang='eng', preprocess=True)

# Analyze
result, data = analyzer.analyze_document('image.jpg')

# Access results
print(result['raw_text'])      # Extracted text
print(data['entities'])         # Named entities
print(data['patterns'])         # Emails, phones, URLs

# Save results
analyzer.save_results(result, data, 'output/', format='html')
```

### Advanced Example with Confidence:
```python
from main import SmartDocumentAnalyzer

analyzer = SmartDocumentAnalyzer()

# With confidence scores
result, data = analyzer.analyze_document(
    'image.jpg',
    extract_confidence=True
)

print(f"OCR Confidence: {result['confidence']}%")
```

### Batch Processing:
```python
from main import SmartDocumentAnalyzer

analyzer = SmartDocumentAnalyzer()

# Process multiple files
results = analyzer.analyze_batch('images_directory/')

for r in results:
    print(f"{r['filename']}: {len(r['analysis']['words'])} words")
    
    # Access entities for each
    for entity_type, entities in r['structured_data']['entities'].items():
        if entities:
            print(f"  {entity_type}: {entities}")
```

---

## 📸 Sample Images

### Generate Test Images:
```bash
python generate_samples.py
```

This creates sample images in `sample_images/`:
- **receipt.png** - Sample store receipt
- **invoice.png** - Sample business invoice
- **document.png** - Sample text document
- **form.png** - Sample registration form

### Test With Samples:
```bash
# GUI - Load from sample_images/
python gui_app.py

# CLI - Batch test
python main.py -b sample_images/ -o output/

# Web - Upload samples
# Open http://localhost:5000 and upload from sample_images/
```

---

## 🔧 Troubleshooting

### Issue: "Tesseract not found"
```bash
# Windows: Ensure installed in Program Files/Tesseract-OCR
# macOS: brew install tesseract
# Linux: sudo apt-get install tesseract-ocr
```

### Issue: "SpaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### Issue: Poor OCR accuracy
- ✓ Ensure image quality is good
- ✓ Enable preprocessing (default)
- ✓ Try different language
- ✓ Scale up image

### Issue: Web server won't start
```bash
# Make sure Flask is installed
pip install Flask Flask-CORS

# Try different port
python -c "from flask import Flask; app = Flask(__name__); app.run(port=5001)"
```

### Issue: GUI doesn't launch
```bash
# Ensure tkinter is available
# Usually comes with Python, but on Linux:
sudo apt-get install python3-tk
```

---

## 🎓 Tutorial: Analyze a Receipt

### Using GUI:
1. Click "Browse File"
2. Select `sample_images/receipt.png`
3. Keep settings as default
4. Click "Analyze Document"
5. View results:
   - **Statistics**: 107 lines, 338 words
   - **Text**: Full receipt content
   - **Entities**: Dates, amounts
   - **Patterns**: No emails/phones
6. Click "Export Results"

### Using Web:
1. Open http://localhost:5000
2. Drag & drop `sample_images/receipt.png`
3. Click "Analyze Document"
4. View in tabs
5. Download as needed

### Using CLI:
```bash
python main.py -i sample_images/receipt.png -o output/ --format all
```

### Using Python API:
```python
from main import SmartDocumentAnalyzer

analyzer = SmartDocumentAnalyzer()
result, data = analyzer.analyze_document('sample_images/receipt.png')

print("Extracted text:")
print(result['raw_text'][:500])

print("\nMoney found:")
print(data['patterns']['money'])
```

---

## 📊 Sample Output

### Text Output:
```
SHOP MART
123 Main Street, New York, NY 10001
Tel: (212) 555-1234

Date: 04/30/2024 14:35
Receipt #: 100123
Cashier: John

Milk ............................ $2.49
Wheat Bread ..................... $1.99
2.00 Eggs (12) .................. $3.49
...
Total: $16.60
```

### Extracted Entities:
- **PERSON**: John
- **GPE**: New York, NY
- **DATE**: 04/30/2024, 14:35
- **MONEY**: $2.49, $1.99, $16.60

### Patterns Found:
- **phone**: (212) 555-1234
- **money**: $2.49, $1.99, $3.49, $16.60

---

## 🚀 Advanced Usage

### Custom Preprocessing:
```python
from ocr_processor import ImagePreprocessor

preprocessor = ImagePreprocessor()
image = preprocessor.load_image('image.jpg')
processed = preprocessor.preprocess(
    'image.jpg',
    scale=True  # Enable scaling
)
```

### Custom Language:
```bash
# Download additional language
python -m spacy download es_core_news_sm

# Use in CLI
python main.py -i document.jpg -o output/ --lang spa

# Use in Python
analyzer = SmartDocumentAnalyzer(lang='spa')
```

### Batch with Progress:
```python
from main import SmartDocumentAnalyzer
from pathlib import Path

analyzer = SmartDocumentAnalyzer()
results = analyzer.analyze_batch('images/')

for result in results:
    print(f"✓ {result['filename']}")
```

---

## 📝 Configuration

Edit `config.ini` to customize:

```ini
[OCR]
default_language = eng
enable_preprocessing = True

[OUTPUT]
output_formats = all
generate_html_reports = True

[PERFORMANCE]
max_workers = 4
```

---

## 🎯 Which Interface Should I Use?

### Desktop GUI (`gui_app.py`)
✅ Best for:
- Visual learners
- Single document analysis
- Maximum control
- Desktop-only use

### Web Dashboard (`web_app.py`)
✅ Best for:
- Modern interface
- Multiple users/devices
- Sharing results
- Professional presentations

### Command Line (`main.py`)
✅ Best for:
- Batch processing
- Automation
- Integration
- Advanced users

### Python API
✅ Best for:
- Custom integration
- Scripting
- Complex workflows
- Embedding in apps

---

## 💡 Tips & Tricks

1. **Generate samples first**: `python generate_samples.py`
2. **Test with samples**: Use included sample images
3. **Check documentation**: `README.md` for complete reference
4. **Enable preprocessing**: Improves OCR accuracy on poor images
5. **Use appropriate language**: Specify correct OCR language
6. **Batch processing**: Efficient for multiple documents
7. **Monitor resources**: Large batches use memory

---

## 📞 Support

- 📖 Read `README.md` for complete documentation
- 🐛 Check `INSTALLATION.md` for setup issues
- 🎓 Run `example_usage.py` for detailed examples
- 💬 Review `CHANGELOG.md` for version info

---

## 🎉 You're Ready!

Start with:
```bash
python launcher.py
```

Then choose your interface and start analyzing documents! 🚀

---

**Version**: 1.0.0
**Last Updated**: 2024-01-15
