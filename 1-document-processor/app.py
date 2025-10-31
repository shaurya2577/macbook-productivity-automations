"""
Document Processor & Note-Taking - Menu Bar App
AI-powered document summarization, OCR, and research paper processing.
"""

import rumps
import sys
import os
import tempfile
import threading
from pathlib import Path
import json
from datetime import datetime

# Add shared utilities to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared_utils'))

from llm_client import LLMClient
from notion_client import NotionClient
from config_handler import ConfigHandler


class DocumentProcessorApp(rumps.App):
    def __init__(self):
        super(DocumentProcessorApp, self).__init__("DocAI", icon="📄")
        
        # Initialize clients
        self.config = ConfigHandler()
        self.llm = LLMClient()
        self.notion = NotionClient()
        
        # Menu structure
        self.menu = [
            "Process PDF",
            "Process Image",
            "Summarize Text",
            "Extract Citations",
            None,
            "Recent Documents",
            "Save to Notion",
            None,
            "Settings",
            "Quit"
        ]
        
        # Recent documents storage
        self.recent_docs = []
        self.load_recent_docs()
    
    @rumps.clicked("Process PDF")
    def process_pdf(self, _):
        """Process PDF document."""
        # Create file dialog
        window = rumps.Window(
            message="Select PDF file to process:",
            title="Process PDF",
            default_text="",
            ok="Process",
            cancel="Cancel",
            dimensions=(400, 100)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            file_path = response.text.strip()
            if file_path and os.path.exists(file_path):
                self._process_pdf_file(file_path)
            else:
                rumps.alert("File Not Found", "Please check the file path and try again.")
    
    @rumps.clicked("Process Image")
    def process_image(self, _):
        """Process image for OCR."""
        window = rumps.Window(
            message="Select image file to process:",
            title="Process Image",
            default_text="",
            ok="Process",
            cancel="Cancel",
            dimensions=(400, 100)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            file_path = response.text.strip()
            if file_path and os.path.exists(file_path):
                self._process_image_file(file_path)
            else:
                rumps.alert("File Not Found", "Please check the file path and try again.")
    
    @rumps.clicked("Summarize Text")
    def summarize_text(self, _):
        """Summarize pasted text."""
        window = rumps.Window(
            message="Paste text to summarize:",
            title="Summarize Text",
            default_text="",
            ok="Summarize",
            cancel="Cancel",
            dimensions=(500, 300)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            text = response.text.strip()
            if text:
                self._summarize_text(text)
    
    @rumps.clicked("Extract Citations")
    def extract_citations(self, _):
        """Extract citations from text."""
        window = rumps.Window(
            message="Paste text with citations to extract:",
            title="Extract Citations",
            default_text="",
            ok="Extract",
            cancel="Cancel",
            dimensions=(500, 300)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            text = response.text.strip()
            if text:
                self._extract_citations(text)
    
    @rumps.clicked("Recent Documents")
    def show_recent_docs(self, _):
        """Show recently processed documents."""
        if not self.recent_docs:
            rumps.alert("No Recent Documents", "Process some documents first!")
            return
        
        doc_list = "\n".join([f"• {doc['title']} ({doc['date']})" for doc in self.recent_docs[-10:]])
        
        window = rumps.Window(
            message=f"Recent Documents:\n\n{doc_list}",
            title="Recent Documents",
            ok="Close",
            dimensions=(500, 300)
        )
        window.run()
    
    @rumps.clicked("Save to Notion")
    def save_to_notion(self, _):
        """Save recent document to Notion."""
        if not self.recent_docs:
            rumps.alert("No Documents", "Process some documents first!")
            return
        
        # Show document selection
        doc_list = "\n".join([f"{i+1}. {doc['title']}" for i, doc in enumerate(self.recent_docs[-5:])])
        
        window = rumps.Window(
            message=f"Select document to save:\n\n{doc_list}\n\nEnter number:",
            title="Save to Notion",
            default_text="1",
            ok="Save",
            cancel="Cancel",
            dimensions=(400, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            try:
                doc_index = int(response.text.strip()) - 1
                if 0 <= doc_index < len(self.recent_docs):
                    self._save_doc_to_notion(self.recent_docs[doc_index])
                else:
                    rumps.alert("Invalid Selection", "Please enter a valid number.")
            except ValueError:
                rumps.alert("Invalid Input", "Please enter a number.")
    
    @rumps.clicked("Settings")
    def settings(self, _):
        """Open settings window."""
        window = rumps.Window(
            message="Document Processor Settings",
            title="Settings",
            ok="Close",
            dimensions=(400, 200)
        )
        window.run()
    
    def _process_pdf_file(self, file_path: str):
        """Process PDF file with AI summarization."""
        self.title = "📄 Processing..."
        
        thread = threading.Thread(target=self._run_pdf_processing, args=(file_path,))
        thread.daemon = True
        thread.start()
    
    def _run_pdf_processing(self, file_path: str):
        """Run PDF processing in background thread."""
        try:
            # Extract text from PDF
            text = self._extract_pdf_text(file_path)
            
            if not text.strip():
                rumps.alert("Error", "Could not extract text from PDF. The file might be image-based.")
                self.title = "📄"
                return
            
            # Generate summary
            summary = self._generate_document_summary(text, "PDF Document")
            
            # Extract citations
            citations = self._extract_citations_from_text(text)
            
            # Create document record
            doc_record = {
                'title': Path(file_path).stem,
                'type': 'PDF',
                'summary': summary,
                'citations': citations,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'file_path': file_path
            }
            
            self.recent_docs.append(doc_record)
            self.save_recent_docs()
            
            # Show results
            result_text = f"Summary:\n{summary}\n\nCitations Found: {len(citations)}\n"
            if citations:
                result_text += "\n".join([f"• {cite}" for cite in citations[:5]])
            
            window = rumps.Window(
                message=result_text,
                title="PDF Processing Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📄"
            
        except Exception as e:
            self.title = "📄"
            rumps.alert("Processing Error", f"Failed to process PDF: {str(e)}")
    
    def _process_image_file(self, file_path: str):
        """Process image file with OCR."""
        self.title = "📄 Processing..."
        
        thread = threading.Thread(target=self._run_image_processing, args=(file_path,))
        thread.daemon = True
        thread.start()
    
    def _run_image_processing(self, file_path: str):
        """Run image processing in background thread."""
        try:
            # Extract text using OCR
            text = self._extract_text_from_image(file_path)
            
            if not text.strip():
                rumps.alert("Error", "Could not extract text from image. Please try a clearer image.")
                self.title = "📄"
                return
            
            # Generate summary
            summary = self._generate_document_summary(text, "Image Document")
            
            # Create document record
            doc_record = {
                'title': Path(file_path).stem,
                'type': 'Image',
                'summary': summary,
                'text': text,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'file_path': file_path
            }
            
            self.recent_docs.append(doc_record)
            self.save_recent_docs()
            
            # Show results
            result_text = f"Extracted Text:\n{text[:500]}{'...' if len(text) > 500 else ''}\n\nSummary:\n{summary}"
            
            window = rumps.Window(
                message=result_text,
                title="Image Processing Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📄"
            
        except Exception as e:
            self.title = "📄"
            rumps.alert("Processing Error", f"Failed to process image: {str(e)}")
    
    def _summarize_text(self, text: str):
        """Summarize provided text."""
        self.title = "📄 Summarizing..."
        
        thread = threading.Thread(target=self._run_text_summarization, args=(text,))
        thread.daemon = True
        thread.start()
    
    def _run_text_summarization(self, text: str):
        """Run text summarization in background thread."""
        try:
            summary = self._generate_document_summary(text, "Text Document")
            
            # Create document record
            doc_record = {
                'title': f"Text Summary - {datetime.now().strftime('%H:%M')}",
                'type': 'Text',
                'summary': summary,
                'text': text,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_docs.append(doc_record)
            self.save_recent_docs()
            
            # Show results
            window = rumps.Window(
                message=f"Summary:\n{summary}",
                title="Text Summarization Complete",
                ok="Close",
                dimensions=(600, 300)
            )
            window.run()
            
            self.title = "📄"
            
        except Exception as e:
            self.title = "📄"
            rumps.alert("Summarization Error", f"Failed to summarize text: {str(e)}")
    
    def _extract_citations(self, text: str):
        """Extract citations from text."""
        self.title = "📄 Extracting..."
        
        thread = threading.Thread(target=self._run_citation_extraction, args=(text,))
        thread.daemon = True
        thread.start()
    
    def _run_citation_extraction(self, text: str):
        """Run citation extraction in background thread."""
        try:
            citations = self._extract_citations_from_text(text)
            
            if citations:
                citations_text = "\n".join([f"• {cite}" for cite in citations])
            else:
                citations_text = "No citations found."
            
            window = rumps.Window(
                message=f"Extracted Citations:\n\n{citations_text}",
                title="Citation Extraction Complete",
                ok="Close",
                dimensions=(500, 300)
            )
            window.run()
            
            self.title = "📄"
            
        except Exception as e:
            self.title = "📄"
            rumps.alert("Extraction Error", f"Failed to extract citations: {str(e)}")
    
    def _extract_pdf_text(self, file_path: str) -> str:
        """Extract text from PDF file."""
        try:
            import PyPDF2
            
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                
                return text
        except ImportError:
            rumps.alert("Missing Dependency", "Please install PyPDF2: pip install PyPDF2")
            return ""
        except Exception as e:
            print(f"Error extracting PDF text: {e}")
            return ""
    
    def _extract_text_from_image(self, file_path: str) -> str:
        """Extract text from image using OCR."""
        try:
            from PIL import Image
            import pytesseract
            
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            return text
        except ImportError:
            rumps.alert("Missing Dependencies", "Please install: pip install Pillow pytesseract")
            return ""
        except Exception as e:
            print(f"Error extracting text from image: {e}")
            return ""
    
    def _generate_document_summary(self, text: str, doc_type: str) -> str:
        """Generate AI summary of document."""
        system_prompt = """You are a research assistant helping a Berkeley student. 
Summarize academic documents clearly and concisely, highlighting key points, 
methodologies, and conclusions. Focus on actionable insights."""
        
        prompt = f"""Please summarize this {doc_type.lower()}:

{text[:3000]}  # Limit text length for API

Provide:
1. Key points and main arguments
2. Methodology (if applicable)
3. Conclusions and implications
4. Relevance to computer science, bioengineering, or research

Keep the summary concise but comprehensive."""
        
        return self.llm.generate(prompt, system_prompt, max_tokens=800)
    
    def _extract_citations_from_text(self, text: str) -> list:
        """Extract citations from text using AI."""
        system_prompt = """You are a citation extraction assistant. 
Extract all academic citations, references, and bibliography entries from the text.
Return only the citations, one per line."""
        
        prompt = f"""Extract all citations and references from this text:

{text[:2000]}

Return only the citations, one per line, in the format they appear in the text."""
        
        response = self.llm.generate(prompt, system_prompt, max_tokens=500)
        
        # Parse response into list
        citations = [line.strip() for line in response.split('\n') if line.strip()]
        return citations[:20]  # Limit to 20 citations
    
    def _save_doc_to_notion(self, doc_record: dict):
        """Save document record to Notion."""
        try:
            if not self.config.is_configured():
                rumps.alert("Configuration Required", 
                           "Please configure Notion API key and database IDs in settings.")
                return
            
            # Create research note in Notion
            notion_id = self.notion.create_research_note(
                title=doc_record['title'],
                content=doc_record['summary'],
                tags=[doc_record['type']],
                source=doc_record.get('file_path', '')
            )
            
            if notion_id:
                doc_record['notion_id'] = notion_id
                self.save_recent_docs()
                rumps.alert("Saved to Notion", f"Document '{doc_record['title']}' saved successfully!")
            else:
                rumps.alert("Save Failed", "Failed to save document to Notion.")
                
        except Exception as e:
            rumps.alert("Save Error", f"Failed to save to Notion: {str(e)}")
    
    def save_recent_docs(self):
        """Save recent documents to file."""
        try:
            with open('recent_docs.json', 'w') as f:
                json.dump(self.recent_docs, f, indent=2)
        except Exception as e:
            print(f"Error saving recent docs: {e}")
    
    def load_recent_docs(self):
        """Load recent documents from file."""
        try:
            if os.path.exists('recent_docs.json'):
                with open('recent_docs.json', 'r') as f:
                    self.recent_docs = json.load(f)
        except Exception as e:
            print(f"Error loading recent docs: {e}")
            self.recent_docs = []


if __name__ == "__main__":
    app = DocumentProcessorApp()
    app.run()
