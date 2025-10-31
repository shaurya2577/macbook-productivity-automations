"""
Data Analysis & Lab Work Assistant - Menu Bar App
AI-powered data analysis, visualization, and lab protocol assistance.
"""

import rumps
import sys
import os
import threading
import json
import pandas as pd
import numpy as np
from datetime import datetime
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# Add shared utilities to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared_utils'))

from llm_client import LLMClient
from notion_client import NotionClient
from config_handler import ConfigHandler


class DataLabAnalyzerApp(rumps.App):
    def __init__(self):
        super(DataLabAnalyzerApp, self).__init__("DataAI", icon="📊")
        
        # Initialize clients
        self.config = ConfigHandler()
        self.llm = LLMClient()
        self.notion = NotionClient()
        
        # Menu structure
        self.menu = [
            "Analyze Data File",
            "Generate Visualization",
            "Check Lab Protocol",
            "Log Experiment",
            "Statistical Analysis",
            None,
            "Recent Analyses",
            "Save to Notion",
            None,
            "Settings",
            "Quit"
        ]
        
        # Analysis data
        self.recent_analyses = []
        self.experiment_logs = []
        self.load_data()
    
    @rumps.clicked("Analyze Data File")
    def analyze_data_file(self, _):
        """Analyze a data file (CSV, Excel, etc.)."""
        window = rumps.Window(
            message="Enter path to data file:",
            title="Analyze Data File",
            default_text="",
            ok="Analyze",
            cancel="Cancel",
            dimensions=(500, 100)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            file_path = response.text.strip()
            if file_path and os.path.exists(file_path):
                self._analyze_data_file(file_path)
            else:
                rumps.alert("File Not Found", "Please check the file path and try again.")
    
    @rumps.clicked("Generate Visualization")
    def generate_visualization(self, _):
        """Generate data visualization."""
        window = rumps.Window(
            message="Enter path to data file for visualization:",
            title="Generate Visualization",
            default_text="",
            ok="Visualize",
            cancel="Cancel",
            dimensions=(500, 100)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            file_path = response.text.strip()
            if file_path and os.path.exists(file_path):
                self._generate_visualization(file_path)
            else:
                rumps.alert("File Not Found", "Please check the file path and try again.")
    
    @rumps.clicked("Check Lab Protocol")
    def check_lab_protocol(self, _):
        """Check lab protocol for safety and completeness."""
        window = rumps.Window(
            message="Paste your lab protocol to check:",
            title="Check Lab Protocol",
            default_text="",
            ok="Check",
            cancel="Cancel",
            dimensions=(600, 300)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            protocol = response.text.strip()
            if protocol:
                self._check_lab_protocol(protocol)
    
    @rumps.clicked("Log Experiment")
    def log_experiment(self, _):
        """Log an experiment with results."""
        window = rumps.Window(
            message="Enter experiment details:",
            title="Log Experiment",
            default_text="",
            ok="Log",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            experiment = response.text.strip()
            if experiment:
                self._log_experiment(experiment)
    
    @rumps.clicked("Statistical Analysis")
    def statistical_analysis(self, _):
        """Perform statistical analysis on data."""
        window = rumps.Window(
            message="Enter path to data file for statistical analysis:",
            title="Statistical Analysis",
            default_text="",
            ok="Analyze",
            cancel="Cancel",
            dimensions=(500, 100)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            file_path = response.text.strip()
            if file_path and os.path.exists(file_path):
                self._statistical_analysis(file_path)
            else:
                rumps.alert("File Not Found", "Please check the file path and try again.")
    
    @rumps.clicked("Recent Analyses")
    def show_recent_analyses(self, _):
        """Show recent data analyses."""
        if not self.recent_analyses:
            rumps.alert("No Recent Analyses", "Perform some analyses first!")
            return
        
        analysis_list = "\n".join([f"• {analysis['type']} - {analysis['title']} ({analysis['date']})" 
                                  for analysis in self.recent_analyses[-10:]])
        
        window = rumps.Window(
            message=f"Recent Analyses:\n\n{analysis_list}",
            title="Recent Analyses",
            ok="Close",
            dimensions=(500, 300)
        )
        window.run()
    
    @rumps.clicked("Save to Notion")
    def save_to_notion(self, _):
        """Save analysis results to Notion."""
        if not self.recent_analyses:
            rumps.alert("No Analyses", "Perform some analyses first!")
            return
        
        # Show analysis selection
        analysis_list = "\n".join([f"{i+1}. {analysis['type']} - {analysis['title']}" 
                                  for i, analysis in enumerate(self.recent_analyses[-5:])])
        
        window = rumps.Window(
            message=f"Select analysis to save:\n\n{analysis_list}\n\nEnter number:",
            title="Save to Notion",
            default_text="1",
            ok="Save",
            cancel="Cancel",
            dimensions=(400, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            try:
                analysis_index = int(response.text.strip()) - 1
                if 0 <= analysis_index < len(self.recent_analyses):
                    self._save_analysis_to_notion(self.recent_analyses[analysis_index])
                else:
                    rumps.alert("Invalid Selection", "Please enter a valid number.")
            except ValueError:
                rumps.alert("Invalid Input", "Please enter a number.")
    
    @rumps.clicked("Settings")
    def settings(self, _):
        """Open settings window."""
        window = rumps.Window(
            message="Data Analysis & Lab Work Assistant Settings",
            title="Settings",
            ok="Close",
            dimensions=(400, 200)
        )
        window.run()
    
    def _analyze_data_file(self, file_path: str):
        """Analyze a data file."""
        self.title = "📊 Analyzing..."
        
        thread = threading.Thread(target=self._run_data_analysis, args=(file_path,))
        thread.daemon = True
        thread.start()
    
    def _run_data_analysis(self, file_path: str):
        """Run data analysis in background thread."""
        try:
            # Load data
            data = self._load_data_file(file_path)
            
            if data is None:
                rumps.alert("Error", "Could not load data file. Please check the file format.")
                self.title = "📊"
                return
            
            # Generate analysis
            analysis = self._generate_data_analysis(data, file_path)
            
            # Create analysis record
            analysis_record = {
                'type': 'Data Analysis',
                'title': Path(file_path).stem,
                'content': analysis,
                'file_path': file_path,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_analyses.append(analysis_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=analysis,
                title="Data Analysis Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📊"
            
        except Exception as e:
            self.title = "📊"
            rumps.alert("Analysis Error", f"Failed to analyze data: {str(e)}")
    
    def _generate_visualization(self, file_path: str):
        """Generate data visualization."""
        self.title = "📊 Visualizing..."
        
        thread = threading.Thread(target=self._run_visualization, args=(file_path,))
        thread.daemon = True
        thread.start()
    
    def _run_visualization(self, file_path: str):
        """Run visualization in background thread."""
        try:
            # Load data
            data = self._load_data_file(file_path)
            
            if data is None:
                rumps.alert("Error", "Could not load data file. Please check the file format.")
                self.title = "📊"
                return
            
            # Generate visualization
            viz_path = self._create_visualization(data, file_path)
            
            # Create analysis record
            analysis_record = {
                'type': 'Visualization',
                'title': f"Visualization - {Path(file_path).stem}",
                'content': f"Visualization saved to: {viz_path}",
                'file_path': file_path,
                'viz_path': viz_path,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_analyses.append(analysis_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=f"Visualization created successfully!\n\nSaved to: {viz_path}",
                title="Visualization Complete",
                ok="Close",
                dimensions=(500, 200)
            )
            window.run()
            
            self.title = "📊"
            
        except Exception as e:
            self.title = "📊"
            rumps.alert("Visualization Error", f"Failed to create visualization: {str(e)}")
    
    def _check_lab_protocol(self, protocol: str):
        """Check lab protocol for safety and completeness."""
        self.title = "📊 Checking..."
        
        thread = threading.Thread(target=self._run_protocol_check, args=(protocol,))
        thread.daemon = True
        thread.start()
    
    def _run_protocol_check(self, protocol: str):
        """Run protocol check in background thread."""
        try:
            system_prompt = """You are a lab safety expert helping a Berkeley bioengineering student.
Check lab protocols for safety, completeness, and best practices.
Focus on bioengineering, chemistry, and laboratory safety."""
            
            prompt = f"""Review this lab protocol for safety and completeness:

{protocol}

Check for:
1. Safety considerations and hazards
2. Missing steps or procedures
3. Equipment and materials needed
4. Waste disposal procedures
5. Emergency procedures
6. Best practices and improvements

Provide specific recommendations."""
            
            safety_check = self.llm.generate(prompt, system_prompt, max_tokens=1000)
            
            # Create analysis record
            analysis_record = {
                'type': 'Protocol Check',
                'title': f"Protocol Check - {datetime.now().strftime('%H:%M')}",
                'content': safety_check,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_analyses.append(analysis_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=safety_check,
                title="Protocol Check Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📊"
            
        except Exception as e:
            self.title = "📊"
            rumps.alert("Protocol Check Error", f"Failed to check protocol: {str(e)}")
    
    def _log_experiment(self, experiment: str):
        """Log an experiment."""
        self.title = "📊 Logging..."
        
        thread = threading.Thread(target=self._run_experiment_logging, args=(experiment,))
        thread.daemon = True
        thread.start()
    
    def _run_experiment_logging(self, experiment: str):
        """Run experiment logging in background thread."""
        try:
            system_prompt = """You are a lab assistant helping a Berkeley bioengineering student.
Help organize and structure experiment logs with proper scientific format."""
            
            prompt = f"""Help structure this experiment log:

{experiment}

Organize into:
1. Objective/Purpose
2. Materials and Methods
3. Results
4. Observations
5. Conclusions
6. Next Steps

Format as a proper lab report."""
            
            structured_log = self.llm.generate(prompt, system_prompt, max_tokens=1000)
            
            # Create experiment record
            experiment_record = {
                'type': 'Experiment Log',
                'title': f"Experiment - {datetime.now().strftime('%H:%M')}",
                'content': structured_log,
                'raw_data': experiment,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.experiment_logs.append(experiment_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=structured_log,
                title="Experiment Logged",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📊"
            
        except Exception as e:
            self.title = "📊"
            rumps.alert("Logging Error", f"Failed to log experiment: {str(e)}")
    
    def _statistical_analysis(self, file_path: str):
        """Perform statistical analysis."""
        self.title = "📊 Analyzing..."
        
        thread = threading.Thread(target=self._run_statistical_analysis, args=(file_path,))
        thread.daemon = True
        thread.start()
    
    def _run_statistical_analysis(self, file_path: str):
        """Run statistical analysis in background thread."""
        try:
            # Load data
            data = self._load_data_file(file_path)
            
            if data is None:
                rumps.alert("Error", "Could not load data file. Please check the file format.")
                self.title = "📊"
                return
            
            # Perform statistical analysis
            stats = self._perform_statistical_analysis(data)
            
            # Create analysis record
            analysis_record = {
                'type': 'Statistical Analysis',
                'title': f"Statistical Analysis - {Path(file_path).stem}",
                'content': stats,
                'file_path': file_path,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_analyses.append(analysis_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=stats,
                title="Statistical Analysis Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📊"
            
        except Exception as e:
            self.title = "📊"
            rumps.alert("Analysis Error", f"Failed to perform statistical analysis: {str(e)}")
    
    def _load_data_file(self, file_path: str):
        """Load data from various file formats."""
        try:
            file_ext = Path(file_path).suffix.lower()
            
            if file_ext == '.csv':
                return pd.read_csv(file_path)
            elif file_ext in ['.xlsx', '.xls']:
                return pd.read_excel(file_path)
            elif file_ext == '.json':
                return pd.read_json(file_path)
            else:
                # Try to read as CSV
                return pd.read_csv(file_path)
        except Exception as e:
            print(f"Error loading data file: {e}")
            return None
    
    def _generate_data_analysis(self, data: pd.DataFrame, file_path: str) -> str:
        """Generate AI-powered data analysis."""
        # Basic data info
        data_info = f"""
Data Shape: {data.shape}
Columns: {list(data.columns)}
Data Types: {data.dtypes.to_dict()}
Missing Values: {data.isnull().sum().to_dict()}
"""
        
        # Statistical summary
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            stats_summary = data[numeric_cols].describe().to_string()
        else:
            stats_summary = "No numeric columns found."
        
        system_prompt = """You are a data analysis expert helping a Berkeley student.
Analyze data and provide insights, patterns, and recommendations.
Focus on bioengineering, research, and scientific data analysis."""
        
        prompt = f"""Analyze this dataset and provide insights:

Data Info:
{data_info}

Statistical Summary:
{stats_summary}

Provide:
1. Key insights and patterns
2. Data quality assessment
3. Potential issues or anomalies
4. Recommended next steps
5. Suggested visualizations

Focus on scientific and research applications."""
        
        return self.llm.generate(prompt, system_prompt, max_tokens=1000)
    
    def _create_visualization(self, data: pd.DataFrame, file_path: str) -> str:
        """Create data visualization."""
        try:
            # Set up the plot
            plt.figure(figsize=(12, 8))
            
            # Get numeric columns
            numeric_cols = data.select_dtypes(include=[np.number]).columns
            
            if len(numeric_cols) == 0:
                # If no numeric columns, create a simple count plot
                if len(data.columns) > 0:
                    plt.subplot(2, 2, 1)
                    data.iloc[:, 0].value_counts().plot(kind='bar')
                    plt.title(f'Distribution of {data.columns[0]}')
                else:
                    return None
            else:
                # Create multiple plots
                n_plots = min(4, len(numeric_cols))
                for i, col in enumerate(numeric_cols[:n_plots]):
                    plt.subplot(2, 2, i+1)
                    
                    if data[col].dtype in ['object', 'category']:
                        data[col].value_counts().plot(kind='bar')
                    else:
                        data[col].hist(bins=30, alpha=0.7)
                    
                    plt.title(f'Distribution of {col}')
                    plt.xlabel(col)
                    plt.ylabel('Frequency')
            
            plt.tight_layout()
            
            # Save the plot
            output_path = f"visualization_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            plt.savefig(output_path, dpi=300, bbox_inches='tight')
            plt.close()
            
            return output_path
            
        except Exception as e:
            print(f"Error creating visualization: {e}")
            return None
    
    def _perform_statistical_analysis(self, data: pd.DataFrame) -> str:
        """Perform statistical analysis on data."""
        try:
            numeric_cols = data.select_dtypes(include=[np.number]).columns
            
            if len(numeric_cols) == 0:
                return "No numeric columns found for statistical analysis."
            
            # Basic statistics
            stats = data[numeric_cols].describe()
            
            # Correlation analysis
            if len(numeric_cols) > 1:
                corr_matrix = data[numeric_cols].corr()
            else:
                corr_matrix = None
            
            # Missing values
            missing_values = data.isnull().sum()
            
            # Create analysis report
            report = f"""
Statistical Analysis Report
==========================

Basic Statistics:
{stats.to_string()}

Missing Values:
{missing_values.to_string()}

"""
            
            if corr_matrix is not None:
                report += f"""
Correlation Matrix:
{corr_matrix.to_string()}
"""
            
            # Add AI insights
            system_prompt = """You are a statistical analysis expert helping a Berkeley student.
Interpret statistical results and provide insights for research and bioengineering applications."""
            
            prompt = f"""Interpret these statistical results:

{report}

Provide:
1. Key statistical insights
2. Data quality assessment
3. Potential research applications
4. Recommended further analysis
5. Statistical significance considerations

Focus on scientific and research applications."""
            
            ai_insights = self.llm.generate(prompt, system_prompt, max_tokens=800)
            
            return report + "\n\nAI Insights:\n" + ai_insights
            
        except Exception as e:
            return f"Error performing statistical analysis: {str(e)}"
    
    def _save_analysis_to_notion(self, analysis: dict):
        """Save analysis to Notion."""
        try:
            if not self.config.is_configured():
                rumps.alert("Configuration Required", 
                           "Please configure Notion API key and database IDs in settings.")
                return
            
            # Create research note in Notion
            notion_id = self.notion.create_research_note(
                title=f"{analysis['type']}: {analysis['title']}",
                content=analysis['content'],
                tags=[analysis['type']],
                source=analysis.get('file_path', 'Data Analysis Assistant')
            )
            
            if notion_id:
                analysis['notion_id'] = notion_id
                self.save_data()
                rumps.alert("Saved to Notion", f"Analysis '{analysis['title']}' saved successfully!")
            else:
                rumps.alert("Save Failed", "Failed to save analysis to Notion.")
                
        except Exception as e:
            rumps.alert("Save Error", f"Failed to save to Notion: {str(e)}")
    
    def save_data(self):
        """Save analysis data to files."""
        try:
            with open('recent_analyses.json', 'w') as f:
                json.dump(self.recent_analyses, f, indent=2)
            
            with open('experiment_logs.json', 'w') as f:
                json.dump(self.experiment_logs, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load analysis data from files."""
        try:
            if os.path.exists('recent_analyses.json'):
                with open('recent_analyses.json', 'r') as f:
                    self.recent_analyses = json.load(f)
            
            if os.path.exists('experiment_logs.json'):
                with open('experiment_logs.json', 'r') as f:
                    self.experiment_logs = json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            self.recent_analyses = []
            self.experiment_logs = []


if __name__ == "__main__":
    app = DataLabAnalyzerApp()
    app.run()
