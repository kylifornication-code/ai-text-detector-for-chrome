from abc import ABC, abstractmethod
from typing import Dict, Any
import openai
import os
import json

class BaseAnalyzer(ABC):
    """Base class for all text analyzers"""
    
    def __init__(self):
        self.openai_client = openai
        self.openai_client.api_key = os.getenv("OPENAI_API_KEY")
    
    @abstractmethod
    def get_analyzer_name(self) -> str:
        """Return the name of this analyzer"""
        pass
    
    @abstractmethod
    def get_analyzer_description(self) -> str:
        """Return a description of what this analyzer does"""
        pass
    
    @abstractmethod
    def create_prompt(self, text: str) -> str:
        """Create the prompt to send to OpenAI"""
        pass
    
    @abstractmethod
    def parse_response(self, response: str) -> Dict[str, Any]:
        """Parse the OpenAI response into a standardized format"""
        pass
    
    async def analyze(self, text: str) -> Dict[str, Any]:
        """Main analysis method that handles the OpenAI API call"""
        prompt = self.create_prompt(text)
        
        try:
            response = self.openai_client.ChatCompletion.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            
            content = response.choices[0].message.content.strip()
            
            # Remove Markdown code block if present
            if content.startswith("```"):
                content = content.split('\n', 1)[1]  # Remove the first line (```json or ```)
                content = content.rsplit('```', 1)[0].strip()  # Remove the last ```
            
            return self.parse_response(content)
            
        except Exception as e:
            print(f"Exception in {self.get_analyzer_name()}:", e)
            return {
                "error": True,
                "message": f"Analysis failed: {str(e)}",
                "analyzer": self.get_analyzer_name()
            }
