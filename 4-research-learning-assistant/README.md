# Research & Learning Assistant

AI-powered learning tool for math problem solving, concept explanation, flashcard generation, and research paper recommendations. Perfect for Berkeley students studying computer science, linear algebra, and bioengineering.

## Features

- **Math Problem Solver**: Step-by-step solutions for linear algebra, calculus, and CS math
- **Concept Explainer**: Detailed explanations of complex concepts with examples
- **Flashcard Generator**: Create study cards from lecture notes and textbooks
- **Research Paper Recommender**: Find relevant academic papers and resources
- **Study Session Creator**: Generate practice questions and study materials
- **Notion Integration**: Save study materials and progress to Notion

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
   - Name it "Research & Learning Assistant"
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

The app appears in your menu bar as 🧠. Click to access:

- **Solve Math Problem**: Get step-by-step solutions
- **Explain Concept**: Detailed concept explanations
- **Generate Flashcards**: Create study cards from notes
- **Research Papers**: Get paper recommendations
- **Study Session**: Create practice questions and materials
- **Recent Sessions**: View recent study activities
- **Save to Notion**: Save study materials to Notion

### Learning Features

#### Math Problem Solver
- Linear algebra problems
- Calculus and differential equations
- Discrete mathematics
- Statistics and probability
- Computer science mathematics

#### Concept Explainer
- Complex algorithms and data structures
- Machine learning concepts
- Bioengineering principles
- Linear algebra concepts
- Research methodologies

#### Flashcard Generator
- Extract key concepts from lecture notes
- Generate question-answer pairs
- Create study materials for exams
- Organize information by topic
- Track learning progress

#### Research Paper Recommender
- Find relevant academic papers
- Discover key authors and journals
- Explore related research areas
- Stay updated with recent developments
- Build reading lists

#### Study Session Creator
- Generate practice questions
- Create study schedules
- Identify knowledge gaps
- Provide study strategies
- Track learning progress

### AI Features

The app uses local AI (Ollama) to:

1. **Step-by-Step Solutions**: Break down complex problems into manageable steps
2. **Conceptual Understanding**: Explain the "why" behind mathematical concepts
3. **Adaptive Learning**: Adjust explanations based on your level
4. **Research Insights**: Provide context and connections between topics
5. **Study Optimization**: Suggest effective learning strategies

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

### Linear Algebra Studies
- Solve matrix operations and transformations
- Understand eigenvalues and eigenvectors
- Practice with vector spaces and linear transformations
- Generate flashcards for key concepts
- Find research papers on linear algebra applications

### Computer Science Learning
- Algorithm analysis and complexity
- Data structure implementations
- Machine learning concepts
- Software engineering principles
- Research paper recommendations

### Bioengineering Research
- Mathematical modeling concepts
- Statistical analysis methods
- Research methodology explanations
- Literature review assistance
- Study material organization

## Tips for Best Results

### Math Problem Solving
- Provide clear problem statements
- Include any specific constraints or requirements
- Mention the course or textbook context
- Ask for step-by-step explanations

### Concept Explanation
- Be specific about the concept you want explained
- Mention your current level of understanding
- Ask for examples and applications
- Request related concepts to explore

### Flashcard Generation
- Use well-structured lecture notes
- Include key definitions and formulas
- Organize by topic or chapter
- Review and edit generated flashcards

### Research Recommendations
- Be specific about your research interests
- Mention your academic level
- Include any specific requirements
- Ask for recent papers and key authors

## Troubleshooting

### AI Generation Issues
- Ensure Ollama is running: `ollama serve`
- Check if model is installed: `ollama list`
- Test connection: `curl http://localhost:11434/api/tags`

### Math Problem Solving
- Some complex problems may require multiple steps
- AI may not handle very specialized or advanced topics
- Always verify mathematical solutions
- Use as a learning tool, not a replacement for understanding

### Performance
- First AI request may be slow (model loading)
- Subsequent requests are much faster
- Complex mathematical problems may take longer
- Consider breaking large problems into smaller parts

## Privacy

- All AI processing happens locally on your MacBook
- No study materials are sent to external services
- Complete privacy for sensitive academic work
- Only stored locally and optionally in your Notion
