# Document Processor & Note-Taking

AI-powered document processing with PDF summarization, OCR, and citation extraction. Perfect for research papers, lab notes, and academic documents.

## Features

- **PDF Processing**: Extract and summarize text from PDF documents
- **OCR Support**: Convert handwritten lab notes and images to text
- **AI Summarization**: Generate intelligent summaries of research papers
- **Citation Extraction**: Automatically extract and format citations
- **Notion Integration**: Save processed documents to Notion databases
- **Recent Documents**: Track and access recently processed files

## Setup

### 1. Install Dependencies

```bash
# Run the setup script
./setup.sh
```

### 2. Install System Dependencies

```bash
# Install Tesseract OCR (for image text extraction)
brew install tesseract

# Install Ollama and AI model
brew install ollama
ollama pull llama3.1:8b
ollama serve
```

### 3. Configure Notion Integration

1. Create a Notion integration:
   - Go to https://www.notion.so/my-integrations
   - Click "New integration"
   - Name it "Document Processor"
   - Copy the API key

2. Create Notion databases:
   - **Research Database**: Create a database with these properties:
     - Title (Title)
     - Date (Date)
     - Source (Rich Text)
     - Tags (Multi-select)
     - Content (Rich Text)

3. Update `config.yaml`:
   ```yaml
   notion:
     api_key: "your_notion_api_key_here"
     databases:
       research: "your_research_database_id"
   ```

### 4. Run the Application

```bash
python3 app.py
```

## Usage

### Menu Bar Interface

The app appears in your menu bar as 📄. Click to access:

- **Process PDF**: Upload and summarize PDF documents
- **Process Image**: Extract text from images using OCR
- **Summarize Text**: Paste and summarize any text
- **Extract Citations**: Extract citations from academic text
- **Recent Documents**: View recently processed files
- **Save to Notion**: Save documents to Notion

### Supported File Types

- **PDF**: Research papers, lab reports, academic documents
- **Images**: Handwritten notes, scanned documents, photos
- **Text**: Any copied text from web pages, documents, etc.

### AI Features

The app uses local AI (Ollama) to:

1. **Summarize Documents**: Extract key points and conclusions
2. **Extract Citations**: Find and format academic references
3. **Categorize Content**: Identify document types and topics
4. **Generate Insights**: Provide research-relevant analysis

### Document Processing Workflow

1. **Upload/Select File**: Choose PDF or image file
2. **AI Processing**: Extract text and generate summary
3. **Review Results**: Check summary and extracted citations
4. **Save to Notion**: Store processed document for future reference

## Configuration

Edit `config.yaml` to customize:

```yaml
llm:
  primary: 'ollama'
  model: 'llama3.1:8b'
  fallback_enabled: false

notion:
  api_key: 'your_api_key'
  databases:
    research: 'your_database_id'

apps:
  auto_start: false
  check_updates: true
```

## Use Cases

### Research Papers
- Upload PDF research papers
- Get AI-generated summaries
- Extract all citations automatically
- Save to Notion for literature review

### Lab Notes
- Take photos of handwritten lab notes
- Convert to digital text using OCR
- Generate summaries of key findings
- Track experiments in Notion

### Academic Documents
- Process lecture slides and handouts
- Extract key concepts and formulas
- Create searchable digital archive
- Organize by course and topic

## Troubleshooting

### OCR Issues
- Ensure Tesseract is installed: `brew install tesseract`
- Use high-quality, well-lit images
- Try different image formats (PNG, JPG, TIFF)

### PDF Processing
- Some PDFs may be image-based (scanned documents)
- Use OCR processing for image-based PDFs
- Ensure PDF is not password-protected

### Performance
- Large documents may take longer to process
- AI processing uses local resources
- Consider breaking very large documents into sections

## Privacy

- All processing happens locally on your MacBook
- No documents are sent to external services
- OCR and AI analysis are completely private
- Documents are only stored locally and optionally in your Notion

## Tips for Best Results

### PDF Processing
- Use text-based PDFs for best results
- For scanned PDFs, use image processing instead
- Break large documents into smaller sections

### OCR Processing
- Use high-resolution images (300+ DPI)
- Ensure good contrast and lighting
- Straighten images before processing
- Use clear, readable handwriting

### AI Summarization
- Provide context about document type
- Include relevant background information
- Review and edit AI-generated summaries
- Use specific prompts for better results
