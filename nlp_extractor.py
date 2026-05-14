"""
NLP Entity Extraction Module
Converts unstructured OCR text into structured datasets
"""

import spacy
import re
import logging
from typing import Dict, List, Tuple, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class EntityExtractor:
    """Extract named entities from OCR text"""
    
    def __init__(self, model_name: str = 'en_core_web_sm'):
        """
        Initialize Entity Extractor
        
        Args:
            model_name: SpaCy model to use
        """
        try:
            self.nlp = spacy.load(model_name)
            logger.info(f"Loaded SpaCy model: {model_name}")
        except OSError:
            logger.warning(f"Model {model_name} not found. Please install it using:")
            logger.warning(f"python -m spacy download {model_name}")
            self.nlp = None
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Extract named entities from text"""
        if self.nlp is None:
            logger.error("SpaCy model not loaded")
            return {}
        
        doc = self.nlp(text)
        entities = {
            'PERSON': [],
            'ORG': [],
            'GPE': [],
            'DATE': [],
            'MONEY': [],
            'PERCENT': [],
            'FACILITY': [],
            'PRODUCT': []
        }
        
        for ent in doc.ents:
            if ent.label_ in entities:
                if ent.text not in entities[ent.label_]:
                    entities[ent.label_].append(ent.text)
        
        logger.info(f"Extracted entities from text")
        return entities
    
    def extract_detailed_entities(self, text: str) -> List[Dict]:
        """Extract entities with detailed information"""
        if self.nlp is None:
            logger.error("SpaCy model not loaded")
            return []
        
        doc = self.nlp(text)
        entities = []
        
        for ent in doc.ents:
            entities.append({
                'text': ent.text,
                'label': ent.label_,
                'start': ent.start_char,
                'end': ent.end_char
            })
        
        return entities


class PatternExtractor:
    """Extract specific patterns from text (emails, phone numbers, etc.)"""
    
    # Pattern definitions
    PATTERNS = {
        'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
        'phone': r'\b(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})\b',
        'url': r'https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&/=]*)',
        'ssn': r'\b(?!000|666|9)\d{3}[-]?(?!00)\d{2}[-]?(?!0000)\d{4}\b',
        'credit_card': r'\b(?:\d[ -]*?){13,19}\b',
        'ip_address': r'\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b'
    }
    
    @staticmethod
    def extract_pattern(text: str, pattern_name: str) -> List[str]:
        """Extract specific pattern from text"""
        if pattern_name not in PatternExtractor.PATTERNS:
            logger.warning(f"Pattern '{pattern_name}' not found")
            return []
        
        pattern = PatternExtractor.PATTERNS[pattern_name]
        matches = re.findall(pattern, text)
        
        logger.info(f"Found {len(matches)} {pattern_name}(s)")
        return matches
    
    @staticmethod
    def extract_all_patterns(text: str) -> Dict[str, List]:
        """Extract all patterns from text"""
        results = {}
        for pattern_name in PatternExtractor.PATTERNS:
            results[pattern_name] = PatternExtractor.extract_pattern(text, pattern_name)
        return results


class StructuredDataExtractor:
    """Convert unstructured text to structured data"""
    
    def __init__(self):
        self.entity_extractor = EntityExtractor()
        self.pattern_extractor = PatternExtractor()
    
    def extract_structured_data(self, text: str) -> Dict:
        """Extract all structured information from text"""
        logger.info("Starting structured data extraction")
        
        structured_data = {
            'raw_text': text,
            'entities': self.entity_extractor.extract_entities(text),
            'patterns': self.pattern_extractor.extract_all_patterns(text),
            'text_statistics': self._calculate_text_statistics(text),
            'key_information': self._extract_key_information(text)
        }
        
        logger.info("Structured data extraction completed")
        return structured_data
    
    @staticmethod
    def _calculate_text_statistics(text: str) -> Dict:
        """Calculate statistics about the text"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        words = text.split()
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        return {
            'total_characters': len(text),
            'total_words': len(words),
            'total_lines': len(lines),
            'total_sentences': len(sentences),
            'avg_words_per_line': len(words) / len(lines) if lines else 0,
            'avg_chars_per_word': len(text) / len(words) if words else 0
        }
    
    @staticmethod
    def _extract_key_information(text: str) -> Dict:
        """Extract key information from text"""
        # Convert to lowercase for analysis
        text_lower = text.lower()
        
        key_info = {
            'has_contact_info': bool(PatternExtractor.extract_pattern(text, 'email') or 
                                     PatternExtractor.extract_pattern(text, 'phone')),
            'has_urls': bool(PatternExtractor.extract_pattern(text, 'url')),
            'has_numbers': bool(re.search(r'\d+', text)),
            'has_currency': bool(re.search(r'[$€£¥]|\b(?:USD|EUR|GBP|INR)\b', text, re.IGNORECASE))
        }
        
        return key_info


class DocumentStructurer:
    """Structure document data into meaningful formats"""
    
    @staticmethod
    def structure_invoice(text: str) -> Dict:
        """Extract invoice information"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # Extract invoice number
        invoice_num = None
        for line in lines:
            if re.search(r'invoice\s*(?:no\.?|number)?\s*[:=]?\s*(\S+)', line, re.IGNORECASE):
                invoice_num = re.search(r'invoice\s*(?:no\.?|number)?\s*[:=]?\s*(\S+)', line, re.IGNORECASE).group(1)
                break
        
        # Extract total amount
        total = None
        for line in lines:
            if re.search(r'total\s*[:=]?\s*[$]?\s*([\d,]+\.?\d*)', line, re.IGNORECASE):
                total = re.search(r'total\s*[:=]?\s*[$]?\s*([\d,]+\.?\d*)', line, re.IGNORECASE).group(1)
        
        invoice_data = {
            'type': 'invoice',
            'invoice_number': invoice_num,
            'total': total,
            'lines': lines
        }
        
        return invoice_data
    
    @staticmethod
    def structure_receipt(text: str) -> Dict:
        """Extract receipt information"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # Extract items and amounts
        items = []
        for line in lines:
            if re.search(r'([\w\s]+)\s+([\d.]+)', line):
                match = re.search(r'([\w\s]+)\s+([\d.]+)', line)
                if match:
                    items.append({
                        'name': match.group(1).strip(),
                        'amount': match.group(2)
                    })
        
        receipt_data = {
            'type': 'receipt',
            'items': items,
            'lines': lines
        }
        
        return receipt_data
    
    @staticmethod
    def structure_contract(text: str) -> Dict:
        """Extract contract information"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        contract_data = {
            'type': 'contract',
            'sections': [],
            'parties': [],
            'dates': [],
            'full_text': text
        }
        
        # Extract dates
        dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', text)
        contract_data['dates'] = dates
        
        # Extract sections (lines that are likely headers)
        for line in lines:
            if len(line) < 50 and line.isupper():
                contract_data['sections'].append(line)
        
        return contract_data
