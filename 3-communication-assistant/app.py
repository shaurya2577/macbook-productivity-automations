"""
Communication & Meeting Assistant - Menu Bar App
AI-powered email drafting, meeting summaries, and communication templates.
"""

import rumps
import sys
import os
import threading
import json
from datetime import datetime
from typing import List, Dict

# Add shared utilities to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared_utils'))

from llm_client import LLMClient
from notion_client import NotionClient
from config_handler import ConfigHandler


class CommunicationAssistantApp(rumps.App):
    def __init__(self):
        super(CommunicationAssistantApp, self).__init__("CommAI", icon="💬")
        
        # Initialize clients
        self.config = ConfigHandler()
        self.llm = LLMClient()
        self.notion = NotionClient()
        
        # Menu structure
        self.menu = [
            "Draft Email",
            "Draft Message",
            "Process Meeting Notes",
            "Generate Follow-up",
            None,
            "Templates",
            "Recent Communications",
            "Save to Notion",
            None,
            "Settings",
            "Quit"
        ]
        
        # Communication templates
        self.templates = self.load_templates()
        self.recent_communications = []
        self.load_recent_communications()
    
    @rumps.clicked("Draft Email")
    def draft_email(self, _):
        """Draft an email with AI assistance."""
        window = rumps.Window(
            message="Describe what you want to communicate:",
            title="Draft Email",
            default_text="",
            ok="Draft",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            context = response.text.strip()
            if context:
                self._draft_email(context)
    
    @rumps.clicked("Draft Message")
    def draft_message(self, _):
        """Draft a message (Slack, Teams, etc.) with AI assistance."""
        window = rumps.Window(
            message="Describe what you want to communicate:",
            title="Draft Message",
            default_text="",
            ok="Draft",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            context = response.text.strip()
            if context:
                self._draft_message(context)
    
    @rumps.clicked("Process Meeting Notes")
    def process_meeting_notes(self, _):
        """Process meeting notes and generate summary."""
        window = rumps.Window(
            message="Paste your meeting notes:",
            title="Process Meeting Notes",
            default_text="",
            ok="Process",
            cancel="Cancel",
            dimensions=(600, 300)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            notes = response.text.strip()
            if notes:
                self._process_meeting_notes(notes)
    
    @rumps.clicked("Generate Follow-up")
    def generate_follow_up(self, _):
        """Generate follow-up message for a meeting."""
        window = rumps.Window(
            message="Describe the meeting or situation:",
            title="Generate Follow-up",
            default_text="",
            ok="Generate",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            context = response.text.strip()
            if context:
                self._generate_follow_up(context)
    
    @rumps.clicked("Templates")
    def show_templates(self, _):
        """Show available communication templates."""
        template_list = "\n".join([f"• {name}" for name in self.templates.keys()])
        
        window = rumps.Window(
            message=f"Available Templates:\n\n{template_list}",
            title="Communication Templates",
            ok="Close",
            dimensions=(400, 300)
        )
        window.run()
    
    @rumps.clicked("Recent Communications")
    def show_recent_communications(self, _):
        """Show recently generated communications."""
        if not self.recent_communications:
            rumps.alert("No Recent Communications", "Generate some communications first!")
            return
        
        comm_list = "\n".join([f"• {comm['type']} - {comm['title']} ({comm['date']})" 
                              for comm in self.recent_communications[-10:]])
        
        window = rumps.Window(
            message=f"Recent Communications:\n\n{comm_list}",
            title="Recent Communications",
            ok="Close",
            dimensions=(500, 300)
        )
        window.run()
    
    @rumps.clicked("Save to Notion")
    def save_to_notion(self, _):
        """Save recent communication to Notion."""
        if not self.recent_communications:
            rumps.alert("No Communications", "Generate some communications first!")
            return
        
        # Show communication selection
        comm_list = "\n".join([f"{i+1}. {comm['type']} - {comm['title']}" 
                              for i, comm in enumerate(self.recent_communications[-5:])])
        
        window = rumps.Window(
            message=f"Select communication to save:\n\n{comm_list}\n\nEnter number:",
            title="Save to Notion",
            default_text="1",
            ok="Save",
            cancel="Cancel",
            dimensions=(400, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            try:
                comm_index = int(response.text.strip()) - 1
                if 0 <= comm_index < len(self.recent_communications):
                    self._save_comm_to_notion(self.recent_communications[comm_index])
                else:
                    rumps.alert("Invalid Selection", "Please enter a valid number.")
            except ValueError:
                rumps.alert("Invalid Input", "Please enter a number.")
    
    @rumps.clicked("Settings")
    def settings(self, _):
        """Open settings window."""
        window = rumps.Window(
            message="Communication Assistant Settings",
            title="Settings",
            ok="Close",
            dimensions=(400, 200)
        )
        window.run()
    
    def _draft_email(self, context: str):
        """Draft an email using AI."""
        self.title = "💬 Drafting..."
        
        thread = threading.Thread(target=self._run_email_drafting, args=(context,))
        thread.daemon = True
        thread.start()
    
    def _run_email_drafting(self, context: str):
        """Run email drafting in background thread."""
        try:
            system_prompt = """You are a professional communication assistant helping a Berkeley student.
Draft clear, professional emails appropriate for academic and professional contexts.
Consider the recipient and context to determine appropriate tone and formality."""
            
            prompt = f"""Draft a professional email based on this context:

{context}

Include:
- Appropriate subject line
- Professional greeting and closing
- Clear, concise message
- Appropriate tone for the context

Format as a complete email ready to send."""
            
            email_draft = self.llm.generate(prompt, system_prompt, max_tokens=800)
            
            # Create communication record
            comm_record = {
                'type': 'Email',
                'title': f"Email Draft - {datetime.now().strftime('%H:%M')}",
                'content': email_draft,
                'context': context,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_communications.append(comm_record)
            self.save_recent_communications()
            
            # Show results
            window = rumps.Window(
                message=email_draft,
                title="Email Draft Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "💬"
            
        except Exception as e:
            self.title = "💬"
            rumps.alert("Drafting Error", f"Failed to draft email: {str(e)}")
    
    def _draft_message(self, context: str):
        """Draft a message using AI."""
        self.title = "💬 Drafting..."
        
        thread = threading.Thread(target=self._run_message_drafting, args=(context,))
        thread.daemon = True
        thread.start()
    
    def _run_message_drafting(self, context: str):
        """Run message drafting in background thread."""
        try:
            system_prompt = """You are a communication assistant helping a Berkeley student.
Draft clear, concise messages for Slack, Teams, or other messaging platforms.
Use appropriate tone for the context and platform."""
            
            prompt = f"""Draft a message based on this context:

{context}

Consider:
- Platform (Slack, Teams, etc.)
- Audience (team, professor, classmate)
- Tone (professional, casual, urgent)
- Length (concise but complete)

Format as a ready-to-send message."""
            
            message_draft = self.llm.generate(prompt, system_prompt, max_tokens=500)
            
            # Create communication record
            comm_record = {
                'type': 'Message',
                'title': f"Message Draft - {datetime.now().strftime('%H:%M')}",
                'content': message_draft,
                'context': context,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_communications.append(comm_record)
            self.save_recent_communications()
            
            # Show results
            window = rumps.Window(
                message=message_draft,
                title="Message Draft Complete",
                ok="Close",
                dimensions=(500, 300)
            )
            window.run()
            
            self.title = "💬"
            
        except Exception as e:
            self.title = "💬"
            rumps.alert("Drafting Error", f"Failed to draft message: {str(e)}")
    
    def _process_meeting_notes(self, notes: str):
        """Process meeting notes and generate summary."""
        self.title = "💬 Processing..."
        
        thread = threading.Thread(target=self._run_meeting_processing, args=(notes,))
        thread.daemon = True
        thread.start()
    
    def _run_meeting_processing(self, notes: str):
        """Run meeting processing in background thread."""
        try:
            system_prompt = """You are a meeting assistant helping a Berkeley student.
Process meeting notes and extract key information, action items, and decisions.
Focus on actionable outcomes and next steps."""
            
            prompt = f"""Process these meeting notes and provide:

1. Meeting Summary (2-3 sentences)
2. Key Decisions Made
3. Action Items (who, what, when)
4. Next Steps
5. Follow-up Required

Meeting Notes:
{notes}"""
            
            meeting_summary = self.llm.generate(prompt, system_prompt, max_tokens=1000)
            
            # Extract action items for separate processing
            action_items = self._extract_action_items(notes)
            
            # Create communication record
            comm_record = {
                'type': 'Meeting Summary',
                'title': f"Meeting Summary - {datetime.now().strftime('%H:%M')}",
                'content': meeting_summary,
                'action_items': action_items,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_communications.append(comm_record)
            self.save_recent_communications()
            
            # Show results
            window = rumps.Window(
                message=meeting_summary,
                title="Meeting Processing Complete",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "💬"
            
        except Exception as e:
            self.title = "💬"
            rumps.alert("Processing Error", f"Failed to process meeting notes: {str(e)}")
    
    def _generate_follow_up(self, context: str):
        """Generate follow-up message."""
        self.title = "💬 Generating..."
        
        thread = threading.Thread(target=self._run_follow_up_generation, args=(context,))
        thread.daemon = True
        thread.start()
    
    def _run_follow_up_generation(self, context: str):
        """Run follow-up generation in background thread."""
        try:
            system_prompt = """You are a communication assistant helping a Berkeley student.
Generate appropriate follow-up messages for meetings, conversations, or situations.
Consider the context and relationship to determine appropriate tone and content."""
            
            prompt = f"""Generate a follow-up message based on this context:

{context}

Consider:
- Relationship with recipient
- Meeting or conversation outcome
- Next steps or commitments
- Appropriate tone and timing

Generate a professional follow-up message."""
            
            follow_up = self.llm.generate(prompt, system_prompt, max_tokens=600)
            
            # Create communication record
            comm_record = {
                'type': 'Follow-up',
                'title': f"Follow-up - {datetime.now().strftime('%H:%M')}",
                'content': follow_up,
                'context': context,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_communications.append(comm_record)
            self.save_recent_communications()
            
            # Show results
            window = rumps.Window(
                message=follow_up,
                title="Follow-up Generated",
                ok="Close",
                dimensions=(500, 300)
            )
            window.run()
            
            self.title = "💬"
            
        except Exception as e:
            self.title = "💬"
            rumps.alert("Generation Error", f"Failed to generate follow-up: {str(e)}")
    
    def _extract_action_items(self, notes: str) -> List[str]:
        """Extract action items from meeting notes."""
        system_prompt = """You are a meeting assistant. Extract action items from meeting notes.
Return only the action items, one per line, in the format: "Who: What (by when)" """
        
        prompt = f"""Extract action items from these meeting notes:

{notes}

Return only the action items, one per line."""
        
        response = self.llm.generate(prompt, system_prompt, max_tokens=300)
        
        # Parse response into list
        action_items = [line.strip() for line in response.split('\n') if line.strip()]
        return action_items[:10]  # Limit to 10 action items
    
    def _save_comm_to_notion(self, comm_record: dict):
        """Save communication record to Notion."""
        try:
            if not self.config.is_configured():
                rumps.alert("Configuration Required", 
                           "Please configure Notion API key and database IDs in settings.")
                return
            
            # Create meeting notes in Notion
            notion_id = self.notion.create_meeting_notes(
                title=comm_record['title'],
                summary=comm_record['content'],
                action_items=comm_record.get('action_items', []),
                attendees=[]  # Could be extracted from context
            )
            
            if notion_id:
                comm_record['notion_id'] = notion_id
                self.save_recent_communications()
                rumps.alert("Saved to Notion", f"Communication '{comm_record['title']}' saved successfully!")
            else:
                rumps.alert("Save Failed", "Failed to save communication to Notion.")
                
        except Exception as e:
            rumps.alert("Save Error", f"Failed to save to Notion: {str(e)}")
    
    def load_templates(self) -> Dict[str, str]:
        """Load communication templates."""
        templates = {
            "Email to Professor": "Subject: [Course] - [Topic]\n\nDear Professor [Name],\n\n[Message]\n\nBest regards,\n[Your Name]",
            "Team Update": "Hi team,\n\nQuick update on [project/task]:\n\n[Update details]\n\nNext steps: [action items]\n\nThanks!",
            "Meeting Request": "Hi [Name],\n\nI'd like to schedule a meeting to discuss [topic].\n\nAvailable times: [options]\n\nLet me know what works for you.\n\nBest,\n[Your Name]",
            "Follow-up Email": "Hi [Name],\n\nFollowing up on our [meeting/conversation] about [topic].\n\n[Summary of discussion]\n\nNext steps: [action items]\n\nThanks!\n[Your Name]",
            "Project Status": "Project Update: [Project Name]\n\nStatus: [Current status]\n\nCompleted: [What's done]\n\nNext: [What's next]\n\nBlockers: [Any issues]"
        }
        return templates
    
    def save_recent_communications(self):
        """Save recent communications to file."""
        try:
            with open('recent_communications.json', 'w') as f:
                json.dump(self.recent_communications, f, indent=2)
        except Exception as e:
            print(f"Error saving recent communications: {e}")
    
    def load_recent_communications(self):
        """Load recent communications from file."""
        try:
            if os.path.exists('recent_communications.json'):
                with open('recent_communications.json', 'r') as f:
                    self.recent_communications = json.load(f)
        except Exception as e:
            print(f"Error loading recent communications: {e}")
            self.recent_communications = []


if __name__ == "__main__":
    app = CommunicationAssistantApp()
    app.run()
