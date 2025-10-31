"""
Shared configuration handler for all productivity automation projects.
Manages YAML configuration files and provides easy access to settings.
"""

import yaml
import os
from typing import Dict, Any, Optional
from pathlib import Path


class ConfigHandler:
    def __init__(self, config_path: str = "config.yaml"):
        """Initialize configuration handler."""
        self.config_path = config_path
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r') as f:
                    return yaml.safe_load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
                return self._get_default_config()
        else:
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration."""
        return {
            'llm': {
                'primary': 'ollama',
                'model': 'llama3.1:8b',
                'fallback_enabled': False,
                'openai_api_key': '',
                'anthropic_api_key': ''
            },
            'notion': {
                'api_key': '',
                'databases': {
                    'tasks': '',
                    'meetings': '',
                    'research': '',
                    'documents': ''
                }
            },
            'apps': {
                'auto_start': False,
                'check_updates': True,
                'log_level': 'INFO'
            },
            'shortcuts': {
                'global_hotkey': 'Cmd+Shift+A',
                'quick_capture': 'Cmd+Shift+Q'
            }
        }
    
    def save_config(self) -> bool:
        """Save current configuration to file."""
        try:
            with open(self.config_path, 'w') as f:
                yaml.dump(self.config, f, default_flow_style=False, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, key_path: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation.
        
        Args:
            key_path: Dot-separated path to the key (e.g., 'llm.model')
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key_path.split('.')
        value = self.config
        
        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key_path: str, value: Any) -> bool:
        """
        Set configuration value using dot notation.
        
        Args:
            key_path: Dot-separated path to the key
            value: Value to set
            
        Returns:
            True if successful, False otherwise
        """
        keys = key_path.split('.')
        config = self.config
        
        try:
            # Navigate to the parent of the target key
            for key in keys[:-1]:
                if key not in config:
                    config[key] = {}
                config = config[key]
            
            # Set the final value
            config[keys[-1]] = value
            return True
        except Exception as e:
            print(f"Error setting config: {e}")
            return False
    
    def update_notion_database_id(self, database_type: str, database_id: str) -> bool:
        """Update a Notion database ID."""
        return self.set(f'notion.databases.{database_type}', database_id)
    
    def get_notion_database_id(self, database_type: str) -> Optional[str]:
        """Get a Notion database ID."""
        return self.get(f'notion.databases.{database_type}')
    
    def is_configured(self) -> bool:
        """Check if basic configuration is complete."""
        has_notion_key = bool(self.get('notion.api_key'))
        has_llm_config = bool(self.get('llm.primary'))
        
        return has_notion_key and has_llm_config
    
    def get_required_setup(self) -> Dict[str, bool]:
        """Get status of required setup items."""
        return {
            'notion_api_key': bool(self.get('notion.api_key')),
            'ollama_installed': self._check_ollama_installed(),
            'tasks_database': bool(self.get('notion.databases.tasks')),
            'meetings_database': bool(self.get('notion.databases.meetings')),
            'research_database': bool(self.get('notion.databases.research')),
            'documents_database': bool(self.get('notion.databases.documents'))
        }
    
    def _check_ollama_installed(self) -> bool:
        """Check if Ollama is installed and running."""
        try:
            import requests
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def create_sample_config(self) -> bool:
        """Create a sample configuration file with instructions."""
        sample_config = {
            'llm': {
                'primary': 'ollama',  # Options: ollama, openai, anthropic
                'model': 'llama3.1:8b',  # Ollama model name
                'fallback_enabled': False,  # Enable fallback to other providers
                'openai_api_key': '',  # Your OpenAI API key (if using fallback)
                'anthropic_api_key': ''  # Your Anthropic API key (if using fallback)
            },
            'notion': {
                'api_key': '',  # Your Notion integration token
                'databases': {
                    'tasks': '',  # Database ID for tasks
                    'meetings': '',  # Database ID for meetings
                    'research': '',  # Database ID for research notes
                    'documents': ''  # Database ID for documents
                }
            },
            'apps': {
                'auto_start': False,  # Start apps automatically on login
                'check_updates': True,  # Check for updates
                'log_level': 'INFO'  # Logging level
            },
            'shortcuts': {
                'global_hotkey': 'Cmd+Shift+A',  # Global hotkey for quick access
                'quick_capture': 'Cmd+Shift+Q'  # Quick capture hotkey
            }
        }
        
        try:
            with open(self.config_path, 'w') as f:
                yaml.dump(sample_config, f, default_flow_style=False, indent=2)
            return True
        except Exception as e:
            print(f"Error creating sample config: {e}")
            return False
