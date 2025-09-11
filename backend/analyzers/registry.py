from typing import Dict, Type, List
from .base import BaseAnalyzer
from .ai_detector import AIDetectorAnalyzer
from .sentiment_analyzer import SentimentAnalyzer

class AnalyzerRegistry:
    """Registry for managing all available analyzers"""
    
    def __init__(self):
        self._analyzers: Dict[str, Type[BaseAnalyzer]] = {}
        self._register_default_analyzers()
    
    def _register_default_analyzers(self):
        """Register the default analyzers"""
        self.register_analyzer("ai_detector", AIDetectorAnalyzer)
        self.register_analyzer("sentiment", SentimentAnalyzer)
    
    def register_analyzer(self, key: str, analyzer_class: Type[BaseAnalyzer]):
        """Register a new analyzer"""
        self._analyzers[key] = analyzer_class
    
    def get_analyzer(self, key: str) -> BaseAnalyzer:
        """Get an analyzer instance by key"""
        if key not in self._analyzers:
            raise ValueError(f"Analyzer '{key}' not found")
        return self._analyzers[key]()
    
    def list_analyzers(self) -> List[Dict[str, str]]:
        """List all available analyzers with their info"""
        analyzers = []
        for key, analyzer_class in self._analyzers.items():
            instance = analyzer_class()
            analyzers.append({
                "key": key,
                "name": instance.get_analyzer_name(),
                "description": instance.get_analyzer_description()
            })
        return analyzers
    
    def get_analyzer_keys(self) -> List[str]:
        """Get all available analyzer keys"""
        return list(self._analyzers.keys())

# Global registry instance
registry = AnalyzerRegistry()
