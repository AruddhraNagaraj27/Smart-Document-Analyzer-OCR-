"""
Smart Document Analyzer - Main Application
Complete OCR pipeline with NLP entity extraction
"""

import argparse
import logging
from pathlib import Path
from typing import Optional
from ocr_processor import DocumentAnalyzer
from nlp_extractor import StructuredDataExtractor, DocumentStructurer
from utils import FileHandler, ReportGenerator, ValidationHelper

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SmartDocumentAnalyzer:
    """Main application class"""
    
    def __init__(self, lang: str = 'eng', preprocess: bool = True):
        """
        Initialize Smart Document Analyzer
        
        Args:
            lang: Language for OCR
            preprocess: Whether to apply preprocessing
        """
        self.document_analyzer = DocumentAnalyzer(lang=lang, preprocess=preprocess)
        self.data_extractor = StructuredDataExtractor()
        self.document_structurer = DocumentStructurer()
        self.file_handler = FileHandler()
        self.report_generator = ReportGenerator()
    
    def analyze_document(self, image_path: str, extract_confidence: bool = False) -> tuple:
        """
        Analyze a single document
        
        Args:
            image_path: Path to the document image
            extract_confidence: Whether to extract confidence scores
            
        Returns:
            Tuple of (analysis_result, structured_data)
        """
        logger.info(f"Starting analysis of document: {image_path}")
        
        # Step 1: OCR
        analysis_result = self.document_analyzer.analyze_document(
            image_path,
            extract_confidence=extract_confidence
        )
        
        # Step 2: NLP Entity Extraction
        structured_data = self.data_extractor.extract_structured_data(
            analysis_result['raw_text']
        )
        
        logger.info("Document analysis completed successfully")
        return analysis_result, structured_data
    
    def analyze_batch(self, image_dir: str) -> list:
        """
        Analyze multiple documents in a directory
        
        Args:
            image_dir: Directory containing document images
            
        Returns:
            List of analysis results
        """
        logger.info(f"Starting batch analysis of directory: {image_dir}")
        
        results = []
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']
        image_dir_path = Path(image_dir)
        
        image_files = [
            f for f in image_dir_path.iterdir()
            if f.suffix.lower() in image_extensions
        ]
        
        logger.info(f"Found {len(image_files)} images to process")
        
        for idx, image_file in enumerate(image_files, 1):
            try:
                logger.info(f"Processing {idx}/{len(image_files)}: {image_file.name}")
                analysis_result, structured_data = self.analyze_document(str(image_file))
                
                results.append({
                    'filename': image_file.name,
                    'analysis': analysis_result,
                    'structured_data': structured_data
                })
            except Exception as e:
                logger.error(f"Error processing {image_file.name}: {e}")
                continue
        
        logger.info(f"Batch analysis completed. Processed {len(results)}/{len(image_files)} files")
        return results
    
    def save_results(self, analysis_result: dict, structured_data: dict, 
                    output_dir: str, format: str = 'json') -> None:
        """
        Save analysis results
        
        Args:
            analysis_result: OCR analysis result
            structured_data: Structured extracted data
            output_dir: Directory to save results
            format: Output format (json, txt, html, all)
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        if format in ['json', 'all']:
            json_report = self.report_generator.generate_json_report(
                analysis_result, structured_data
            )
            self.file_handler.save_json(
                json_report,
                output_path / 'analysis_result.json'
            )
        
        if format in ['txt', 'all']:
            text_report = self.report_generator.generate_text_report(analysis_result)
            self.file_handler.save_txt(
                text_report,
                output_path / 'analysis_result.txt'
            )
            
            # Save raw extracted text
            self.file_handler.save_txt(
                analysis_result['raw_text'],
                output_path / 'extracted_text.txt'
            )
        
        if format in ['html', 'all']:
            self.report_generator.generate_html_report(
                analysis_result,
                structured_data,
                output_path / 'analysis_result.html'
            )
        
        logger.info(f"Results saved to {output_dir} in {format} format")


def main():
    """Main function with CLI"""
    parser = argparse.ArgumentParser(
        description='Smart Document Analyzer - OCR Pipeline with NLP Entity Extraction',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze a single image
  python main.py -i document.jpg -o output/
  
  # Analyze with confidence scores and HTML report
  python main.py -i document.jpg -o output/ --confidence --format html
  
  # Batch process images from a directory
  python main.py -b image_directory/ -o output/
  
  # Process with specific language (e.g., Hindi)
  python main.py -i document.jpg -o output/ --lang hin
        """
    )
    
    parser.add_argument('-i', '--image', type=str, help='Path to input image file')
    parser.add_argument('-b', '--batch', type=str, help='Path to directory with multiple images')
    parser.add_argument('-o', '--output', type=str, default='output/', 
                       help='Output directory for results (default: output/)')
    parser.add_argument('--lang', type=str, default='eng',
                       help='OCR language (default: eng). Examples: hin, fra, deu, spa')
    parser.add_argument('--format', type=str, choices=['json', 'txt', 'html', 'all'],
                       default='all', help='Output format (default: all)')
    parser.add_argument('--confidence', action='store_true',
                       help='Extract confidence scores from OCR')
    parser.add_argument('--no-preprocess', action='store_true',
                       help='Skip image preprocessing')
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.image and not args.batch:
        parser.print_help()
        logger.error("Please provide either -i (single image) or -b (batch directory)")
        return
    
    try:
        # Initialize analyzer
        analyzer = SmartDocumentAnalyzer(
            lang=args.lang,
            preprocess=not args.no_preprocess
        )
        
        # Single image analysis
        if args.image:
            logger.info(f"Analyzing image: {args.image}")
            analysis_result, structured_data = analyzer.analyze_document(
                args.image,
                extract_confidence=args.confidence
            )
            
            # Save results
            analyzer.save_results(
                analysis_result,
                structured_data,
                args.output,
                args.format
            )
            
            # Print summary
            print("\n" + "="*60)
            print("ANALYSIS SUMMARY")
            print("="*60)
            print(f"Lines extracted: {len(analysis_result.get('lines', []))}")
            print(f"Words extracted: {len(analysis_result.get('words', []))}")
            print(f"Characters: {analysis_result.get('character_count', 0)}")
            print(f"Entities found: {sum(len(v) for v in structured_data.get('entities', {}).values())}")
            print(f"Emails: {len(structured_data.get('patterns', {}).get('email', []))}")
            print(f"Phone numbers: {len(structured_data.get('patterns', {}).get('phone', []))}")
            print(f"URLs: {len(structured_data.get('patterns', {}).get('url', []))}")
            print("="*60)
            print(f"Results saved to: {args.output}")
        
        # Batch analysis
        elif args.batch:
            logger.info(f"Batch processing directory: {args.batch}")
            results = analyzer.analyze_batch(args.batch)
            
            # Save batch results
            batch_summary = {
                'total_documents': len(results),
                'documents': [
                    {
                        'filename': r['filename'],
                        'lines': len(r['analysis'].get('lines', [])),
                        'words': len(r['analysis'].get('words', [])),
                        'entities': sum(len(v) for v in r['structured_data'].get('entities', {}).values())
                    }
                    for r in results
                ]
            }
            
            output_path = Path(args.output)
            output_path.mkdir(parents=True, exist_ok=True)
            
            FileHandler.save_json(batch_summary, output_path / 'batch_summary.json')
            
            # Save individual results
            for idx, result in enumerate(results, 1):
                result_dir = output_path / f"document_{idx}"
                analyzer.save_results(
                    result['analysis'],
                    result['structured_data'],
                    str(result_dir),
                    args.format
                )
            
            # Print batch summary
            print("\n" + "="*60)
            print("BATCH ANALYSIS SUMMARY")
            print("="*60)
            print(f"Total documents processed: {len(results)}")
            for doc in batch_summary['documents']:
                print(f"\n{doc['filename']}:")
                print(f"  - Lines: {doc['lines']}")
                print(f"  - Words: {doc['words']}")
                print(f"  - Entities: {doc['entities']}")
            print("="*60)
            print(f"Results saved to: {args.output}")
    
    except Exception as e:
        logger.error(f"Error during analysis: {e}", exc_info=True)
        raise


if __name__ == '__main__':
    main()
