"""
OCR Processor Module
Handles image preprocessing, OCR extraction, and formatting detection
"""

import cv2
import numpy as np
import pytesseract
from PIL import Image
from typing import Dict, List, Tuple
import re


class OCRProcessor:
    """Process images and extract formatted text using Tesseract OCR"""
    
    def __init__(self):
        self.preprocessed_image = None
        self.ocr_data = None
        
    def preprocess_image(self, image_path: str) -> np.ndarray:
        """
        Preprocess image for better OCR accuracy
        
        Args:
            image_path: Path to the input image
            
        Returns:
            Preprocessed image as numpy array
        """
        # Read image
        img = cv2.imread(image_path)
        
        if img is None:
            raise ValueError(f"Could not read image: {image_path}")
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Apply denoising
        denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
        
        # Apply adaptive thresholding for better text extraction
        thresh = cv2.adaptiveThreshold(
            denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY, 11, 2
        )
        
        # Deskew the image if needed
        coords = np.column_stack(np.where(thresh > 0))
        if len(coords) > 0:
            angle = cv2.minAreaRect(coords)[-1]
            if angle < -45:
                angle = -(90 + angle)
            else:
                angle = -angle
            
            # Only deskew if angle is significant
            if abs(angle) > 0.5:
                (h, w) = thresh.shape[:2]
                center = (w // 2, h // 2)
                M = cv2.getRotationMatrix2D(center, angle, 1.0)
                thresh = cv2.warpAffine(
                    thresh, M, (w, h),
                    flags=cv2.INTER_CUBIC,
                    borderMode=cv2.BORDER_REPLICATE
                )
        
        self.preprocessed_image = thresh
        return thresh
    
    def extract_text_with_formatting(self, image: np.ndarray) -> Dict:
        """
        Extract text with formatting information using Tesseract
        
        Args:
            image: Preprocessed image
            
        Returns:
            Dictionary with text and formatting data
        """
        # Get detailed OCR data
        ocr_data = pytesseract.image_to_data(
            image, output_type=pytesseract.Output.DICT,
            config='--psm 6'  # Assume uniform text block
        )
        
        self.ocr_data = ocr_data
        
        # Process the OCR data into structured paragraphs
        paragraphs = self._organize_into_paragraphs(ocr_data)
        
        return {
            'paragraphs': paragraphs,
            'raw_data': ocr_data
        }
    
    def _organize_into_paragraphs(self, ocr_data: Dict) -> List[Dict]:
        """
        Organize OCR data into paragraphs with formatting
        
        Args:
            ocr_data: Raw OCR data from Tesseract
            
        Returns:
            List of paragraph dictionaries
        """
        paragraphs = []
        current_paragraph = {
            'text': '',
            'runs': [],
            'alignment': 'left',
            'line_number': None
        }
        
        n_boxes = len(ocr_data['text'])
        previous_block = -1
        previous_line = -1
        
        for i in range(n_boxes):
            # Skip empty text
            if not ocr_data['text'][i].strip():
                continue
            
            block_num = ocr_data['block_num'][i]
            line_num = ocr_data['line_num'][i]
            text = ocr_data['text'][i]
            conf = float(ocr_data['conf'][i])
            
            # Skip low confidence text
            if conf < 30:
                continue
            
            # Detect new paragraph (new block)
            if block_num != previous_block and previous_block != -1:
                if current_paragraph['text'].strip():
                    paragraphs.append(current_paragraph)
                current_paragraph = {
                    'text': '',
                    'runs': [],
                    'alignment': 'left',
                    'line_number': line_num
                }
            
            # Detect new line within same paragraph
            if line_num != previous_line and previous_line != -1:
                current_paragraph['text'] += ' '
            
            # Detect formatting
            formatting = self._detect_formatting(text, ocr_data, i)
            
            # Add run
            run = {
                'text': text,
                'bold': formatting['bold'],
                'italic': formatting['italic'],
                'font_size': formatting['font_size']
            }
            
            current_paragraph['runs'].append(run)
            current_paragraph['text'] += text + ' '
            
            previous_block = block_num
            previous_line = line_num
        
        # Add last paragraph
        if current_paragraph['text'].strip():
            paragraphs.append(current_paragraph)
        
        # Detect alignment for each paragraph
        for para in paragraphs:
            para['alignment'] = self._detect_alignment(para)
        
        return paragraphs
    
    def _detect_formatting(self, text: str, ocr_data: Dict, index: int) -> Dict:
        """
        Detect formatting attributes of text
        
        Args:
            text: Text content
            ocr_data: OCR data
            index: Current index in OCR data
            
        Returns:
            Dictionary with formatting attributes
        """
        # Heuristics for bold detection
        # Bold text is usually uppercase or has higher confidence
        is_bold = False
        is_italic = False
        font_size = 12  # Default
        
        # Check if all caps (common for headers/bold)
        if text.isupper() and len(text) > 1:
            is_bold = True
            font_size = 14
        
        # Check for title case (potential header)
        elif text.istitle() and len(text) > 3:
            is_bold = True
            font_size = 13
        
        # Detect larger font sizes based on height
        height = ocr_data['height'][index]
        if height > 30:  # Larger than normal text
            font_size = 16
            is_bold = True
        elif height > 20:
            font_size = 14
            is_bold = True
        
        # Italic detection (harder, would need more sophisticated methods)
        # For now, we'll use simple heuristics
        if text.startswith('_') or text.endswith('_'):
            is_italic = True
        
        return {
            'bold': is_bold,
            'italic': is_italic,
            'font_size': font_size
        }
    
    def _detect_alignment(self, paragraph: Dict) -> str:
        """
        Detect paragraph alignment
        
        Args:
            paragraph: Paragraph dictionary
            
        Returns:
            Alignment string: 'left', 'center', 'right', or 'justify'
        """
        # Simple heuristic: if text is short and looks like a title, it might be centered
        text = paragraph['text'].strip()
        
        if len(text) < 50 and paragraph['runs'] and paragraph['runs'][0].get('bold'):
            return 'center'
        
        return 'left'
    
    def process_image(self, image_path: str) -> Dict:
        """
        Complete processing pipeline
        
        Args:
            image_path: Path to input image
            
        Returns:
            Formatted text data
        """
        # Preprocess
        preprocessed = self.preprocess_image(image_path)
        
        # Extract with formatting
        result = self.extract_text_with_formatting(preprocessed)
        
        return result


if __name__ == "__main__":
    # Test the processor
    processor = OCRProcessor()
    print("OCR Processor module loaded successfully!")