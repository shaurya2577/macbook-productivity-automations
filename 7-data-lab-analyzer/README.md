# Data Analysis & Lab Work Assistant

AI-powered data analysis tool for statistical analysis, visualization, lab protocol checking, and experiment logging. Perfect for Berkeley bioengineering students and researchers.

## Features

- **Data File Analysis**: Analyze CSV, Excel, and JSON data files with AI insights
- **Automated Visualization**: Generate charts and graphs from your data
- **Lab Protocol Checker**: Review lab procedures for safety and completeness
- **Experiment Logging**: Structure and organize experiment data
- **Statistical Analysis**: Perform comprehensive statistical analysis
- **Notion Integration**: Save analyses and experiments to Notion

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
   - Name it "Data Analysis Assistant"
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

The app appears in your menu bar as 📊. Click to access:

- **Analyze Data File**: Upload and analyze data files
- **Generate Visualization**: Create charts and graphs
- **Check Lab Protocol**: Review lab procedures for safety
- **Log Experiment**: Structure experiment data
- **Statistical Analysis**: Perform statistical tests
- **Recent Analyses**: View recent data analyses
- **Save to Notion**: Save analyses to Notion

### Supported Data Formats

- **CSV**: Comma-separated values
- **Excel**: .xlsx and .xls files
- **JSON**: JavaScript Object Notation
- **Text**: Plain text data files

### Analysis Features

#### Data File Analysis
- Automatic data type detection
- Missing value identification
- Statistical summary generation
- Data quality assessment
- AI-powered insights and recommendations

#### Visualization Generation
- Automatic chart type selection
- Multiple plot layouts
- High-resolution image output
- Publication-ready figures
- Customizable styling

#### Lab Protocol Checking
- Safety hazard identification
- Missing procedure detection
- Equipment requirement verification
- Waste disposal procedure review
- Emergency procedure assessment

#### Experiment Logging
- Structured data organization
- Scientific report formatting
- Results and observations tracking
- Conclusion and next steps
- Research methodology documentation

#### Statistical Analysis
- Descriptive statistics
- Correlation analysis
- Missing value analysis
- Data distribution assessment
- Research application insights

### AI Features

The app uses local AI (Ollama) to:

1. **Data Insights**: Identify patterns and anomalies in your data
2. **Research Applications**: Suggest relevant research uses for your data
3. **Statistical Guidance**: Recommend appropriate statistical tests
4. **Lab Safety**: Identify potential safety issues in protocols
5. **Experiment Design**: Suggest improvements to experimental procedures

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

### Bioengineering Research
- Analyze experimental data from lab work
- Generate publication-ready visualizations
- Check lab protocols for safety compliance
- Log and organize research experiments
- Perform statistical analysis on results

### Data Science Projects
- Explore and analyze datasets
- Create visualizations for presentations
- Perform statistical hypothesis testing
- Generate data insights and recommendations
- Organize analysis results

### Lab Work Management
- Review and improve lab procedures
- Track experiment progress and results
- Ensure safety compliance
- Document research methodology
- Organize experimental data

## Tips for Best Results

### Data Analysis
- Use clean, well-formatted data files
- Include column headers and proper data types
- Remove unnecessary columns before analysis
- Check for missing values and outliers

### Visualization
- Choose appropriate data for visualization
- Consider the audience and purpose
- Use high-quality data for better results
- Review generated visualizations for accuracy

### Lab Protocol Checking
- Include complete procedure steps
- Mention all materials and equipment
- Include safety considerations
- Specify waste disposal procedures
- Include emergency procedures

### Experiment Logging
- Record all relevant experimental details
- Include objective and methodology
- Document results and observations
- Note any issues or deviations
- Include conclusions and next steps

## Troubleshooting

### Data Loading Issues
- Ensure file format is supported (CSV, Excel, JSON)
- Check file path and permissions
- Verify data file is not corrupted
- Try different file formats if needed

### Visualization Issues
- Ensure data has numeric columns for plotting
- Check for sufficient data points
- Verify data quality and completeness
- Try different data subsets if needed

### AI Analysis Issues
- Ensure Ollama is running: `ollama serve`
- Check if model is installed: `ollama list`
- Test connection: `curl http://localhost:11434/api/tags`

### Performance
- Large datasets may take longer to process
- AI analysis uses local resources
- Consider sampling large datasets
- Use appropriate data types for efficiency

## Privacy

- All data processing happens locally on your MacBook
- No data is sent to external services
- Complete privacy for sensitive research data
- Only stored locally and optionally in your Notion
- Secure handling of experimental and research data
