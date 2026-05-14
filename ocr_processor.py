"""
Smart Document Analyzer - OCR Processing Module
Extracts structured text from scanned and document-based inputs
"""

import cv2
import pytesseract
import numpy as np
from PIL import Image
import logging
from pathlib import Path
from typing import Dict, List, Tuple, Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ImagePreprocessor:
    """Handles image preprocessing for OCR"""
    
    @staticmethod
    def load_image(image_path: str) -> np.ndarray:
        """Load image from file"""
        try:
            image = cv2.imread(image_path)
            if image is None:
                raise ValueError(f"Could not load image: {image_path}")
            logger.info(f"Image loaded successfully: {image_path}")
            return image
        except Exception as e:
            logger.error(f"Error loading image: {e}")
            raise
    
    @staticmethod
    def convert_to_grayscale(image: np.ndarray) -> np.ndarray:
        """Convert image to grayscale"""
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    @staticmethod
    def denoise(image: np.ndarray) -> np.ndarray:
        """Apply denoising to reduce noise"""
        return cv2.fastNlMeansDenoising(image, h=10)
    
    @staticmethod
    def thresholding(image: np.ndarray, method: str = 'adaptive') -> np.ndarray:
        """Apply thresholding to improve text clarity"""
        if method == 'adaptive':
            return cv2.adaptiveThreshold(
                image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY, 11, 2
            )
        elif method == 'otsu':
            _, thresh = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            return thresh
        else:
            _, thresh = cv2.threshold(image, 150, 255, cv2.THRESH_BINARY)
            return thresh
    
    @staticmethod
    def deskew(image: np.ndarray) -> np.ndarray:
        """Deskew the document image"""
        coords = np.column_stack(np.where(image > 0))
        angle = cv2.minAreaRect(coords)[-1]
        
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        
        (h, w) = image.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(image, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        
        return rotated
    
    @staticmethod
    def scale_image(image: np.ndarray, scale_factor: float = 2.0) -> np.ndarray:
        """Scale image for better OCR accuracy"""
        width = int(image.shape[1] * scale_factor)
        height = int(image.shape[0] * scale_factor)
        return cv2.resize(image, (width, height), interpolation=cv2.INTER_CUBIC)
    
    @classmethod
    def preprocess(cls, image_path: str, scale: bool = True) -> np.ndarray:
        """Apply all preprocessing steps"""
        logger.info("Starting preprocessing pipeline...")
        
        image = cls.load_image(image_path)
        gray = cls.convert_to_grayscale(image)
        denoised = cls.denoise(gray)
        thresholded = cls.thresholding(denoised)
        deskewed = cls.deskew(thresholded)
        
        if scale:
            deskewed = cls.scale_image(deskewed)
        
        logger.info("Preprocessing completed successfully")
        return deskewed


class OCREngine:
    """Main OCR Engine for text extraction"""
    
    def __init__(self, lang: str = 'eng'):
        """
        Initialize OCR Engine
        
        Args:
            lang: Language for OCR (default: 'eng' for English)
        """
        self.lang = lang
        logger.info(f"OCR Engine initialized with language: {lang}")
    
    def extract_text(self, image: np.ndarray) -> str:
        """Extract text from preprocessed image"""
        try:
            # Convert numpy array to PIL Image for Tesseract
            pil_image = Image.fromarray(image)
            text = pytesseract.image_to_string(pil_image, lang=self.lang)
            logger.info("Text extraction completed")
            return text
        except Exception as e:
            logger.error(f"Error during text extraction: {e}")
            raise
    
    def extract_text_with_confidence(self, image: np.ndarray) -> Dict:
        """Extract text along with confidence scores"""
        try:
            pil_image = Image.fromarray(image)
            data = pytesseract.image_to_data(pil_image, lang=self.lang, output_type=pytesseract.Output.DICT)
            
            confidences = [int(conf) for conf in data['confidence'] if int(conf) > 0]
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            text = pytesseract.image_to_string(pil_image, lang=self.lang)
            
            result = {
                'text': text,
                'confidence': avg_confidence,
                'total_words': len([w for w in text.split() if w]),
                'detailed_data': data
            }
            
            logger.info(f"Text extraction with confidence completed. Avg confidence: {avg_confidence:.2f}%")
            return result
        except Exception as e:
            logger.error(f"Error during text extraction with confidence: {e}")
            raise
    
    def extract_text_with_boxes(self, image: np.ndarray) -> Tuple[str, List[Dict]]:
        """Extract text and bounding boxes for each word"""
        try:
            pil_image = Image.fromarray(image)
            data = pytesseract.image_to_data(pil_image, lang=self.lang, output_type=pytesseract.Output.DICT)
            
            text = pytesseract.image_to_string(pil_image, lang=self.lang)
            
            boxes = []
            for i in range(len(data['text'])):
                if int(data['conf'][i]) > 0:
                    boxes.append({
                        'text': data['text'][i],
                        'x': data['left'][i],
                        'y': data['top'][i],
                        'width': data['width'][i],
                        'height': data['height'][i],
                        'confidence': int(data['conf'][i])
                    })
            
            logger.info(f"Extracted {len(boxes)} words with bounding boxes")
            return text, boxes
        except Exception as e:
            logger.error(f"Error during text extraction with boxes: {e}")
            raise


class DocumentAnalyzer:
    """Main document analyzer combining preprocessing and OCR"""
    
    def __init__(self, lang: str = 'eng', preprocess: bool = True):
        """
        Initialize Document Analyzer
        
        Args:
            lang: Language for OCR
            preprocess: Whether to apply preprocessing
        """
        self.ocr_engine = OCREngine(lang=lang)
        self.preprocessor = ImagePreprocessor()
        self.apply_preprocessing = preprocess
    
    def analyze_document(self, image_path: str, extract_confidence: bool = False) -> Dict:
        """Analyze document and extract structured data"""
        try:
            logger.info(f"Starting document analysis: {image_path}")
            
            # Preprocessing
            if self.apply_preprocessing:
                processed_image = self.preprocessor.preprocess(image_path)
            else:
                processed_image = self.preprocessor.load_image(image_path)
                processed_image = self.preprocessor.convert_to_grayscale(processed_image)
            
            # OCR
            if extract_confidence:
                ocr_result = self.ocr_engine.extract_text_with_confidence(processed_image)
                text = ocr_result['text']
                confidence = ocr_result['confidence']
            else:
                text = self.ocr_engine.extract_text(processed_image)
                confidence = None
            
            # Structure the result
            result = {
                'raw_text': text,
                'lines': [line.strip() for line in text.split('\n') if line.strip()],
                'words': text.split(),
                'confidence': confidence,
                'character_count': len(text),
                'line_count': len([line for line in text.split('\n') if line.strip()])
            }
            
            logger.info("Document analysis completed successfully")
            return result
        except Exception as e:
            logger.error(f"Error during document analysis: {e}")
            raise
    
    def analyze_with_boxes(self, image_path: str) -> Dict:
        """Analyze document and return text with bounding boxes"""
        try:
            logger.info(f"Starting document analysis with boxes: {image_path}")
            
            if self.apply_preprocessing:
                processed_image = self.preprocessor.preprocess(image_path)
            else:
                processed_image = self.preprocessor.load_image(image_path)
                processed_image = self.preprocessor.convert_to_grayscale(processed_image)
            
            text, boxes = self.ocr_engine.extract_text_with_boxes(processed_image)
            
            result = {
                'raw_text': text,
                'boxes': boxes,
                'word_count': len(boxes),
                'lines': [line.strip() for line in text.split('\n') if line.strip()]
            }
            
            logger.info("Document analysis with boxes completed successfully")
            return result
        except Exception as e:
            logger.error(f"Error during document analysis with boxes: {e}")
            raise
