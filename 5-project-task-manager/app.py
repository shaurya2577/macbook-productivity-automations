"""
Smart Project & Task Manager - Menu Bar App
AI-powered task prioritization and Notion integration for Berkeley productivity.
"""

import rumps
import sys
import os
from datetime import datetime, timedelta
import threading
import json

# Add shared utilities to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared_utils'))

from llm_client import LLMClient
from notion_client import NotionClient
from config_handler import ConfigHandler


class TaskManagerApp(rumps.App):
    def __init__(self):
        super(TaskManagerApp, self).__init__("TaskAI", icon="📋")
        
        # Initialize clients
        self.config = ConfigHandler()
        self.llm = LLMClient()
        self.notion = NotionClient()
        
        # App state
        self.tasks = []
        self.last_sync = None
        
        # Menu structure
        self.menu = [
            "Quick Add Task",
            "View Today's Tasks",
            "AI Prioritize",
            "Daily Summary",
            None,
            "Sync with Notion",
            "Settings",
            None,
            "Quit"
        ]
        
        # Start background sync
        self.start_background_sync()
    
    @rumps.clicked("Quick Add Task")
    def quick_add_task(self, _):
        """Quick task addition dialog."""
        window = rumps.Window(
            message="Add a new task:",
            title="Quick Add Task",
            default_text="",
            ok="Add",
            cancel="Cancel",
            dimensions=(400, 100)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            task_text = response.text.strip()
            if task_text:
                self.add_task(task_text)
    
    @rumps.clicked("View Today's Tasks")
    def view_tasks(self, _):
        """Show today's tasks in a window."""
        today_tasks = self.get_today_tasks()
        
        if not today_tasks:
            rumps.alert("No tasks for today", "You're all caught up! 🎉")
            return
        
        task_list = "\n".join([f"• {task['title']} ({task['priority']})" for task in today_tasks])
        
        window = rumps.Window(
            message=f"Today's Tasks:\n\n{task_list}",
            title="Today's Tasks",
            ok="Close",
            dimensions=(500, 300)
        )
        window.run()
    
    @rumps.clicked("AI Prioritize")
    def ai_prioritize(self, _):
        """Use AI to prioritize and categorize tasks."""
        if not self.tasks:
            rumps.alert("No tasks to prioritize", "Add some tasks first!")
            return
        
        # Show loading
        self.title = "🤖 Prioritizing..."
        
        # Run AI prioritization in background
        thread = threading.Thread(target=self._run_ai_prioritization)
        thread.daemon = True
        thread.start()
    
    def _run_ai_prioritization(self):
        """Run AI prioritization in background thread."""
        try:
            # Prepare task data for AI
            task_data = "\n".join([f"- {task['title']}" for task in self.tasks])
            
            system_prompt = """You are a productivity assistant helping a Berkeley student manage tasks across:
- Computer Science coursework
- Linear algebra studies  
- Bioengineering lab work
- Health Engine startup activities
- Personal tasks

Categorize and prioritize each task. Consider deadlines, importance, and workload balance."""
            
            prompt = f"""Please analyze and prioritize these tasks:

{task_data}

For each task, provide:
1. Category: CS, Lab, Health Engine, Personal, or Linear Algebra
2. Priority: High, Medium, or Low
3. Suggested due date (if not specified)
4. Brief reasoning

Format as JSON with task titles as keys."""
            
            response = self.llm.generate(prompt, system_prompt, max_tokens=1500)
            
            # Parse AI response and update tasks
            self._update_tasks_from_ai(response)
            
            # Update UI
            rumps.rumps.rumps.quit_application = False
            self.title = "📋"
            rumps.alert("Tasks Prioritized!", "AI has analyzed and prioritized your tasks.")
            
        except Exception as e:
            self.title = "📋"
            rumps.alert("Error", f"AI prioritization failed: {str(e)}")
    
    def _update_tasks_from_ai(self, ai_response: str):
        """Update tasks based on AI analysis."""
        try:
            # Extract JSON from AI response
            json_start = ai_response.find('{')
            json_end = ai_response.rfind('}') + 1
            
            if json_start != -1 and json_end != -1:
                ai_data = json.loads(ai_response[json_start:json_end])
                
                for task in self.tasks:
                    task_title = task['title']
                    if task_title in ai_data:
                        ai_info = ai_data[task_title]
                        task['category'] = ai_info.get('category', 'General')
                        task['priority'] = ai_info.get('priority', 'Medium')
                        if 'due_date' in ai_info:
                            task['due_date'] = ai_info['due_date']
                        task['ai_reasoning'] = ai_info.get('reasoning', '')
        except Exception as e:
            print(f"Error parsing AI response: {e}")
    
    @rumps.clicked("Daily Summary")
    def daily_summary(self, _):
        """Generate AI-powered daily summary."""
        if not self.tasks:
            rumps.alert("No tasks found", "Add some tasks first!")
            return
        
        self.title = "🤖 Analyzing..."
        
        thread = threading.Thread(target=self._generate_daily_summary)
        thread.daemon = True
        thread.start()
    
    def _generate_daily_summary(self):
        """Generate daily summary in background thread."""
        try:
            # Prepare summary data
            task_summary = "\n".join([
                f"- {task['title']} ({task.get('category', 'General')}, {task.get('priority', 'Medium')})"
                for task in self.tasks
            ])
            
            system_prompt = """You are a productivity coach helping a Berkeley student. 
Provide a motivational daily summary with actionable insights."""
            
            prompt = f"""Based on these tasks, provide a daily summary:

{task_summary}

Include:
1. Key priorities for today
2. Workload balance assessment
3. Motivational message
4. Any potential conflicts or overload warnings
5. Suggested focus areas

Keep it concise and actionable."""
            
            summary = self.llm.generate(prompt, system_prompt, max_tokens=800)
            
            # Show summary
            window = rumps.Window(
                message=summary,
                title="Daily Summary",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "📋"
            
        except Exception as e:
            self.title = "📋"
            rumps.alert("Error", f"Failed to generate summary: {str(e)}")
    
    @rumps.clicked("Sync with Notion")
    def sync_notion(self, _):
        """Sync tasks with Notion."""
        if not self.config.is_configured():
            rumps.alert("Configuration Required", 
                       "Please configure Notion API key and database IDs in settings.")
            return
        
        self.title = "🔄 Syncing..."
        
        thread = threading.Thread(target=self._sync_with_notion)
        thread.daemon = True
        thread.start()
    
    def _sync_with_notion(self):
        """Sync tasks with Notion in background thread."""
        try:
            synced_count = 0
            
            for task in self.tasks:
                if not task.get('notion_id'):
                    # Create new task in Notion
                    notion_id = self.notion.create_task(
                        title=task['title'],
                        category=task.get('category', 'General'),
                        priority=task.get('priority', 'Medium'),
                        due_date=task.get('due_date'),
                        description=task.get('description', '')
                    )
                    
                    if notion_id:
                        task['notion_id'] = notion_id
                        synced_count += 1
            
            self.last_sync = datetime.now()
            
            rumps.alert("Sync Complete", f"Synced {synced_count} tasks to Notion!")
            self.title = "📋"
            
        except Exception as e:
            self.title = "📋"
            rumps.alert("Sync Failed", f"Failed to sync with Notion: {str(e)}")
    
    @rumps.clicked("Settings")
    def settings(self, _):
        """Open settings window."""
        window = rumps.Window(
            message="Settings Configuration",
            title="Task Manager Settings",
            ok="Close",
            dimensions=(400, 200)
        )
        window.run()
    
    def add_task(self, title: str, category: str = "General", priority: str = "Medium"):
        """Add a new task."""
        task = {
            'id': len(self.tasks) + 1,
            'title': title,
            'category': category,
            'priority': priority,
            'created': datetime.now().isoformat(),
            'completed': False,
            'notion_id': None
        }
        
        self.tasks.append(task)
        self.save_tasks()
        
        rumps.alert("Task Added", f"Added: {title}")
    
    def get_today_tasks(self):
        """Get tasks for today."""
        return [task for task in self.tasks if not task.get('completed', False)]
    
    def start_background_sync(self):
        """Start background sync thread."""
        def sync_loop():
            while True:
                try:
                    if self.config.is_configured() and self.tasks:
                        self._sync_with_notion()
                    threading.Event().wait(300)  # Wait 5 minutes
                except:
                    threading.Event().wait(60)  # Wait 1 minute on error
        
        thread = threading.Thread(target=sync_loop)
        thread.daemon = True
        thread.start()
    
    def save_tasks(self):
        """Save tasks to local file."""
        try:
            with open('tasks.json', 'w') as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            print(f"Error saving tasks: {e}")
    
    def load_tasks(self):
        """Load tasks from local file."""
        try:
            if os.path.exists('tasks.json'):
                with open('tasks.json', 'r') as f:
                    self.tasks = json.load(f)
        except Exception as e:
            print(f"Error loading tasks: {e}")
            self.tasks = []


if __name__ == "__main__":
    app = TaskManagerApp()
    app.load_tasks()
    app.run()
