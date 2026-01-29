"""
Word Document Generator Module
Creates formatted .docx files from OCR data
"""

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from typing import Dict, List
import os


class WordDocumentGenerator:
    """Generate formatted Word documents from OCR data"""
    
    def __init__(self):
        self.document = None
        
    def create_document(self, ocr_result: Dict, output_path: str) -> str:
        """
        Create a Word document from OCR results
        
        Args:
            ocr_result: Dictionary containing paragraphs and formatting
            output_path: Path where to save the document
            
        Returns:
            Path to the created document
        """
        # Create new document
        self.document = Document()
        
        # Set default font
        style = self.document.styles['Normal']
        font = style.font
        font.name = 'Arial'
        font.size = Pt(12)
        
        # Add paragraphs
        paragraphs = ocr_result.get('paragraphs', [])
        
        for para_data in paragraphs:
            self._add_paragraph(para_data)
        
        # Save document
        self.document.save(output_path)
        
        return output_path
    
    def _add_paragraph(self, para_data: Dict):
        """
        Add a formatted paragraph to the document
        
        Args:
            para_data: Paragraph data with runs and formatting
        """
        # Create paragraph
        paragraph = self.document.add_paragraph()
        
        # Set alignment
        alignment_map = {
            'left': WD_PARAGRAPH_ALIGNMENT.LEFT,
            'center': WD_PARAGRAPH_ALIGNMENT.CENTER,
            'right': WD_PARAGRAPH_ALIGNMENT.RIGHT,
            'justify': WD_PARAGRAPH_ALIGNMENT.JUSTIFY
        }
        paragraph.alignment = alignment_map.get(
            para_data.get('alignment', 'left'),
            WD_PARAGRAPH_ALIGNMENT.LEFT
        )
        
        # Add runs with formatting
        runs = para_data.get('runs', [])
        
        for run_data in runs:
            text = run_data.get('text', '')
            
            # Add run
            run = paragraph.add_run(text + ' ')
            
            # Apply formatting
            if run_data.get('bold', False):
                run.bold = True
            
            if run_data.get('italic', False):
                run.italic = True
            
            # Set font size
            font_size = run_data.get('font_size', 12)
            run.font.size = Pt(font_size)
            run.font.name = 'Arial'
    
    def create_document_from_text(self, text: str, output_path: str) -> str:
        """
        Create a simple Word document from plain text
        
        Args:
            text: Plain text content
            output_path: Path where to save the document
            
        Returns:
            Path to the created document
        """
        self.document = Document()
        
        # Split into paragraphs
        paragraphs = text.split('\n\n')
        
        for para_text in paragraphs:
            if para_text.strip():
                self.document.add_paragraph(para_text.strip())
        
        self.document.save(output_path)
        
        return output_path


if __name__ == "__main__":
    # Test the generator
    generator = WordDocumentGenerator()
    print("Word Document Generator module loaded successfully!")