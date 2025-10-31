"""
Shared Notion client for all productivity automation projects.
Handles database operations, page creation, and content management.
"""

import requests
import json
from typing import Dict, List, Optional, Any
from datetime import datetime
import yaml
import os


class NotionClient:
    def __init__(self, config_path: str = "config.yaml"):
        """Initialize Notion client with configuration."""
        self.config = self._load_config(config_path)
        self.api_key = self.config.get('notion', {}).get('api_key', '')
        self.base_url = "https://api.notion.com/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Notion-Version": "2022-06-28"
        }
    
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return yaml.safe_load(f)
        return {'notion': {'api_key': '', 'databases': {}}}
    
    def test_connection(self) -> bool:
        """Test if Notion API connection is working."""
        try:
            response = requests.get(f"{self.base_url}/users/me", headers=self.headers, timeout=10)
            return response.status_code == 200
        except:
            return False
    
    def create_page(self, database_id: str, properties: Dict[str, Any], content: str = "") -> Optional[str]:
        """
        Create a new page in a Notion database.
        
        Args:
            database_id: The ID of the Notion database
            properties: Dictionary of properties to set
            content: Optional content to add to the page
            
        Returns:
            Page ID if successful, None if failed
        """
        try:
            page_data = {
                "parent": {"database_id": database_id},
                "properties": properties
            }
            
            if content:
                page_data["children"] = [
                    {
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [{"type": "text", "text": {"content": content}}]
                        }
                    }
                ]
            
            response = requests.post(
                f"{self.base_url}/pages",
                headers=self.headers,
                json=page_data,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()["id"]
            else:
                print(f"Failed to create page: {response.text}")
                return None
                
        except Exception as e:
            print(f"Error creating page: {e}")
            return None
    
    def update_page(self, page_id: str, properties: Dict[str, Any]) -> bool:
        """Update an existing page's properties."""
        try:
            response = requests.patch(
                f"{self.base_url}/pages/{page_id}",
                headers=self.headers,
                json={"properties": properties},
                timeout=30
            )
            return response.status_code == 200
        except:
            return False
    
    def query_database(self, database_id: str, filter_conditions: Optional[Dict] = None) -> List[Dict]:
        """
        Query a Notion database with optional filters.
        
        Args:
            database_id: The ID of the Notion database
            filter_conditions: Optional filter conditions
            
        Returns:
            List of page objects
        """
        try:
            query_data = {}
            if filter_conditions:
                query_data["filter"] = filter_conditions
            
            response = requests.post(
                f"{self.base_url}/databases/{database_id}/query",
                headers=self.headers,
                json=query_data,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json().get("results", [])
            else:
                print(f"Failed to query database: {response.text}")
                return []
                
        except Exception as e:
            print(f"Error querying database: {e}")
            return []
    
    def add_content_to_page(self, page_id: str, content: str) -> bool:
        """Add content blocks to an existing page."""
        try:
            blocks = [
                {
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [{"type": "text", "text": {"content": content}}]
                    }
                }
            ]
            
            response = requests.patch(
                f"{self.base_url}/blocks/{page_id}/children",
                headers=self.headers,
                json={"children": blocks},
                timeout=30
            )
            
            return response.status_code == 200
            
        except Exception as e:
            print(f"Error adding content to page: {e}")
            return False
    
    def create_task(self, title: str, category: str = "General", priority: str = "Medium", 
                   due_date: Optional[str] = None, description: str = "") -> Optional[str]:
        """
        Create a task in the tasks database.
        
        Args:
            title: Task title
            category: Task category (CS, Lab, Health Engine, Personal)
            priority: Task priority (High, Medium, Low)
            due_date: Due date in YYYY-MM-DD format
            description: Task description
            
        Returns:
            Task ID if successful, None if failed
        """
        database_id = self.config.get('notion', {}).get('databases', {}).get('tasks', '')
        if not database_id:
            print("Tasks database ID not configured")
            return None
        
        properties = {
            "Name": {"title": [{"text": {"content": title}}]},
            "Category": {"select": {"name": category}},
            "Priority": {"select": {"name": priority}},
            "Status": {"select": {"name": "To Do"}}
        }
        
        if due_date:
            properties["Due Date"] = {"date": {"start": due_date}}
        
        if description:
            properties["Description"] = {"rich_text": [{"text": {"content": description}}]}
        
        return self.create_page(database_id, properties, description)
    
    def create_meeting_notes(self, title: str, summary: str, action_items: List[str], 
                           attendees: List[str] = None) -> Optional[str]:
        """
        Create meeting notes in the meetings database.
        
        Args:
            title: Meeting title
            summary: Meeting summary
            action_items: List of action items
            attendees: List of attendees
            
        Returns:
            Page ID if successful, None if failed
        """
        database_id = self.config.get('notion', {}).get('databases', {}).get('meetings', '')
        if not database_id:
            print("Meetings database ID not configured")
            return None
        
        properties = {
            "Title": {"title": [{"text": {"content": title}}]},
            "Date": {"date": {"start": datetime.now().isoformat()[:10]}},
            "Summary": {"rich_text": [{"text": {"content": summary}}]}
        }
        
        if attendees:
            properties["Attendees"] = {"multi_select": [{"name": attendee} for attendee in attendees]}
        
        content = f"## Action Items\n" + "\n".join([f"- {item}" for item in action_items])
        
        return self.create_page(database_id, properties, content)
    
    def create_research_note(self, title: str, content: str, tags: List[str] = None, 
                           source: str = "") -> Optional[str]:
        """
        Create a research note in the research database.
        
        Args:
            title: Note title
            content: Note content
            tags: List of tags
            source: Source of the information
            
        Returns:
            Page ID if successful, None if failed
        """
        database_id = self.config.get('notion', {}).get('databases', {}).get('research', '')
        if not database_id:
            print("Research database ID not configured")
            return None
        
        properties = {
            "Title": {"title": [{"text": {"content": title}}]},
            "Date": {"date": {"start": datetime.now().isoformat()[:10]}}
        }
        
        if source:
            properties["Source"] = {"rich_text": [{"text": {"content": source}}]}
        
        if tags:
            properties["Tags"] = {"multi_select": [{"name": tag} for tag in tags]}
        
        return self.create_page(database_id, properties, content)
