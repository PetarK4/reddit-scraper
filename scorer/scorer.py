#!/usr/bin/env python3
"""
Relevance Scorer Module for the Reddit Scraper Application.
This module analyzes the relevance of scraped posts and comments for Kilo Code.
"""

from typing import Dict, List, Optional
import json
import os

class RelevanceScorer:
    """
    A class to score the relevance of Reddit posts and comments for Kilo Code.
    """
    
    def __init__(self):
        """
        Initialize the RelevanceScorer with the Kilo Knowledge Base.
        """
        self.kilo_knowledge = self.load_kilo_knowledge()
        self.using_default = False
    
    def load_kilo_knowledge(self) -> Dict[str, List[str]]:
        """
        Load the Kilo Knowledge Base from a JSON file using an absolute path.
        
        Returns:
            Dict[str, List[str]]: A dictionary containing keywords and contextual information about Kilo Code.
        """
        try:
            # Determine the project root dynamically
            current_file_folder = os.path.dirname(os.path.abspath(__file__))  # scorer/
            project_root = os.path.dirname(os.path.dirname(current_file_folder))  # reddit_scraper/
            
            # Full path to kilo_knowledge.json
            kb_path = os.path.join(project_root, "data", "kilo_knowledge.json")
            
            with open(kb_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                print(f"[SUCCESS] Loaded Kilo Knowledge Base from {kb_path}")
                
                # Extract keywords and create context from the knowledge base
                keywords = data.get("keywords", [])
                description = data.get("description", "")
                problems = data.get("problems_it_solves", [])
                
                # Create context strings for scoring
                context = []
                if description:
                    context.append(description)
                context.extend(problems)
                
                self.using_default = False
                return {
                    "keywords": keywords,
                    "context": context
                }
        
        except FileNotFoundError:
            print("WARNING: Kilo Knowledge Base file not found. Using default knowledge.")
            self.using_default = True
            return {
                "keywords": ["Kilo Code", "AI", "coding", "programming", "software"],
                "context": ["Kilo Code is an AI-powered coding assistant."]
            }
        except Exception as e:
            print(f"ERROR: Failed to load knowledge base: {e}")
            self.using_default = True
            return {
                "keywords": ["Kilo Code", "AI", "coding", "programming", "software"],
                "context": ["Kilo Code is an AI-powered coding assistant."]
            }
    
    def get_kb_status(self) -> Dict[str, any]:
        """
        Get the status of the Kilo Knowledge Base.
        
        Returns:
            Dict containing status information about the knowledge base.
        """
        return {
            "using_default": self.using_default,
            "message": "Kilo Knowledge Base file not found. Using default keywords." if self.using_default else "Kilo Knowledge Base loaded successfully.",
            "keywords": self.kilo_knowledge.get("keywords", []),
            "context": self.kilo_knowledge.get("context", [])
        }
    
    def score_relevance(self, text: str) -> int:
        """
        Score the relevance of a text for Kilo Code.
        
        Args:
            text (str): The text to score.
        
        Returns:
            int: The relevance score (0-100).
        """
        if not text:
            return 0
            
        score = 0
        text_lower = text.lower()
        
        # Check for keywords
        for keyword in self.kilo_knowledge.get("keywords", []):
            if keyword.lower() in text_lower:
                score += 20
        
        # Check for contextual relevance
        for context in self.kilo_knowledge.get("context", []):
            if context.lower() in text_lower:
                score += 30
        
        # Ensure the score is within the range [0, 100]
        return min(max(score, 0), 100)
