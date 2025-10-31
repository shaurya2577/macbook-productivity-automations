#!/bin/bash

# Document Processor Setup Script
echo "🚀 Setting up Document Processor & Note-Taking..."

# Check if Python 3.10+ is installed
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
required_version="3.10"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 3.10+ required. Current version: $python_version"
    echo "Please install Python 3.10+ and try again."
    exit 1
fi

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

# Install Tesseract OCR
echo "🔍 Installing Tesseract OCR..."
if command -v brew &> /dev/null; then
    brew install tesseract
else
    echo "⚠️  Homebrew not found. Please install Tesseract OCR manually:"
    echo "   - macOS: brew install tesseract"
    echo "   - Ubuntu: sudo apt-get install tesseract-ocr"
    echo "   - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki"
fi

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "🦙 Ollama not found. Installing Ollama..."
    curl -fsSL https://ollama.ai/install.sh | sh
    echo "✅ Ollama installed. Please run 'ollama pull llama3.1:8b' to download the model."
else
    echo "✅ Ollama found"
fi

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/tags > /dev/null; then
    echo "🔄 Starting Ollama service..."
    ollama serve &
    sleep 5
fi

# Create sample config if it doesn't exist
if [ ! -f "config.yaml" ]; then
    echo "📝 Creating sample configuration..."
    python3 -c "
from shared_utils.config_handler import ConfigHandler
config = ConfigHandler()
config.create_sample_config()
print('✅ Sample config.yaml created')
"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Configure your Notion API key in config.yaml"
echo "2. Set up your Notion databases (research, documents)"
echo "3. Run 'ollama pull llama3.1:8b' to download the AI model"
echo "4. Run 'python3 app.py' to start the Document Processor"
echo ""
echo "For detailed setup instructions, see README.md"
