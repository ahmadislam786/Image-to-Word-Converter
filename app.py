"""
Streamlit App for Image-to-Word Converter
Convert images with text to Word documents using OCR
"""

import streamlit as st
from pathlib import Path
import tempfile
import os
from ocr_processor import OCRProcessor
from word_generator import WordDocumentGenerator

# Page configuration
st.set_page_config(
    page_title="Image to Word Converter",
    page_icon="📄",
    layout="wide"
)

# Title and description
st.title("📄 Image to Word Converter")
st.markdown("""
Convert images containing text into editable Word documents using OCR technology.
Simply upload an image and we'll extract the text and create a formatted Word document for you.
""")

# Sidebar configuration
st.sidebar.header("Settings")
st.sidebar.markdown("---")

# Create columns for better layout
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📷 Upload Image")
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=['jpg', 'jpeg', 'png', 'bmp', 'tiff'],
        help="Supported formats: JPG, PNG, BMP, TIFF"
    )

with col2:
    st.subheader("📊 Processing Settings")
    quality_level = st.select_slider(
        "OCR Quality Level",
        options=["Fast", "Balanced", "High Accuracy"],
        value="Balanced",
        help="Higher accuracy takes more time"
    )

# Main processing section
if uploaded_file is not None:
    st.markdown("---")
    
    # Display uploaded image
    st.subheader("Uploaded Image")
    st.image(uploaded_file, use_column_width="auto")
    
    # Process button
    if st.button("🚀 Extract Text & Generate Word Document", use_container_width=True):
        with st.spinner("Processing image..."):
            try:
                # Create temporary files
                with tempfile.TemporaryDirectory() as tmp_dir:
                    # Save uploaded image temporarily
                    image_path = os.path.join(tmp_dir, "uploaded_image.jpg")
                    with open(image_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    
                    # Initialize processors
                    ocr = OCRProcessor()
                    word_gen = WordDocumentGenerator()
                    
                    # Process image using complete pipeline
                    st.info("🔍 Preprocessing image...")
                    ocr_result = ocr.process_image(image_path)
                    
                    st.info("📝 Generating Word document...")
                    output_path = os.path.join(tmp_dir, "output.docx")
                    word_gen.create_document(ocr_result, output_path)
                    
                    # Read generated document for download
                    with open(output_path, "rb") as f:
                        doc_content = f.read()
                    
                    # Success message
                    st.success("✅ Document generated successfully!")
                    
                    # Display extracted text
                    st.subheader("📖 Extracted Text")
                    # Extract text from paragraphs
                    extracted_text = ' '.join([
                        para.get('text', '').strip() 
                        for para in ocr_result.get('paragraphs', [])
                    ])
                    st.text_area(
                        "Preview:",
                        value=extracted_text,
                        height=200,
                        disabled=True
                    )
                    
                    # Download button
                    st.download_button(
                        label="⬇️ Download Word Document",
                        data=doc_content,
                        file_name="extracted_text.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True
                    )
                    
                    # Statistics
                    st.markdown("---")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Character Count", len(extracted_text))
                    with col2:
                        st.metric("Word Count", len(extracted_text.split()))
                    with col3:
                        st.metric("Paragraph Count", len(ocr_result.get('paragraphs', [])))
                    
            except Exception as e:
                st.error(f"❌ Error processing image: {str(e)}")
                st.error("Please make sure the image contains readable text.")

else:
    st.info("👆 Upload an image to get started!")

# Footer
st.markdown("---")
st.markdown("""
### How it works:
1. **Upload** an image containing text
2. **Process** the image using advanced OCR technology
3. **Download** a formatted Word document with the extracted text

### Features:
- 🎯 High-accuracy text extraction with Tesseract OCR
- 🖼️ Automatic image preprocessing for better results
- 📝 Formatted Word document generation
- ⚡ Fast processing with quality preservation
""")

st.markdown("""
<div style='text-align: center; color: gray; font-size: 12px; margin-top: 30px;'>
Made with ❤️ using Streamlit | Image to Word Converter v1.0
</div>
""", unsafe_allow_html=True)
