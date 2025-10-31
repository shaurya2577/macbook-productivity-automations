# MacBook Pro Productivity Automation Suite

AI-powered productivity tools for Berkeley students, researchers, and professionals. This suite includes 5 specialized automation apps that leverage local LLMs (Ollama) to maximize productivity across academics, research, and startup work.

## 🚀 Quick Start

### 1. Install Ollama and AI Model

```bash
# Install Ollama
brew install ollama

# Download the AI model (4.7GB, optimized for M4 Pro)
ollama pull llama3.1:8b

# Start Ollama service
ollama serve
```

### 2. Choose Your Apps

Each app is independent and can be run separately:

- **📋 Task Manager** - AI-powered task prioritization and Notion sync
- **📄 Document Processor** - PDF summarization, OCR, and citation extraction
- **💬 Communication Assistant** - Email drafting, meeting summaries, and templates
- **🧠 Research & Learning** - Math solver, flashcard generator, and paper recommendations
- **📊 Data & Lab Assistant** - Statistical analysis, visualization, and lab protocol checking

### 3. Run Any App

```bash
# Navigate to any app directory
cd 5-project-task-manager
python3 app.py

# Or run setup for any app
./setup.sh
```

## 📱 Available Apps

### 1. Smart Project & Task Manager
**Location**: `5-project-task-manager/`

AI-powered task management with intelligent prioritization across CS, lab work, Health Engine, and personal activities.

**Features**:
- Quick task capture from menu bar
- AI categorization and prioritization
- Notion integration for cross-device sync
- Daily productivity summaries
- Background synchronization

**Perfect for**: Managing multiple projects, coursework, and startup activities

### 2. Document Processor & Note-Taking
**Location**: `1-document-processor/`

AI-powered document processing with PDF summarization, OCR, and citation extraction.

**Features**:
- PDF text extraction and summarization
- OCR for handwritten lab notes
- Citation extraction and formatting
- Notion integration for document storage
- Recent documents tracking

**Perfect for**: Research papers, lab notes, and academic document processing

### 3. Communication & Meeting Assistant
**Location**: `3-communication-assistant/`

AI-powered communication tool for drafting emails, processing meeting notes, and managing professional communications.

**Features**:
- AI email and message drafting
- Meeting note processing and summarization
- Communication templates
- Follow-up message generation
- Notion integration for meeting storage

**Perfect for**: Professional communications, team meetings, and academic correspondence

### 4. Research & Learning Assistant
**Location**: `4-research-learning-assistant/`

AI-powered learning tool for math problem solving, concept explanation, and research paper recommendations.

**Features**:
- Step-by-step math problem solving
- Concept explanation with examples
- Flashcard generation from notes
- Research paper recommendations
- Study session creation

**Perfect for**: Linear algebra, CS coursework, and research paper discovery

### 5. Data Analysis & Lab Work Assistant
**Location**: `7-data-lab-analyzer/`

AI-powered data analysis tool for statistical analysis, visualization, and lab protocol checking.

**Features**:
- Data file analysis (CSV, Excel, JSON)
- Automated visualization generation
- Lab protocol safety checking
- Experiment logging and organization
- Statistical analysis and insights

**Perfect for**: Bioengineering lab work, data analysis, and research experiments

## 🛠️ System Requirements

### Hardware
- **MacBook Pro M4** (recommended)
- **RAM**: 24GB+ (for optimal AI model performance)
- **Storage**: 10GB+ free space

### Software
- **macOS**: 12.0+ (Monterey or later)
- **Python**: 3.10+
- **Ollama**: Latest version
- **Homebrew**: For package management

## 📦 Installation Guide

### 1. Install System Dependencies

```bash
# Install Homebrew (if not already installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.10+
brew install python@3.10

# Install Ollama
brew install ollama

# Install Tesseract OCR (for Document Processor)
brew install tesseract
```

### 2. Download AI Model

```bash
# Start Ollama service
ollama serve

# Download the recommended model (4.7GB)
ollama pull llama3.1:8b

# Verify installation
ollama list
```

### 3. Set Up Notion Integration

1. **Create Notion Integration**:
   - Go to https://www.notion.so/my-integrations
   - Click "New integration"
   - Name it "Productivity Suite"
   - Copy the API key

2. **Create Required Databases**:
   - **Tasks Database**: For task management
   - **Meetings Database**: For meeting notes
   - **Research Database**: For research materials
   - **Documents Database**: For processed documents

3. **Configure Each App**:
   - Edit `config.yaml` in each app directory
   - Add your Notion API key and database IDs

### 4. Run Setup Scripts

```bash
# Run setup for any app
cd 5-project-task-manager
./setup.sh

# Or run all setups
for app in */; do
  cd "$app"
  ./setup.sh
  cd ..
done
```

## 🔧 Configuration

### Ollama Configuration

The apps use Ollama as the primary AI provider. Configure in `config.yaml`:

```yaml
llm:
  primary: 'ollama'
  model: 'llama3.1:8b'
  fallback_enabled: false
  openai_api_key: ''  # Optional fallback
  anthropic_api_key: ''  # Optional fallback
```

### Notion Configuration

Each app requires Notion database IDs. Configure in `config.yaml`:

```yaml
notion:
  api_key: 'your_notion_api_key'
  databases:
    tasks: 'your_tasks_database_id'
    meetings: 'your_meetings_database_id'
    research: 'your_research_database_id'
    documents: 'your_documents_database_id'
```

### App Configuration

Customize app behavior in `config.yaml`:

```yaml
apps:
  auto_start: false  # Start apps on login
  check_updates: true  # Check for updates
  log_level: 'INFO'  # Logging level

shortcuts:
  global_hotkey: 'Cmd+Shift+A'  # Global hotkey
  quick_capture: 'Cmd+Shift+Q'  # Quick capture
```

## 🚀 Usage

### Starting Apps

```bash
# Start any app
cd 5-project-task-manager
python3 app.py

# Start multiple apps (in separate terminals)
cd 1-document-processor && python3 app.py &
cd 3-communication-assistant && python3 app.py &
```

### Menu Bar Interface

Each app appears in your menu bar with a unique icon:
- 📋 Task Manager
- 📄 Document Processor
- 💬 Communication Assistant
- 🧠 Research & Learning
- 📊 Data & Lab Assistant

### Global Hotkeys

- **Cmd+Shift+A**: Quick access to all apps
- **Cmd+Shift+Q**: Quick capture (task/document)

## 🔒 Privacy & Security

### Local Processing
- All AI processing happens locally on your MacBook
- No data is sent to external services
- Complete privacy for sensitive academic and business data

### Data Storage
- Local storage for all app data
- Optional Notion sync for cross-device access
- Encrypted local files for sensitive data

### Security Features
- Local LLM processing (Ollama)
- No external API calls (unless configured)
- Secure local file storage
- Optional cloud sync with your own Notion

## 🐛 Troubleshooting

### Common Issues

#### Ollama Not Running
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama if not running
ollama serve
```

#### Model Not Found
```bash
# List installed models
ollama list

# Download model if missing
ollama pull llama3.1:8b
```

#### Python Dependencies
```bash
# Install missing dependencies
pip3 install -r requirements.txt

# Or reinstall all dependencies
pip3 install --upgrade -r requirements.txt
```

#### Notion Integration
- Verify API key is correct
- Check database IDs are valid
- Ensure integration has access to databases

### Performance Optimization

#### For M4 Pro 24GB RAM
- **Recommended Model**: `llama3.1:8b` (4.7GB)
- **Alternative Models**: `mistral:7b` (4.1GB), `codellama:7b` (3.8GB)
- **Memory Usage**: ~6GB for AI model, ~2GB for apps

#### For Older MacBooks
- Use smaller models: `llama3.1:7b` (3.8GB)
- Close other applications when using AI features
- Consider using cloud APIs as fallback

## 📚 Documentation

Each app has detailed documentation:

- [Task Manager README](5-project-task-manager/README.md)
- [Document Processor README](1-document-processor/README.md)
- [Communication Assistant README](3-communication-assistant/README.md)
- [Research & Learning README](4-research-learning-assistant/README.md)
- [Data & Lab Assistant README](7-data-lab-analyzer/README.md)

## 🤝 Support

### Getting Help
1. Check the app-specific README files
2. Review the troubleshooting section
3. Check Ollama and Python installation
4. Verify Notion configuration

### Contributing
- Each app is independent and can be modified
- Shared utilities are in `shared_utils/`
- Configuration is centralized in `config.yaml`

## 📄 License

This project is for educational and personal use. Please respect the terms of service for:
- Ollama and local AI models
- Notion API
- Python packages and dependencies

## 🎯 Next Steps

1. **Choose Your Apps**: Start with the apps most relevant to your workflow
2. **Configure Notion**: Set up your databases and API keys
3. **Test AI Features**: Try the AI-powered features with sample data
4. **Customize**: Adjust settings and preferences for your needs
5. **Integrate**: Use the apps together for maximum productivity

---

**Built for Berkeley students, researchers, and professionals who want to maximize productivity with AI-powered automation.**
