"""
Utility functions for Smart Document Analyzer
"""

import json
import logging
from pathlib import Path
from typing import Dict, Any
import csv
from datetime import datetime

logger = logging.getLogger(__name__)


class FileHandler:
    """Handle file operations"""
    
    @staticmethod
    def save_json(data: Dict, output_path: str) -> None:
        """Save data to JSON file"""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.info(f"Data saved to JSON: {output_path}")
        except Exception as e:
            logger.error(f"Error saving JSON: {e}")
            raise
    
    @staticmethod
    def load_json(input_path: str) -> Dict:
        """Load data from JSON file"""
        try:
            with open(input_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logger.info(f"Data loaded from JSON: {input_path}")
            return data
        except Exception as e:
            logger.error(f"Error loading JSON: {e}")
            raise
    
    @staticmethod
    def save_txt(text: str, output_path: str) -> None:
        """Save text to file"""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text)
            logger.info(f"Text saved to file: {output_path}")
        except Exception as e:
            logger.error(f"Error saving text: {e}")
            raise
    
    @staticmethod
    def save_csv(data: list, output_path: str, fieldnames: list = None) -> None:
        """Save data to CSV file"""
        try:
            if not data:
                logger.warning("No data to save")
                return
            
            if fieldnames is None:
                fieldnames = list(data[0].keys()) if isinstance(data[0], dict) else []
            
            with open(output_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            
            logger.info(f"Data saved to CSV: {output_path}")
        except Exception as e:
            logger.error(f"Error saving CSV: {e}")
            raise


class ReportGenerator:
    """Generate reports from extracted data"""
    
    @staticmethod
    def generate_text_report(analysis_result: Dict) -> str:
        """Generate a text report from analysis results"""
        report = []
        report.append("=" * 60)
        report.append("SMART DOCUMENT ANALYZER - OCR REPORT")
        report.append("=" * 60)
        report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Text statistics
        if 'lines' in analysis_result:
            report.append(f"\n--- TEXT STATISTICS ---")
            report.append(f"Lines: {len(analysis_result.get('lines', []))}")
            report.append(f"Words: {len(analysis_result.get('words', []))}")
            report.append(f"Characters: {analysis_result.get('character_count', 0)}")
            
            if 'confidence' in analysis_result and analysis_result['confidence']:
                report.append(f"Confidence: {analysis_result['confidence']:.2f}%")
        
        # Extracted text
        report.append(f"\n--- EXTRACTED TEXT ---")
        report.append(analysis_result.get('raw_text', 'No text extracted'))
        
        report.append("\n" + "=" * 60)
        
        return "\n".join(report)
    
    @staticmethod
    def generate_json_report(analysis_result: Dict, structured_data: Dict) -> Dict:
        """Generate a comprehensive JSON report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'analysis': analysis_result,
            'structured_data': structured_data,
            'summary': {
                'total_lines': len(analysis_result.get('lines', [])),
                'total_words': len(analysis_result.get('words', [])),
                'total_characters': analysis_result.get('character_count', 0),
                'entities_found': sum(len(v) for v in structured_data.get('entities', {}).values()),
                'patterns_found': sum(len(v) for v in structured_data.get('patterns', {}).values())
            }
        }
        
        return report
    
    @staticmethod
    def generate_html_report(analysis_result: Dict, structured_data: Dict, output_path: str) -> None:
        """Generate an enhanced HTML report"""
        try:
            from enhanced_report import EnhancedReportGenerator
            EnhancedReportGenerator.generate_enhanced_html_report(
                analysis_result,
                structured_data,
                output_path
            )
            logger.info(f"Enhanced HTML report saved: {output_path}")
        except ImportError:
            logger.warning("enhanced_report module not available, using basic HTML")
            # Fallback to basic HTML if enhanced module not available
            ReportGenerator._generate_basic_html_report(analysis_result, structured_data, output_path)
    
    @staticmethod
    def _generate_basic_html_report(analysis_result: Dict, structured_data: Dict, output_path: str) -> None:
        """Fallback basic HTML report generation"""
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Smart Document Analyzer - OCR Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
                .container {{ max-width: 900px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                h1 {{ color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
                h2 {{ color: #34495e; margin-top: 30px; border-left: 4px solid #3498db; padding-left: 10px; }}
                .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin: 20px 0; }}
                .stat-box {{ background-color: #ecf0f1; padding: 15px; border-radius: 5px; text-align: center; }}
                .stat-value {{ font-size: 24px; font-weight: bold; color: #3498db; }}
                .stat-label {{ font-size: 12px; color: #7f8c8d; text-transform: uppercase; }}
                .text-box {{ background-color: #f8f9fa; padding: 15px; border-radius: 5px; border-left: 4px solid #27ae60; margin: 15px 0; white-space: pre-wrap; word-break: break-word; max-height: 400px; overflow-y: auto; font-family: Courier New; font-size: 12px; }}
                table {{ width: 100%; border-collapse: collapse; margin: 15px 0; }}
                th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
                th {{ background-color: #3498db; color: white; font-weight: bold; }}
                tr:hover {{ background-color: #f5f5f5; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📄 Smart Document Analyzer - OCR Report</h1>
                <p><strong>Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                
                <h2>📊 Text Statistics</h2>
                <div class="stats">
                    <div class="stat-box">
                        <div class="stat-value">{len(analysis_result.get('lines', []))}</div>
                        <div class="stat-label">Lines</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value">{len(analysis_result.get('words', []))}</div>
                        <div class="stat-label">Words</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-value">{analysis_result.get('character_count', 0)}</div>
                        <div class="stat-label">Characters</div>
                    </div>
                </div>
                
                <h2>📝 Extracted Text</h2>
                <div class="text-box">{analysis_result.get('raw_text', 'No text extracted')}</div>
                
                <h2>🔍 Extracted Patterns</h2>
                <table>
                    <tr>
                        <th>Pattern Type</th>
                        <th>Count</th>
                    </tr>
                    {''.join([f'<tr><td>{key.replace("_", " ").title()}</td><td>{len(value)}</td></tr>' for key, value in structured_data.get('patterns', {}).items()])}
                </table>
            </div>
        </body>
        </html>
        """
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            logger.info(f"HTML report saved: {output_path}")
        except Exception as e:
            logger.error(f"Error saving HTML report: {e}")
            raise


class ValidationHelper:
    """Validate extracted data"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number format"""
        import re
        pattern = r'^\+?1?\d{9,15}$'
        return bool(re.match(pattern, phone.replace('-', '').replace(' ', '').replace('(', '').replace(')', '')))
    
    @staticmethod
    def validate_extracted_data(data: Dict) -> Dict:
        """Validate all extracted data"""
        validation_results = {
            'emails': [],
            'phones': [],
            'valid_count': 0,
            'invalid_count': 0
        }
        
        # Validate emails
        for email in data.get('patterns', {}).get('email', []):
            is_valid = ValidationHelper.validate_email(email)
            validation_results['emails'].append({
                'value': email,
                'valid': is_valid
            })
            if is_valid:
                validation_results['valid_count'] += 1
            else:
                validation_results['invalid_count'] += 1
        
        # Validate phones
        for phone in data.get('patterns', {}).get('phone', []):
            is_valid = ValidationHelper.validate_phone(phone)
            validation_results['phones'].append({
                'value': phone,
                'valid': is_valid
            })
            if is_valid:
                validation_results['valid_count'] += 1
            else:
                validation_results['invalid_count'] += 1
        
        return validation_results
