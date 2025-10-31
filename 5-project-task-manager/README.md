# Smart Project & Task Manager

AI-powered task management with Notion integration for Berkeley students. Features intelligent prioritization, automatic categorization, and seamless sync across devices.

## Features

- **Quick Task Capture**: Add tasks instantly from the menu bar
- **AI Prioritization**: Automatically categorize and prioritize tasks across CS, lab work, Health Engine, and personal activities
- **Smart Categorization**: Automatically sorts tasks by domain (Computer Science, Linear Algebra, Bioengineering, Health Engine, Personal)
- **Notion Integration**: Sync tasks with Notion for cross-device access
- **Daily Summaries**: AI-generated daily productivity insights
- **Background Sync**: Automatic synchronization with Notion every 5 minutes

## Setup

### 1. Install Dependencies

```bash
# Run the setup script
./setup.sh
```

### 2. Install Ollama and AI Model

```bash
# Install Ollama (if not already installed)
brew install ollama

# Download the AI model (4.7GB)
ollama pull llama3.1:8b

# Start Ollama service
ollama serve
```

### 3. Configure Notion Integration

1. Create a Notion integration:
   - Go to https://www.notion.so/my-integrations
   - Click "New integration"
   - Name it "Task Manager"
   - Copy the API key

2. Create Notion databases:
   - **Tasks Database**: Create a database with these properties:
     - Name (Title)
     - Category (Select: CS, Lab, Health Engine, Personal, Linear Algebra)
     - Priority (Select: High, Medium, Low)
     - Status (Select: To Do, In Progress, Done)
     - Due Date (Date)
     - Description (Rich Text)

3. Update `config.yaml`:
   ```yaml
   notion:
     api_key: "your_notion_api_key_here"
     databases:
       tasks: "your_tasks_database_id"
   ```

### 4. Run the Application

```bash
python3 app.py
```

## Usage

### Menu Bar Interface

The app appears in your menu bar as 📋. Click to access:

- **Quick Add Task**: Add new tasks instantly
- **View Today's Tasks**: See all pending tasks
- **AI Prioritize**: Let AI categorize and prioritize your tasks
- **Daily Summary**: Get AI-generated productivity insights
- **Sync with Notion**: Manually sync with Notion
- **Settings**: Configure the app

### AI Features

The app uses local AI (Ollama) to:

1. **Categorize Tasks**: Automatically assign categories based on content
2. **Prioritize Work**: Suggest priority levels considering your workload
3. **Generate Summaries**: Provide daily productivity insights
4. **Suggest Deadlines**: Recommend due dates based on task complexity

### Task Categories

- **CS**: Computer Science coursework and projects
- **Lab**: Bioengineering lab work and experiments
- **Health Engine**: Startup acceleration program activities
- **Linear Algebra**: Math coursework and assignments
- **Personal**: Personal tasks and activities

## Configuration

Edit `config.yaml` to customize:

```yaml
llm:
  primary: 'ollama'  # or 'openai', 'anthropic'
  model: 'llama3.1:8b'
  fallback_enabled: false

notion:
  api_key: 'your_api_key'
  databases:
    tasks: 'your_database_id'

apps:
  auto_start: false
  check_updates: true
```

## Troubleshooting

### Ollama Issues
- Ensure Ollama is running: `ollama serve`
- Check if model is installed: `ollama list`
- Test connection: `curl http://localhost:11434/api/tags`

### Notion Issues
- Verify API key is correct
- Ensure database IDs are correct
- Check that integration has access to databases

### Performance
- The app uses ~6GB RAM for the AI model
- First AI request may be slow (model loading)
- Subsequent requests are much faster

## Privacy

- All AI processing happens locally on your MacBook
- No data is sent to external services
- Tasks are stored locally and optionally synced to your Notion

## Support

For issues or feature requests, check the shared utilities in `../shared_utils/` or create an issue in the project repository.
