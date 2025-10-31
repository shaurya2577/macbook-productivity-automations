# Communication & Meeting Assistant

AI-powered communication tool for drafting emails, processing meeting notes, and managing professional communications. Perfect for Berkeley students managing academic and startup communications.

## Features

- **AI Email Drafting**: Generate professional emails with appropriate tone and context
- **Message Templates**: Quick access to common communication templates
- **Meeting Note Processing**: Extract key points, action items, and decisions from meeting notes
- **Follow-up Generation**: Create appropriate follow-up messages for meetings and conversations
- **Notion Integration**: Save important communications to Notion for tracking
- **Communication History**: Track and access recently generated communications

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
   - Name it "Communication Assistant"
   - Copy the API key

2. Create Notion databases:
   - **Meetings Database**: Create a database with these properties:
     - Title (Title)
     - Date (Date)
     - Summary (Rich Text)
     - Attendees (Multi-select)
     - Action Items (Rich Text)

3. Update `config.yaml`:
   ```yaml
   notion:
     api_key: "your_notion_api_key_here"
     databases:
       meetings: "your_meetings_database_id"
   ```

### 4. Run the Application

```bash
python3 app.py
```

## Usage

### Menu Bar Interface

The app appears in your menu bar as 💬. Click to access:

- **Draft Email**: Generate professional emails
- **Draft Message**: Create messages for Slack, Teams, etc.
- **Process Meeting Notes**: Extract key information from meeting notes
- **Generate Follow-up**: Create follow-up messages
- **Templates**: View available communication templates
- **Recent Communications**: Access recently generated content
- **Save to Notion**: Save communications to Notion

### Communication Types

#### Email Drafting
- Professional emails to professors
- Team communications
- Meeting requests
- Follow-up messages
- Project updates

#### Message Drafting
- Slack team updates
- Quick status messages
- Meeting summaries
- Project announcements
- Urgent communications

#### Meeting Processing
- Extract key decisions
- Identify action items
- Generate summaries
- Create follow-up tasks
- Track commitments

### AI Features

The app uses local AI (Ollama) to:

1. **Context-Aware Drafting**: Understand the situation and generate appropriate communications
2. **Tone Adjustment**: Match the tone to the recipient and context
3. **Action Item Extraction**: Identify and format action items from meetings
4. **Professional Formatting**: Ensure proper email and message formatting
5. **Follow-up Generation**: Create appropriate follow-up messages

### Communication Templates

Built-in templates for common scenarios:

- **Email to Professor**: Formal academic communication
- **Team Update**: Project status and progress updates
- **Meeting Request**: Scheduling and agenda setting
- **Follow-up Email**: Post-meeting communication
- **Project Status**: Regular progress reports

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
    meetings: 'your_database_id'

apps:
  auto_start: false
  check_updates: true
```

## Use Cases

### Academic Communications
- Email professors about coursework
- Request meeting times for office hours
- Follow up on assignments and projects
- Communicate with research advisors

### Health Engine Startup
- Team status updates
- Meeting summaries and action items
- Project milestone communications
- Stakeholder updates

### Lab Work
- Lab meeting notes processing
- Research progress updates
- Collaboration communications
- Experiment result sharing

## Tips for Best Results

### Email Drafting
- Provide clear context about the situation
- Mention the recipient and relationship
- Specify the purpose and desired outcome
- Include relevant background information

### Meeting Processing
- Include all key discussion points
- Note decisions and commitments
- Mention action items and deadlines
- Include participant names when relevant

### Follow-up Generation
- Describe the original meeting or conversation
- Mention key outcomes and decisions
- Specify next steps and deadlines
- Include relevant context and relationships

## Troubleshooting

### AI Generation Issues
- Ensure Ollama is running: `ollama serve`
- Check if model is installed: `ollama list`
- Test connection: `curl http://localhost:11434/api/tags`

### Notion Integration
- Verify API key is correct
- Ensure database IDs are correct
- Check that integration has access to databases

### Performance
- First AI request may be slow (model loading)
- Subsequent requests are much faster
- Large meeting notes may take longer to process

## Privacy

- All AI processing happens locally on your MacBook
- No communications are sent to external services
- Only stored locally and optionally in your Notion
- Complete privacy for sensitive academic and business communications
