"""
Image to Word Converter - GUI Application
Main application with Tkinter interface
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import os
import threading
from datetime import datetime

from ocr_processor import OCRProcessor
from word_generator import WordDocumentGenerator


class ImageToWordConverter:
    """Main GUI application for Image to Word conversion"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Image to Word Converter (MVP)")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Initialize processors
        self.ocr_processor = OCRProcessor()
        self.word_generator = WordDocumentGenerator()
        
        # Variables
        self.input_image_path = None
        self.output_docx_path = None
        self.ocr_result = None
        
        # Setup UI
        self._create_ui()
        
    def _create_ui(self):
        """Create the user interface"""
        
        # Configure styles
        style = ttk.Style()
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Action.TButton', font=('Arial', 10))
        
        # Main container
        main_container = ttk.Frame(self.root, padding="10")
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for responsive layout
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(0, weight=0)  # Title
        main_container.rowconfigure(1, weight=0)  # Input
        main_container.rowconfigure(2, weight=1)  # Preview (expandable)
        main_container.rowconfigure(3, weight=2)  # Processing (highly expandable)
        main_container.rowconfigure(4, weight=0)  # Status bar
        
        # Title
        title_label = ttk.Label(
            main_container,
            text="Image to Word Converter",
            style='Title.TLabel'
        )
        title_label.grid(row=0, column=0, pady=(0, 20), sticky=tk.W)
        
        # Input section
        input_frame = ttk.LabelFrame(main_container, text="Input Image", padding="10")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        input_frame.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="Image File:").grid(row=0, column=0, sticky=tk.W)
        self.input_path_var = tk.StringVar(value="No file selected")
        ttk.Label(
            input_frame,
            textvariable=self.input_path_var,
            foreground='gray'
        ).grid(row=0, column=1, sticky=tk.W, padx=10)
        
        ttk.Button(
            input_frame,
            text="Browse Image",
            command=self.browse_image,
            style='Action.TButton'
        ).grid(row=0, column=2, padx=5)
        
        # Preview section
        preview_frame = ttk.LabelFrame(main_container, text="Image Preview", padding="10")
        preview_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)
        
        self.preview_label = ttk.Label(preview_frame, text="No image loaded")
        self.preview_label.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Processing section
        process_frame = ttk.Frame(main_container, padding="10")
        process_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        process_frame.columnconfigure(0, weight=1)
        process_frame.rowconfigure(0, weight=0)  # Buttons
        process_frame.rowconfigure(1, weight=0)  # Progress label
        process_frame.rowconfigure(2, weight=0)  # Progress bar
        process_frame.rowconfigure(3, weight=1)  # Output text (expandable)
        process_frame.rowconfigure(4, weight=0)  # Save button
        
        # Process button
        button_container = ttk.Frame(process_frame)
        button_container.grid(row=0, column=0, pady=5, sticky=tk.W)
        
        self.process_btn = ttk.Button(
            button_container,
            text="Convert to Word",
            command=self.process_image,
            style='Action.TButton',
            state='disabled'
        )
        self.process_btn.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_container,
            text="Clear",
            command=self.clear_all,
            style='Action.TButton'
        ).pack(side=tk.LEFT, padx=5)
        
        # Progress and status
        self.progress_var = tk.StringVar(value="Ready")
        ttk.Label(
            process_frame,
            textvariable=self.progress_var,
            font=('Arial', 10)
        ).grid(row=1, column=0, pady=5, sticky=tk.W)
        
        self.progress_bar = ttk.Progressbar(
            process_frame,
            mode='indeterminate'
        )
        self.progress_bar.grid(row=2, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Output preview
        output_frame = ttk.LabelFrame(process_frame, text="Extracted Text Preview", padding="10")
        output_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=('Arial', 10)
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Save section
        save_frame = ttk.Frame(process_frame)
        save_frame.grid(row=4, column=0, pady=5, sticky=tk.W)
        
        self.save_btn = ttk.Button(
            save_frame,
            text="Save as Word Document",
            command=self.save_document,
            style='Action.TButton',
            state='disabled'
        )
        self.save_btn.pack()
        
        # Status bar
        status_frame = ttk.Frame(main_container)
        status_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        status_frame.columnconfigure(0, weight=1)
        
        self.status_var = tk.StringVar(value="Ready to process images")
        ttk.Label(
            status_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        ).pack(fill=tk.X)
        
    def browse_image(self):
        """Browse and select an image file"""
        file_path = filedialog.askopenfilename(
            title="Select Image File",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                ("All Files", "*.*")
            ]
        )
        
        if file_path:
            self.input_image_path = file_path
            self.input_path_var.set(os.path.basename(file_path))
            self.status_var.set(f"Loaded: {os.path.basename(file_path)}")
            self.process_btn['state'] = 'normal'
            
            # Show preview
            self._show_preview(file_path)
    
    def _show_preview(self, image_path):
        """Show image preview"""
        try:
            # Load and resize image
            image = Image.open(image_path)
            
            # Calculate resize to fit in preview (max 400x300)
            max_width, max_height = 400, 300
            image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(image)
            
            # Update label
            self.preview_label.configure(image=photo, text="")
            self.preview_label.image = photo  # Keep reference
            
        except Exception as e:
            messagebox.showerror("Preview Error", f"Could not load image preview: {str(e)}")
    
    def process_image(self):
        """Process the image with OCR"""
        if not self.input_image_path:
            messagebox.showwarning("No Image", "Please select an image first")
            return
        
        # Disable buttons
        self.process_btn['state'] = 'disabled'
        self.save_btn['state'] = 'disabled'
        
        # Clear output
        self.output_text.delete(1.0, tk.END)
        
        # Start processing in thread
        thread = threading.Thread(target=self._process_thread)
        thread.daemon = True
        thread.start()
    
    def _process_thread(self):
        """Processing thread to avoid blocking UI"""
        try:
            # Update status
            self.progress_var.set("Preprocessing image...")
            self.progress_bar.start()
            
            # Preprocess
            self.ocr_processor.preprocess_image(self.input_image_path)
            
            # Extract text
            self.progress_var.set("Extracting text with OCR...")
            self.ocr_result = self.ocr_processor.extract_text_with_formatting(
                self.ocr_processor.preprocessed_image
            )
            
            # Display results
            self.progress_var.set("Processing complete!")
            self.progress_bar.stop()
            
            # Update UI in main thread
            self.root.after(0, self._display_results)
            
        except Exception as e:
            self.progress_bar.stop()
            self.progress_var.set("Error occurred")
            messagebox.showerror("Processing Error", f"Error during OCR: {str(e)}")
            self.process_btn['state'] = 'normal'
    
    def _display_results(self):
        """Display OCR results in the text area"""
        if not self.ocr_result:
            return
        
        # Clear text area
        self.output_text.delete(1.0, tk.END)
        
        # Display extracted text
        paragraphs = self.ocr_result.get('paragraphs', [])
        
        for para in paragraphs:
            text = para.get('text', '').strip()
            if text:
                self.output_text.insert(tk.END, text + '\n\n')
        
        # Update status
        para_count = len(paragraphs)
        self.status_var.set(f"Extraction complete: {para_count} paragraphs found")
        
        # Enable save button
        self.save_btn['state'] = 'normal'
        self.process_btn['state'] = 'normal'
    
    def save_document(self):
        """Save the extracted text as a Word document"""
        if not self.ocr_result:
            messagebox.showwarning("No Data", "Please process an image first")
            return
        
        # Ask for save location
        file_path = filedialog.asksaveasfilename(
            title="Save Word Document",
            defaultextension=".docx",
            filetypes=[("Word Document", "*.docx"), ("All Files", "*.*")],
            initialfile=f"converted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
        )
        
        if file_path:
            try:
                # Generate Word document
                self.progress_var.set("Generating Word document...")
                self.word_generator.create_document(self.ocr_result, file_path)
                
                self.output_docx_path = file_path
                self.progress_var.set("Document saved successfully!")
                self.status_var.set(f"Saved: {os.path.basename(file_path)}")
                
                # Show success message
                result = messagebox.askyesno(
                    "Success",
                    f"Document saved successfully!\n\n{file_path}\n\nDo you want to open the folder?",
                    icon='info'
                )
                
                if result:
                    # Open folder
                    import subprocess
                    import platform
                    
                    folder = os.path.dirname(file_path)
                    if platform.system() == 'Windows':
                        os.startfile(folder)
                    elif platform.system() == 'Darwin':  # macOS
                        subprocess.Popen(['open', folder])
                    else:  # Linux
                        subprocess.Popen(['xdg-open', folder])
                
            except Exception as e:
                messagebox.showerror("Save Error", f"Error saving document: {str(e)}")
    
    def clear_all(self):
        """Clear all data and reset the application"""
        self.input_image_path = None
        self.output_docx_path = None
        self.ocr_result = None
        
        self.input_path_var.set("No file selected")
        self.progress_var.set("Ready")
        self.status_var.set("Ready to process images")
        
        self.output_text.delete(1.0, tk.END)
        self.preview_label.configure(image='', text="No image loaded")
        
        self.process_btn['state'] = 'disabled'
        self.save_btn['state'] = 'disabled'


def main():
    """Main entry point"""
    root = tk.Tk()
    app = ImageToWordConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()