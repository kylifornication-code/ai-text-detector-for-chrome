from .base import BaseAnalyzer
from typing import Dict, Any
import json

class SentimentAnalyzer(BaseAnalyzer):
    """Analyzer for sentiment analysis of text"""
    
    def get_analyzer_name(self) -> str:
        return "Sentiment Analyzer"
    
    def get_analyzer_description(self) -> str:
        return "Analyzes the emotional tone and sentiment of text"
    
    def create_prompt(self, text: str) -> str:
        return f"""
You are an expert in sentiment analysis. Analyze the emotional tone and sentiment of the following text.

Text:
{text}

Respond only in this JSON format:
{{"sentiment": "<Positive/Negative/Neutral>", "confidence": "<Low/Medium/High>", "emotions": ["<list of detected emotions>"], "explanation": "<brief explanation of the analysis>"}}
"""
    
    def parse_response(self, response: str) -> Dict[str, Any]:
        try:
            result = json.loads(response)
            return {
                "analyzer": self.get_analyzer_name(),
                "sentiment": result.get("sentiment", "Unknown"),
                "confidence": result.get("confidence", "Unknown"),
                "emotions": result.get("emotions", []),
                "explanation": result.get("explanation", "No explanation provided"),
                "error": False
            }
        except json.JSONDecodeError:
            return {
                "analyzer": self.get_analyzer_name(),
                "sentiment": "Unknown",
                "confidence": "Unknown",
                "emotions": [],
                "explanation": "Could not parse AI response",
                "error": True
            }
