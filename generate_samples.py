"""
Sample Images Generator for Smart Document Analyzer
Creates realistic test documents for OCR and NLP testing
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path


def create_sample_receipt():
    """Create a sample receipt image"""
    width, height = 400, 600
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to default
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    y_pos = 20
    
    # Header
    draw.text((50, y_pos), "SHOP MART", font=title_font, fill='black')
    y_pos += 40
    draw.text((30, y_pos), "123 Main Street, New York, NY 10001", font=small_font, fill='gray')
    y_pos += 20
    draw.text((30, y_pos), "Tel: (212) 555-1234", font=small_font, fill='gray')
    y_pos += 40
    
    # Receipt details
    draw.line([(30, y_pos), (370, y_pos)], fill='black', width=1)
    y_pos += 15
    
    draw.text((30, y_pos), "Date: 04/30/2024 14:35", font=text_font, fill='black')
    y_pos += 20
    draw.text((30, y_pos), "Receipt #: 100123", font=text_font, fill='black')
    y_pos += 20
    draw.text((30, y_pos), "Cashier: John", font=text_font, fill='black')
    y_pos += 40
    
    # Items
    items = [
        ("Milk", "2.49"),
        ("Wheat Bread", "1.99"),
        ("2.00 Eggs (12)", "3.49"),
        ("Cheese Block", "4.99"),
        ("Butter", "2.29"),
    ]
    
    for item, price in items:
        draw.text((30, y_pos), f"{item}..........................${price}", font=text_font, fill='black')
        y_pos += 20
    
    y_pos += 10
    draw.line([(30, y_pos), (370, y_pos)], fill='black', width=1)
    y_pos += 15
    
    draw.text((30, y_pos), f"5.00 Total Items: 5", font=text_font, fill='black')
    y_pos += 25
    draw.text((30, y_pos), f"5.00 Subtotal: $15.25", font=text_font, fill='black')
    y_pos += 20
    draw.text((30, y_pos), f"6.00 Tax (8.875%): $1.35", font=text_font, fill='black')
    y_pos += 40
    
    draw.line([(30, y_pos), (370, y_pos)], fill='black', width=2)
    y_pos += 20
    
    draw.text((30, y_pos), f"Total: $16.60", font=title_font, fill='black')
    y_pos += 30
    draw.text((30, y_pos), f"100 Payment: Cash $20.00", font=text_font, fill='black')
    y_pos += 25
    draw.text((30, y_pos), f"Change: $3.40", font=text_font, fill='black')
    y_pos += 40
    
    draw.text((30, y_pos), "Thank you for shopping!", font=text_font, fill='darkgreen')
    y_pos += 20
    draw.text((30, y_pos), "Visit us again!", font=text_font, fill='darkgreen')
    
    return img


def create_sample_invoice():
    """Create a sample invoice image"""
    width, height = 800, 1000
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        heading_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
    except:
        title_font = heading_font = text_font = small_font = ImageFont.load_default()
    
    y_pos = 30
    
    # Header
    draw.text((50, y_pos), "ACME CORPORATION", font=title_font, fill='darkblue')
    y_pos += 50
    draw.text((50, y_pos), "INVOICE", font=heading_font, fill='black')
    y_pos += 40
    
    # Invoice details
    draw.text((50, y_pos), f"Invoice Number: INV-2024-001234", font=text_font, fill='black')
    y_pos += 25
    draw.text((50, y_pos), f"Date: May 03, 2024", font=text_font, fill='black')
    y_pos += 25
    draw.text((50, y_pos), f"Due Date: May 10, 2024", font=text_font, fill='black')
    y_pos += 40
    
    # From/To section
    draw.text((50, y_pos), "FROM:", font=heading_font, fill='black')
    y_pos += 20
    draw.text((50, y_pos), "ACME Corporation", font=text_font, fill='black')
    y_pos += 18
    draw.text((50, y_pos), "456 Business Ave", font=small_font, fill='black')
    y_pos += 18
    draw.text((50, y_pos), "New York, NY 10022", font=small_font, fill='black')
    y_pos += 18
    draw.text((50, y_pos), "Email: invoice@acme.com", font=small_font, fill='black')
    y_pos += 40
    
    draw.text((450, y_pos - 60), "BILL TO:", font=heading_font, fill='black')
    y_pos_to = y_pos - 40
    draw.text((450, y_pos_to), "ABC Retail Inc.", font=text_font, fill='black')
    y_pos_to += 18
    draw.text((450, y_pos_to), "789 Commerce Street", font=small_font, fill='black')
    y_pos_to += 18
    draw.text((450, y_pos_to), "Boston, MA 02101", font=small_font, fill='black')
    y_pos_to += 18
    draw.text((450, y_pos_to), "Contact: John Smith", font=small_font, fill='black')
    
    y_pos += 40
    
    # Table header
    draw.line([(50, y_pos), (750, y_pos)], fill='black', width=2)
    y_pos += 15
    draw.text((50, y_pos), "Description", font=heading_font, fill='black')
    draw.text((400, y_pos), "Qty", font=heading_font, fill='black')
    draw.text((500, y_pos), "Unit Price", font=heading_font, fill='black')
    draw.text((650, y_pos), "Amount", font=heading_font, fill='black')
    y_pos += 25
    draw.line([(50, y_pos), (750, y_pos)], fill='black', width=1)
    y_pos += 15
    
    # Items
    items = [
        ("Professional Services - Website Development", 40, 150.00),
        ("Database Setup and Configuration", 20, 125.00),
        ("User Interface Design", 30, 100.00),
        ("Testing and Quality Assurance", 25, 75.00),
        ("Documentation and Training", 15, 50.00),
    ]
    
    total_amount = 0
    for desc, qty, unit_price in items:
        amount = qty * unit_price
        total_amount += amount
        draw.text((50, y_pos), desc, font=small_font, fill='black')
        draw.text((400, y_pos), str(qty), font=small_font, fill='black')
        draw.text((500, y_pos), f"${unit_price:.2f}", font=small_font, fill='black')
        draw.text((650, y_pos), f"${amount:.2f}", font=small_font, fill='black')
        y_pos += 25
    
    y_pos += 10
    draw.line([(50, y_pos), (750, y_pos)], fill='black', width=1)
    y_pos += 20
    
    # Totals
    draw.text((500, y_pos), "Subtotal:", font=heading_font, fill='black')
    draw.text((650, y_pos), f"${total_amount:.2f}", font=heading_font, fill='black')
    y_pos += 25
    
    tax = total_amount * 0.08
    draw.text((500, y_pos), "Tax (8%):", font=heading_font, fill='black')
    draw.text((650, y_pos), f"${tax:.2f}", font=heading_font, fill='black')
    y_pos += 30
    
    draw.line([(500, y_pos), (750, y_pos)], fill='black', width=2)
    y_pos += 20
    
    total = total_amount + tax
    draw.text((500, y_pos), "TOTAL DUE:", font=title_font, fill='darkred')
    draw.text((650, y_pos), f"${total:.2f}", font=title_font, fill='darkred')
    
    return img


def create_sample_document():
    """Create a sample text document image"""
    width, height = 850, 1100
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
    except:
        title_font = text_font = small_font = ImageFont.load_default()
    
    y_pos = 40
    
    # Title
    draw.text((50, y_pos), "SMART DOCUMENT ANALYZER", font=title_font, fill='darkblue')
    y_pos += 40
    draw.text((50, y_pos), "Technical Documentation & Analysis Report", font=text_font, fill='gray')
    y_pos += 50
    
    # Content
    content = [
        "INTRODUCTION:",
        "The Smart Document Analyzer is a comprehensive OCR and NLP solution designed to extract",
        "and process information from various document types. This system combines advanced image",
        "processing with natural language understanding to provide accurate data extraction.",
        "",
        "KEY FEATURES:",
        "1. Optical Character Recognition (OCR) with Tesseract engine",
        "2. Multi-language support for over 100 languages",
        "3. Advanced image preprocessing including deskewing and denoising",
        "4. Named Entity Recognition using SpaCy NLP library",
        "5. Pattern extraction for emails, phone numbers, and URLs",
        "6. Support for invoice, receipt, and contract processing",
        "7. Multiple output formats: JSON, HTML, CSV, and plain text",
        "",
        "TECHNICAL SPECIFICATIONS:",
        "• Language: Python 3.8+",
        "• Core Dependencies: pytesseract, opencv-python, spacy",
        "• Processing Speed: 1-3 seconds per document",
        "• Accuracy Rate: 85-95% on clear documents",
        "• Memory Usage: ~200MB per document",
        "",
        "CONTACT INFORMATION:",
        "Email: contact@smartanalyzer.com",
        "Phone: +1 (800) 123-4567",
        "Website: https://www.smartdocumentanalyzer.com",
        "",
        "For more information or support, please visit our documentation portal.",
        "Last updated: May 3, 2024",
    ]
    
    for line in content:
        draw.text((50, y_pos), line, font=text_font, fill='black')
        y_pos += 20
        if y_pos > height - 50:
            break
    
    # Footer
    draw.line([(50, height - 60), (800, height - 60)], fill='gray', width=1)
    draw.text((50, height - 40), "© 2024 Smart Document Analyzer. All rights reserved.", font=small_font, fill='gray')
    draw.text((50, height - 20), "Page 1 of 1", font=small_font, fill='gray')
    
    return img


def create_sample_form():
    """Create a sample form document"""
    width, height = 800, 1000
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
        heading_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
        text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
    except:
        title_font = heading_font = text_font = ImageFont.load_default()
    
    y_pos = 30
    
    # Header
    draw.text((50, y_pos), "REGISTRATION FORM", font=title_font, fill='darkblue')
    y_pos += 50
    
    draw.text((50, y_pos), "Personal Information", font=heading_font, fill='darkblue')
    y_pos += 30
    
    # Form fields
    fields = [
        "Full Name: ____________________________________",
        "Email Address: ________________________________",
        "Phone Number: ________________________________",
        "Date of Birth: ________________________________",
        "",
        "Address Information",
        "Street Address: _______________________________",
        "City: _________________ State: ____ ZIP: _____",
        "Country: _____________________________________",
        "",
        "Professional Information",
        "Company Name: ________________________________",
        "Job Title: ____________________________________",
        "Industry: _____________________________________",
        "Years of Experience: __________________________",
        "",
        "Additional Details",
        "☐ I agree to the terms and conditions",
        "☐ Subscribe to newsletter",
        "☐ Enable notifications",
        "",
        "Comments: ____________________________________",
        "_____________________________________________",
        "_____________________________________________",
        "",
        "Signature: ___________________  Date: __________",
    ]
    
    for field in fields:
        draw.text((50, y_pos), field, font=text_font, fill='black')
        y_pos += 22
        if y_pos > height - 50:
            break
    
    return img


def generate_all_samples():
    """Generate all sample images"""
    sample_dir = Path('/home/claude/smart-document-analyzer/sample_images')
    sample_dir.mkdir(exist_ok=True)
    
    print("🎨 Generating sample images for testing...\n")
    
    # Generate receipt
    print("Creating sample receipt...")
    receipt = create_sample_receipt()
    receipt_path = sample_dir / 'receipt.png'
    receipt.save(receipt_path)
    print(f"✓ Receipt saved: {receipt_path}")
    
    # Generate invoice
    print("Creating sample invoice...")
    invoice = create_sample_invoice()
    invoice_path = sample_dir / 'invoice.png'
    invoice.save(invoice_path)
    print(f"✓ Invoice saved: {invoice_path}")
    
    # Generate document
    print("Creating sample document...")
    document = create_sample_document()
    doc_path = sample_dir / 'document.png'
    document.save(doc_path)
    print(f"✓ Document saved: {doc_path}")
    
    # Generate form
    print("Creating sample form...")
    form = create_sample_form()
    form_path = sample_dir / 'form.png'
    form.save(form_path)
    print(f"✓ Form saved: {form_path}")
    
    print("\n✅ All sample images generated successfully!")
    print(f"📁 Location: {sample_dir}")
    
    return {
        'receipt': receipt_path,
        'invoice': invoice_path,
        'document': doc_path,
        'form': form_path,
    }


if __name__ == '__main__':
    generate_all_samples()
