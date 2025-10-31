"""
Research & Learning Assistant - Menu Bar App
AI-powered math solver, flashcard generator, and research paper recommender.
"""

import rumps
import sys
import os
import threading
import json
import re
from datetime import datetime
from typing import List, Dict

# Add shared utilities to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared_utils'))

from llm_client import LLMClient
from notion_client import NotionClient
from config_handler import ConfigHandler


class ResearchLearningApp(rumps.App):
    def __init__(self):
        super(ResearchLearningApp, self).__init__("LearnAI", icon="🧠")
        
        # Initialize clients
        self.config = ConfigHandler()
        self.llm = LLMClient()
        self.notion = NotionClient()
        
        # Menu structure
        self.menu = [
            "Solve Math Problem",
            "Explain Concept",
            "Generate Flashcards",
            "Research Papers",
            "Study Session",
            None,
            "Recent Sessions",
            "Save to Notion",
            None,
            "Settings",
            "Quit"
        ]
        
        # Learning data
        self.flashcards = []
        self.study_sessions = []
        self.recent_queries = []
        self.load_data()
    
    @rumps.clicked("Solve Math Problem")
    def solve_math_problem(self, _):
        """Solve a math problem with step-by-step solution."""
        window = rumps.Window(
            message="Enter your math problem:",
            title="Solve Math Problem",
            default_text="",
            ok="Solve",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            problem = response.text.strip()
            if problem:
                self._solve_math_problem(problem)
    
    @rumps.clicked("Explain Concept")
    def explain_concept(self, _):
        """Explain a concept with detailed explanation."""
        window = rumps.Window(
            message="What concept would you like explained?",
            title="Explain Concept",
            default_text="",
            ok="Explain",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            concept = response.text.strip()
            if concept:
                self._explain_concept(concept)
    
    @rumps.clicked("Generate Flashcards")
    def generate_flashcards(self, _):
        """Generate flashcards from text or notes."""
        window = rumps.Window(
            message="Paste your notes or text to generate flashcards:",
            title="Generate Flashcards",
            default_text="",
            ok="Generate",
            cancel="Cancel",
            dimensions=(600, 300)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            text = response.text.strip()
            if text:
                self._generate_flashcards(text)
    
    @rumps.clicked("Research Papers")
    def research_papers(self, _):
        """Get research paper recommendations."""
        window = rumps.Window(
            message="What topic are you researching?",
            title="Research Papers",
            default_text="",
            ok="Search",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            topic = response.text.strip()
            if topic:
                self._research_papers(topic)
    
    @rumps.clicked("Study Session")
    def study_session(self, _):
        """Start a focused study session with AI-generated questions."""
        window = rumps.Window(
            message="What topic would you like to study?",
            title="Study Session",
            default_text="",
            ok="Start Session",
            cancel="Cancel",
            dimensions=(500, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            topic = response.text.strip()
            if topic:
                self._start_study_session(topic)
    
    @rumps.clicked("Recent Sessions")
    def show_recent_sessions(self, _):
        """Show recent study sessions and queries."""
        if not self.recent_queries:
            rumps.alert("No Recent Sessions", "Start some study sessions first!")
            return
        
        session_list = "\n".join([f"• {query['type']} - {query['topic']} ({query['date']})" 
                                 for query in self.recent_queries[-10:]])
        
        window = rumps.Window(
            message=f"Recent Study Sessions:\n\n{session_list}",
            title="Recent Sessions",
            ok="Close",
            dimensions=(500, 300)
        )
        window.run()
    
    @rumps.clicked("Save to Notion")
    def save_to_notion(self, _):
        """Save study materials to Notion."""
        if not self.recent_queries:
            rumps.alert("No Study Materials", "Generate some study materials first!")
            return
        
        # Show material selection
        material_list = "\n".join([f"{i+1}. {query['type']} - {query['topic']}" 
                                  for i, query in enumerate(self.recent_queries[-5:])])
        
        window = rumps.Window(
            message=f"Select material to save:\n\n{material_list}\n\nEnter number:",
            title="Save to Notion",
            default_text="1",
            ok="Save",
            cancel="Cancel",
            dimensions=(400, 200)
        )
        
        response = window.run()
        if response.clicked == 1:  # OK clicked
            try:
                material_index = int(response.text.strip()) - 1
                if 0 <= material_index < len(self.recent_queries):
                    self._save_material_to_notion(self.recent_queries[material_index])
                else:
                    rumps.alert("Invalid Selection", "Please enter a valid number.")
            except ValueError:
                rumps.alert("Invalid Input", "Please enter a number.")
    
    @rumps.clicked("Settings")
    def settings(self, _):
        """Open settings window."""
        window = rumps.Window(
            message="Research & Learning Assistant Settings",
            title="Settings",
            ok="Close",
            dimensions=(400, 200)
        )
        window.run()
    
    def _solve_math_problem(self, problem: str):
        """Solve a math problem using AI."""
        self.title = "🧠 Solving..."
        
        thread = threading.Thread(target=self._run_math_solving, args=(problem,))
        thread.daemon = True
        thread.start()
    
    def _run_math_solving(self, problem: str):
        """Run math solving in background thread."""
        try:
            system_prompt = """You are a mathematics tutor helping a Berkeley student.
Solve problems step-by-step with clear explanations.
Focus on linear algebra, calculus, and mathematical concepts relevant to computer science and bioengineering."""
            
            prompt = f"""Solve this math problem step-by-step:

{problem}

Provide:
1. Step-by-step solution
2. Explanation of each step
3. Final answer
4. Key concepts used
5. Related problems to practice

Make it clear and educational."""
            
            solution = self.llm.generate(prompt, system_prompt, max_tokens=1200)
            
            # Create query record
            query_record = {
                'type': 'Math Problem',
                'topic': problem[:50] + "..." if len(problem) > 50 else problem,
                'content': solution,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_queries.append(query_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=solution,
                title="Math Problem Solved",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "🧠"
            
        except Exception as e:
            self.title = "🧠"
            rumps.alert("Solving Error", f"Failed to solve problem: {str(e)}")
    
    def _explain_concept(self, concept: str):
        """Explain a concept using AI."""
        self.title = "🧠 Explaining..."
        
        thread = threading.Thread(target=self._run_concept_explanation, args=(concept,))
        thread.daemon = True
        thread.start()
    
    def _run_concept_explanation(self, concept: str):
        """Run concept explanation in background thread."""
        try:
            system_prompt = """You are a knowledgeable tutor helping a Berkeley student.
Explain concepts clearly and comprehensively.
Focus on computer science, bioengineering, linear algebra, and related fields.
Use examples and analogies to make concepts clear."""
            
            prompt = f"""Explain this concept in detail:

{concept}

Include:
1. Clear definition
2. Key components and principles
3. Real-world examples
4. Applications in CS/bioengineering
5. Related concepts
6. Practice problems or exercises

Make it comprehensive but accessible."""
            
            explanation = self.llm.generate(prompt, system_prompt, max_tokens=1000)
            
            # Create query record
            query_record = {
                'type': 'Concept Explanation',
                'topic': concept,
                'content': explanation,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_queries.append(query_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=explanation,
                title="Concept Explained",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "🧠"
            
        except Exception as e:
            self.title = "🧠"
            rumps.alert("Explanation Error", f"Failed to explain concept: {str(e)}")
    
    def _generate_flashcards(self, text: str):
        """Generate flashcards from text."""
        self.title = "🧠 Generating..."
        
        thread = threading.Thread(target=self._run_flashcard_generation, args=(text,))
        thread.daemon = True
        thread.start()
    
    def _run_flashcard_generation(self, text: str):
        """Run flashcard generation in background thread."""
        try:
            system_prompt = """You are a study assistant helping a Berkeley student.
Generate effective flashcards from study material.
Focus on key concepts, definitions, and important information."""
            
            prompt = f"""Generate flashcards from this study material:

{text}

Create 5-10 flashcards with:
- Clear, concise questions
- Accurate, detailed answers
- Key concepts and definitions
- Important formulas or equations

Format as:
Q: [Question]
A: [Answer]

Q: [Question]
A: [Answer]"""
            
            flashcards_text = self.llm.generate(prompt, system_prompt, max_tokens=1000)
            
            # Parse flashcards
            flashcards = self._parse_flashcards(flashcards_text)
            
            # Create query record
            query_record = {
                'type': 'Flashcards',
                'topic': f"Flashcards from {text[:30]}...",
                'content': flashcards_text,
                'flashcards': flashcards,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_queries.append(query_record)
            self.flashcards.extend(flashcards)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=flashcards_text,
                title="Flashcards Generated",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "🧠"
            
        except Exception as e:
            self.title = "🧠"
            rumps.alert("Generation Error", f"Failed to generate flashcards: {str(e)}")
    
    def _research_papers(self, topic: str):
        """Get research paper recommendations."""
        self.title = "🧠 Researching..."
        
        thread = threading.Thread(target=self._run_research_recommendations, args=(topic,))
        thread.daemon = True
        thread.start()
    
    def _run_research_recommendations(self, topic: str):
        """Run research recommendations in background thread."""
        try:
            system_prompt = """You are a research assistant helping a Berkeley student.
Recommend relevant research papers and academic resources.
Focus on computer science, bioengineering, and related fields."""
            
            prompt = f"""Recommend research papers and academic resources for this topic:

{topic}

Provide:
1. 3-5 key research papers with brief descriptions
2. Important authors in the field
3. Key journals and conferences
4. Recent developments and trends
5. Related subfields to explore

Focus on high-quality, recent research."""
            
            recommendations = self.llm.generate(prompt, system_prompt, max_tokens=1000)
            
            # Create query record
            query_record = {
                'type': 'Research Papers',
                'topic': topic,
                'content': recommendations,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_queries.append(query_record)
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=recommendations,
                title="Research Recommendations",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "🧠"
            
        except Exception as e:
            self.title = "🧠"
            rumps.alert("Research Error", f"Failed to get recommendations: {str(e)}")
    
    def _start_study_session(self, topic: str):
        """Start a study session with AI-generated questions."""
        self.title = "🧠 Studying..."
        
        thread = threading.Thread(target=self._run_study_session, args=(topic,))
        thread.daemon = True
        thread.start()
    
    def _run_study_session(self, topic: str):
        """Run study session in background thread."""
        try:
            system_prompt = """You are a study coach helping a Berkeley student.
Create a focused study session with questions and exercises.
Focus on active learning and understanding."""
            
            prompt = f"""Create a study session for this topic:

{topic}

Include:
1. Key concepts to review
2. 5-7 practice questions with answers
3. Common mistakes to avoid
4. Study tips and strategies
5. Next steps for deeper learning

Make it interactive and educational."""
            
            study_session = self.llm.generate(prompt, system_prompt, max_tokens=1200)
            
            # Create query record
            query_record = {
                'type': 'Study Session',
                'topic': topic,
                'content': study_session,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.recent_queries.append(query_record)
            self.study_sessions.append({
                'topic': topic,
                'content': study_session,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            self.save_data()
            
            # Show results
            window = rumps.Window(
                message=study_session,
                title="Study Session Ready",
                ok="Close",
                dimensions=(600, 400)
            )
            window.run()
            
            self.title = "🧠"
            
        except Exception as e:
            self.title = "🧠"
            rumps.alert("Study Session Error", f"Failed to create study session: {str(e)}")
    
    def _parse_flashcards(self, flashcards_text: str) -> List[Dict[str, str]]:
        """Parse flashcards from text."""
        flashcards = []
        lines = flashcards_text.split('\n')
        
        current_q = ""
        current_a = ""
        
        for line in lines:
            line = line.strip()
            if line.startswith('Q:'):
                if current_q and current_a:
                    flashcards.append({'question': current_q, 'answer': current_a})
                current_q = line[2:].strip()
                current_a = ""
            elif line.startswith('A:'):
                current_a = line[2:].strip()
        
        # Add the last flashcard
        if current_q and current_a:
            flashcards.append({'question': current_q, 'answer': current_a})
        
        return flashcards
    
    def _save_material_to_notion(self, material: dict):
        """Save study material to Notion."""
        try:
            if not self.config.is_configured():
                rumps.alert("Configuration Required", 
                           "Please configure Notion API key and database IDs in settings.")
                return
            
            # Create research note in Notion
            notion_id = self.notion.create_research_note(
                title=f"{material['type']}: {material['topic']}",
                content=material['content'],
                tags=[material['type']],
                source="Research & Learning Assistant"
            )
            
            if notion_id:
                material['notion_id'] = notion_id
                self.save_data()
                rumps.alert("Saved to Notion", f"Study material '{material['topic']}' saved successfully!")
            else:
                rumps.alert("Save Failed", "Failed to save study material to Notion.")
                
        except Exception as e:
            rumps.alert("Save Error", f"Failed to save to Notion: {str(e)}")
    
    def save_data(self):
        """Save learning data to files."""
        try:
            with open('flashcards.json', 'w') as f:
                json.dump(self.flashcards, f, indent=2)
            
            with open('study_sessions.json', 'w') as f:
                json.dump(self.study_sessions, f, indent=2)
            
            with open('recent_queries.json', 'w') as f:
                json.dump(self.recent_queries, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def load_data(self):
        """Load learning data from files."""
        try:
            if os.path.exists('flashcards.json'):
                with open('flashcards.json', 'r') as f:
                    self.flashcards = json.load(f)
            
            if os.path.exists('study_sessions.json'):
                with open('study_sessions.json', 'r') as f:
                    self.study_sessions = json.load(f)
            
            if os.path.exists('recent_queries.json'):
                with open('recent_queries.json', 'r') as f:
                    self.recent_queries = json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            self.flashcards = []
            self.study_sessions = []
            self.recent_queries = []


if __name__ == "__main__":
    app = ResearchLearningApp()
    app.run()
