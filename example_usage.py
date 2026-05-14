"""
Example Usage of Smart Document Analyzer
Demonstrates various features and use cases
"""

from main import SmartDocumentAnalyzer
from utils import FileHandler, ReportGenerator, ValidationHelper
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ============================================================================
# EXAMPLE 1: Basic Single Document Analysis
# ============================================================================

def example_basic_analysis():
    """Analyze a single document with default settings"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Single Document Analysis")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer(lang='eng', preprocess=True)
    
    # Analyze document
    analysis_result, structured_data = analyzer.analyze_document(
        'sample_images/document.jpg'
    )
    
    # Print results
    print("\n--- Extracted Text ---")
    print(analysis_result['raw_text'][:500] + "...")
    
    print("\n--- Named Entities ---")
    for entity_type, entities in structured_data['entities'].items():
        if entities:
            print(f"{entity_type}: {entities}")
    
    print("\n--- Text Statistics ---")
    stats = structured_data['text_statistics']
    print(f"Total Characters: {stats['total_characters']}")
    print(f"Total Words: {stats['total_words']}")
    print(f"Total Lines: {stats['total_lines']}")
    print(f"Average Words per Line: {stats['avg_words_per_line']:.2f}")
    
    # Save results
    analyzer.save_results(analysis_result, structured_data, 'output/example1/', format='all')
    print("\n✓ Results saved to output/example1/")


# ============================================================================
# EXAMPLE 2: Extract Confidence Scores
# ============================================================================

def example_with_confidence():
    """Analyze document with OCR confidence scores"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Analysis with Confidence Scores")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    
    # Analyze with confidence
    analysis_result, structured_data = analyzer.analyze_document(
        'sample_images/document.jpg',
        extract_confidence=True
    )
    
    print(f"\nOCR Confidence: {analysis_result['confidence']:.2f}%")
    print(f"Total Words Extracted: {len(analysis_result['words'])}")
    print(f"Total Lines Extracted: {analysis_result['line_count']}")
    
    # Save JSON report
    analyzer.save_results(analysis_result, structured_data, 'output/example2/', format='json')
    print("\n✓ JSON report saved to output/example2/")


# ============================================================================
# EXAMPLE 3: Invoice Processing
# ============================================================================

def example_invoice_processing():
    """Extract structured data from an invoice"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Invoice Processing")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    
    # Analyze invoice
    analysis_result, structured_data = analyzer.analyze_document('sample_images/invoice.jpg')
    
    # Extract invoice-specific data
    from nlp_extractor import DocumentStructurer
    invoice_data = DocumentStructurer.structure_invoice(analysis_result['raw_text'])
    
    print(f"\nInvoice Number: {invoice_data['invoice_number']}")
    print(f"Total: {invoice_data['total']}")
    
    # Extract entities
    print("\nExtracted Information:")
    print(f"Organizations: {structured_data['entities']['ORG']}")
    print(f"Emails: {structured_data['patterns']['email']}")
    
    # Save results
    file_handler = FileHandler()
    file_handler.save_json(invoice_data, 'output/example3/invoice_data.json')
    print("\n✓ Invoice data saved to output/example3/")


# ============================================================================
# EXAMPLE 4: Receipt Processing
# ============================================================================

def example_receipt_processing():
    """Extract structured data from a receipt"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Receipt Processing")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    
    # Analyze receipt
    analysis_result, structured_data = analyzer.analyze_document('sample_images/receipt.jpg')
    
    # Extract receipt-specific data
    from nlp_extractor import DocumentStructurer
    receipt_data = DocumentStructurer.structure_receipt(analysis_result['raw_text'])
    
    print(f"\nTotal Items: {len(receipt_data['items'])}")
    print("\nItems Found:")
    for item in receipt_data['items'][:5]:  # Show first 5 items
        print(f"  - {item['name']}: {item['amount']}")
    
    # Extract money patterns
    print(f"\nMoney Amounts: {structured_data['patterns']['money']}")
    
    # Save results
    file_handler = FileHandler()
    file_handler.save_json(receipt_data, 'output/example4/receipt_data.json')
    print("\n✓ Receipt data saved to output/example4/")


# ============================================================================
# EXAMPLE 5: Batch Processing Multiple Documents
# ============================================================================

def example_batch_processing():
    """Process multiple documents in a directory"""
    print("\n" + "="*60)
    print("EXAMPLE 5: Batch Processing Multiple Documents")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    
    # Process batch
    results = analyzer.analyze_batch('sample_images/')
    
    print(f"\nProcessed {len(results)} documents")
    
    # Print summary for each document
    for idx, result in enumerate(results, 1):
        print(f"\n{idx}. {result['filename']}")
        print(f"   Lines: {len(result['analysis']['lines'])}")
        print(f"   Words: {len(result['analysis']['words'])}")
        print(f"   Entities: {sum(len(v) for v in result['structured_data']['entities'].values())}")
    
    # Save batch results
    file_handler = FileHandler()
    batch_summary = {
        'total_documents': len(results),
        'documents': [
            {
                'filename': r['filename'],
                'lines': len(r['analysis']['lines']),
                'words': len(r['analysis']['words']),
                'entities': sum(len(v) for v in r['structured_data']['entities'].values())
            }
            for r in results
        ]
    }
    file_handler.save_json(batch_summary, 'output/example5/batch_summary.json')
    print("\n✓ Batch summary saved to output/example5/")


# ============================================================================
# EXAMPLE 6: Entity Extraction Deep Dive
# ============================================================================

def example_entity_extraction():
    """Detailed entity extraction example"""
    print("\n" + "="*60)
    print("EXAMPLE 6: Advanced Entity Extraction")
    print("="*60)
    
    from nlp_extractor import EntityExtractor, PatternExtractor
    
    analyzer = SmartDocumentAnalyzer()
    analysis_result, _ = analyzer.analyze_document('sample_images/document.jpg')
    text = analysis_result['raw_text']
    
    # Extract named entities
    entity_extractor = EntityExtractor()
    entities = entity_extractor.extract_entities(text)
    detailed_entities = entity_extractor.extract_detailed_entities(text)
    
    print("\n--- Named Entities ---")
    for entity_type, entity_list in entities.items():
        if entity_list:
            print(f"\n{entity_type}:")
            for entity in entity_list:
                print(f"  • {entity}")
    
    # Extract patterns
    pattern_extractor = PatternExtractor()
    all_patterns = pattern_extractor.extract_all_patterns(text)
    
    print("\n--- Extracted Patterns ---")
    for pattern_type, matches in all_patterns.items():
        if matches:
            print(f"\n{pattern_type.upper()}:")
            for match in matches[:3]:  # Show first 3
                print(f"  • {match}")
    
    # Save detailed results
    file_handler = FileHandler()
    file_handler.save_json({
        'entities': entities,
        'patterns': all_patterns,
        'detailed_entities': detailed_entities
    }, 'output/example6/detailed_extraction.json')
    print("\n✓ Detailed extraction saved to output/example6/")


# ============================================================================
# EXAMPLE 7: Text Statistics and Analysis
# ============================================================================

def example_text_analysis():
    """Analyze text statistics and characteristics"""
    print("\n" + "="*60)
    print("EXAMPLE 7: Text Analysis and Statistics")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    analysis_result, structured_data = analyzer.analyze_document('sample_images/document.jpg')
    
    stats = structured_data['text_statistics']
    key_info = structured_data['key_information']
    
    print("\n--- Text Statistics ---")
    print(f"Total Characters: {stats['total_characters']}")
    print(f"Total Words: {stats['total_words']}")
    print(f"Total Lines: {stats['total_lines']}")
    print(f"Total Sentences: {stats['total_sentences']}")
    print(f"Average Words per Line: {stats['avg_words_per_line']:.2f}")
    print(f"Average Characters per Word: {stats['avg_chars_per_word']:.2f}")
    
    print("\n--- Key Information Detected ---")
    print(f"Has Contact Info: {key_info['has_contact_info']}")
    print(f"Has URLs: {key_info['has_urls']}")
    print(f"Has Numbers: {key_info['has_numbers']}")
    print(f"Has Currency: {key_info['has_currency']}")
    
    # Save to text report
    report_gen = ReportGenerator()
    text_report = report_gen.generate_text_report(analysis_result)
    file_handler = FileHandler()
    file_handler.save_txt(text_report, 'output/example7/analysis_report.txt')
    print("\n✓ Text report saved to output/example7/")


# ============================================================================
# EXAMPLE 8: HTML Report Generation
# ============================================================================

def example_html_report():
    """Generate beautiful HTML reports"""
    print("\n" + "="*60)
    print("EXAMPLE 8: HTML Report Generation")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    analysis_result, structured_data = analyzer.analyze_document('sample_images/document.jpg')
    
    # Save HTML report
    analyzer.save_results(analysis_result, structured_data, 'output/example8/', format='html')
    print("\n✓ HTML report saved to output/example8/analysis_result.html")
    print("Open the HTML file in a web browser to view the formatted report")


# ============================================================================
# EXAMPLE 9: Data Validation
# ============================================================================

def example_validation():
    """Validate extracted data"""
    print("\n" + "="*60)
    print("EXAMPLE 9: Data Validation")
    print("="*60)
    
    analyzer = SmartDocumentAnalyzer()
    analysis_result, structured_data = analyzer.analyze_document('sample_images/document.jpg')
    
    # Validate data
    validation_results = ValidationHelper.validate_extracted_data(structured_data)
    
    print("\n--- Validation Results ---")
    print(f"Valid Emails: {validation_results['valid_count']}")
    print(f"Invalid Emails: {validation_results['invalid_count']}")
    
    print("\n--- Email Validation ---")
    for email_data in validation_results['emails'][:5]:
        status = "✓ Valid" if email_data['valid'] else "✗ Invalid"
        print(f"{email_data['value']}: {status}")
    
    print("\n--- Phone Validation ---")
    for phone_data in validation_results['phones'][:5]:
        status = "✓ Valid" if phone_data['valid'] else "✗ Invalid"
        print(f"{phone_data['value']}: {status}")
    
    # Save validation report
    file_handler = FileHandler()
    file_handler.save_json(validation_results, 'output/example9/validation_report.json')
    print("\n✓ Validation report saved to output/example9/")


# ============================================================================
# EXAMPLE 10: Multilingual Processing
# ============================================================================

def example_multilingual():
    """Process documents in different languages"""
    print("\n" + "="*60)
    print("EXAMPLE 10: Multilingual Processing")
    print("="*60)
    
    languages = {
        'eng': 'English',
        'hin': 'Hindi',
        'spa': 'Spanish',
        'fra': 'French',
        'deu': 'German'
    }
    
    # Note: This example assumes you have sample images in different languages
    # If not, it will just demonstrate the language parameter usage
    
    print("\nSupported Languages:")
    for code, name in languages.items():
        print(f"  • {code}: {name}")
    
    print("\nExample usage for different languages:")
    print("  analyzer = SmartDocumentAnalyzer(lang='hin')  # For Hindi")
    print("  analyzer = SmartDocumentAnalyzer(lang='spa')  # For Spanish")
    
    # Process English document as example
    try:
        analyzer_en = SmartDocumentAnalyzer(lang='eng')
        result_en, data_en = analyzer_en.analyze_document('sample_images/document.jpg')
        print("\n✓ English document processed successfully")
        print(f"  Extracted words: {len(result_en['words'])}")
    except Exception as e:
        print(f"\n✗ Error: {e}")


# ============================================================================
# Main Execution
# ============================================================================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("SMART DOCUMENT ANALYZER - USAGE EXAMPLES")
    print("="*60)
    
    try:
        # Run examples
        example_basic_analysis()
        example_with_confidence()
        # example_invoice_processing()  # Uncomment if you have sample invoice
        # example_receipt_processing()   # Uncomment if you have sample receipt
        example_batch_processing()
        example_entity_extraction()
        example_text_analysis()
        example_html_report()
        example_validation()
        example_multilingual()
        
        print("\n" + "="*60)
        print("ALL EXAMPLES COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("\nResults saved in output/ directory")
        print("Check individual example folders for detailed outputs")
        
    except Exception as e:
        logger.error(f"Error running examples: {e}", exc_info=True)
        print(f"\n✗ Error: {e}")
