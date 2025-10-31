"""
Shared LLM client for all productivity automation projects.
Supports Ollama (primary) with fallback to OpenAI/Anthropic.
"""

import requests
import json
import os
from typing import Optional, Dict, Any
import yaml


class LLMClient:
    def __init__(self, config_path: str = "config.yaml"):
        """Initialize LLM client with configuration."""
        self.config = self._load_config(config_path)
        self.ollama_url = "http://localhost:11434/api/generate"
        
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return yaml.safe_load(f)
        return {
            'llm': {
                'primary': 'ollama',
                'model': 'llama3.1:8b',
                'fallback_enabled': False,
                'openai_api_key': '',
                'anthropic_api_key': ''
            }
        }
    
    def generate(self, prompt: str, system_prompt: str = "", max_tokens: int = 1000) -> str:
        """
        Generate response using configured LLM.
        Tries Ollama first, falls back to other providers if enabled.
        """
        try:
            if self.config['llm']['primary'] == 'ollama':
                return self._ollama_generate(prompt, system_prompt, max_tokens)
            elif self.config['llm']['primary'] == 'openai' and self.config['llm']['fallback_enabled']:
                return self._openai_generate(prompt, system_prompt, max_tokens)
            elif self.config['llm']['primary'] == 'anthropic' and self.config['llm']['fallback_enabled']:
                return self._anthropic_generate(prompt, system_prompt, max_tokens)
            else:
                return self._ollama_generate(prompt, system_prompt, max_tokens)
        except Exception as e:
            print(f"LLM generation failed: {e}")
            return "Error: Could not generate response. Please check your LLM configuration."
    
    def _ollama_generate(self, prompt: str, system_prompt: str, max_tokens: int) -> str:
        """Generate response using Ollama."""
        model = self.config['llm']['model']
        
        payload = {
            "model": model,
            "prompt": f"{system_prompt}\n\n{prompt}" if system_prompt else prompt,
            "stream": False,
            "options": {
                "num_predict": max_tokens,
                "temperature": 0.7
            }
        }
        
        response = requests.post(self.ollama_url, json=payload, timeout=60)
        response.raise_for_status()
        
        result = response.json()
        return result.get('response', 'No response generated')
    
    def _openai_generate(self, prompt: str, system_prompt: str, max_tokens: int) -> str:
        """Generate response using OpenAI API."""
        import openai
        
        openai.api_key = self.config['llm']['openai_api_key']
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    def _anthropic_generate(self, prompt: str, system_prompt: str, max_tokens: int) -> str:
        """Generate response using Anthropic API."""
        import anthropic
        
        client = anthropic.Anthropic(api_key=self.config['llm']['anthropic_api_key'])
        
        response = client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return response.content[0].text
    
    def check_ollama_status(self) -> bool:
        """Check if Ollama is running and accessible."""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def get_available_models(self) -> list:
        """Get list of available Ollama models."""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model['name'] for model in data.get('models', [])]
        except:
            pass
        return []
