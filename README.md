# Image to Word Converter (MVP)

A desktop application that converts scanned documents or images to editable Word format while preserving basic formatting like bold, italic, alignment, and paragraph structure.

## Features

- **Image Preprocessing**: Automatic denoising, thresholding, and deskewing for better OCR accuracy
- **OCR Processing**: Text extraction using Tesseract OCR with formatting detection
- **Formatting Preservation**:
  - Bold text detection (uppercase, title case, larger fonts)
  - Italic text detection
  - Font size detection
  - Paragraph alignment (left, center, right, justify)
  - Paragraph structure preservation
- **Word Document Generation**: Creates formatted .docx files with preserved formatting
- **User-friendly GUI**: Simple Tkinter-based interface with image preview

## Requirements

### System Requirements
- Python 3.8 or higher
- Tesseract OCR installed on your system

### Python Dependencies
- pytesseract
- opencv-python-headless
- Pillow
- numpy
- python-docx

## Installation

### 1. Install Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

**Windows:**
Download and install from: https://github.com/UB-Mannheim/tesseract/wiki

### 2. Install Python Dependencies

```bash
pip install pytesseract opencv-python-headless Pillow numpy python-docx
```

### 3. Download the Application

Extract all files to a directory:
- `image_to_word_converter.py` - Main GUI application
- `ocr_processor.py` - OCR processing module
- `word_generator.py` - Word document generation module
- `test_converter.py` - Command-line test script

## Usage

### GUI Application

Run the main application:

```bash
python image_to_word_converter.py
```

**Steps:**
1. Click "Browse Image" to select a JPG/PNG image
2. Preview the image in the application
3. Click "Convert to Word" to process the image
4. Review the extracted text in the preview area
5. Click "Save as Word Document" to save the formatted .docx file

### Command-Line Testing

For batch processing or testing:

```bash
python test_converter.py <image_path> [output_path]
```

**Examples:**
```bash
# Convert with auto-generated output name
python test_converter.py sample.jpg

# Convert with specific output name
python test_converter.py sample.jpg output.docx
```

## How It Works

### 1. Image Preprocessing
- Converts image to grayscale
- Applies denoising to reduce artifacts
- Uses adaptive thresholding for better text extraction
- Automatically deskews tilted images

### 2. OCR Processing
- Uses Tesseract OCR to extract text
- Detects text blocks and paragraphs
- Identifies formatting attributes:
  - **Bold**: Detected from uppercase text, title case, and larger font heights
  - **Italic**: Detected from text patterns
  - **Font Size**: Estimated from text height
  - **Alignment**: Detected from text position and length

### 3. Word Document Generation
- Creates .docx file using python-docx
- Applies detected formatting to text runs
- Preserves paragraph structure and alignment
- Uses Arial font for consistency

## Limitations (MVP Version)

- **Single-page documents only**: Multi-page support planned for future versions
- **English language**: Multi-language support planned for Phase 2
- **Clear text required**: Low-quality or handwritten text may have reduced accuracy
- **Basic formatting only**: Complex layouts (tables, columns) not supported in MVP
- **No equation support**: Mathematical equations planned for future versions

## Troubleshooting

### "Tesseract not found" error
- Ensure Tesseract is installed
- On Windows, add Tesseract to PATH or set path in code:
  ```python
  pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
  ```

### Low OCR accuracy
- Ensure image is high resolution (300 DPI recommended)
- Verify text is clear and not handwritten
- Try preprocessing the image externally before conversion

### GUI not opening
- Ensure tkinter is installed: `sudo apt-get install python3-tk` (Linux)
- Use the command-line test script as an alternative

## Project Structure

```
image-to-word-converter/
├── image_to_word_converter.py  # Main GUI application
├── ocr_processor.py            # OCR processing logic
├── word_generator.py           # Word document generation
├── test_converter.py           # CLI testing tool
├── README.md                   # This file
└── requirements.txt            # Python dependencies
```

## Future Enhancements (Planned)

### Phase 2
- Multi-page document support
- Multi-language OCR
- Table detection and preservation
- Advanced formatting (underline, strikethrough, colors)

### Phase 3
- Mathematical equation recognition
- Handwriting support
- Cloud integration
- Batch processing
- Custom OCR training

## Technical Details

### OCR Configuration
- PSM Mode: 6 (Uniform text block)
- Confidence threshold: 30%
- Preprocessing: Adaptive thresholding

### Formatting Detection Heuristics
- **Bold**: Uppercase text, title case, font height > 20px
- **Large headers**: Font height > 30px = 16pt
- **Medium headers**: Font height > 20px = 14pt
- **Centered text**: Short text (<50 chars) with bold formatting

### Word Document Settings
- Default font: Arial 12pt
- Standard page margins: 1 inch
- Paragraph spacing: Auto

## License

This project is provided as-is for educational and evaluation purposes.

## Credits

- **OCR Engine**: Tesseract OCR
- **Image Processing**: OpenCV
- **Document Generation**: python-docx
- **GUI Framework**: Tkinter

## Support

For issues or questions, please refer to the project documentation or contact the development team.

---

**Version**: 1.0.0 (MVP)  
**Last Updated**: January 2026