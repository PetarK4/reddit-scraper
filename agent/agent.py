#!/usr/bin/env python3
"""
Autonomous Discovery Agent for Kilo Code Promotion.
This module implements an autonomous agent that finds Reddit posts and comments
where Kilo Code can be promoted naturally.
"""

import json
import os
import sys
import time
import random
from typing import Dict, List, Optional, Any

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scraper.scraper import RedditScraper
from scorer.scorer import RelevanceScorer


class KiloCodeDiscoveryAgent:
    """
    Autonomous discovery agent for finding Reddit posts and comments
    where Kilo Code can be promoted naturally.
    """
    
    def __init__(self):
        """
        Initialize the Kilo Code Discovery Agent.
        """
        self.scraper = RedditScraper()
        self.scorer = RelevanceScorer()
        self.kilo_knowledge = self._load_kilo_knowledge()
        
    def _load_kilo_knowledge(self) -> Dict[str, Any]:
        """
        Load the Kilo Knowledge Base from file or use default knowledge.
        
        Returns:
            Dict[str, Any]: Kilo Code knowledge base
        """
        try:
            # Determine the project root dynamically
            current_file_folder = os.path.dirname(os.path.abspath(__file__))  # agent/
            project_root = os.path.dirname(os.path.dirname(current_file_folder))  # reddit_scraper/
            
            # Full path to kilo_knowledge.json
            kb_path = os.path.join(project_root, "data", "kilo_knowledge.json")
            
            with open(kb_path, 'r', encoding='utf-8') as file:
                print(f"SUCCESS: Loaded Kilo Knowledge Base from {kb_path}")
                return json.load(file)
        
        except FileNotFoundError:
            print("WARNING: Kilo Knowledge Base file not found. Using default knowledge.")
            return {
                "product": "Kilo Code",
                "description": "Kilo Code is an AI-powered coding assistant that helps developers organize, refactor, and optimize their code efficiently.",
                "problems_it_solves": [
                    "Code organization",
                    "Project structure", 
                    "Code refactoring",
                    "Finding bugs faster",
                    "Understanding complex codebases",
                    "Managing multiple projects"
                ],
                "keywords": [
                    "Kilo Code",
                    "AI coding assistant",
                    "code optimization",
                    "refactoring",
                    "project management",
                    "developer tools"
                ]
            }
    
    def discover_opportunities(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Discover Reddit posts and comments where Kilo Code can be promoted.
        
        Args:
            query (str): The search query to find relevant content.
            limit (int): Maximum number of results to return.
            
        Returns:
            List[Dict[str, Any]]: List of discovery opportunities sorted by relevance.
        """
        print(f"INFO: Starting discovery for query: '{query}'")
        
        try:
            # Step 1: Scrape Reddit using the scraper module
            print("INFO: Scraping Reddit...")
            scraped_results = self.scraper.scrape_reddit(query, limit)
            
            # Step 2: Score each result for relevance
            print("INFO: Scoring results for relevance...")
            scored_results = []
            
            for result in scraped_results:
                try:
                    # Score the content
                    relevance_score = self.scorer.score_relevance(result['content'])
                    
                    # Add additional scoring based on Kilo Knowledge Base
                    knowledge_score = self._score_against_knowledge_base(result['content'])
                    
                    # Combine scores (weighted average)
                    final_score = int(0.7 * relevance_score + 0.3 * knowledge_score)
                    
                    # Add scoring information to result
                    result['relevance_score'] = final_score
                    result['knowledge_score'] = knowledge_score
                    result['scoring_details'] = {
                        'relevance_score': relevance_score,
                        'knowledge_score': knowledge_score,
                        'final_score': final_score
                    }
                    
                    scored_results.append(result)
                    
                except Exception as scoring_error:
                    print(f"WARNING: Error scoring result: {scoring_error}")
                    continue
            
            # Step 3: Sort results by final relevance score
            scored_results.sort(key=lambda x: x['relevance_score'], reverse=True)
            
            # Step 4: Add promotion suggestions
            print("INFO: Generating promotion suggestions...")
            final_results = []
            
            for result in scored_results:
                try:
                    promotion_suggestion = self._generate_promotion_suggestion(result)
                    result['promotion_suggestion'] = promotion_suggestion
                    final_results.append(result)
                except Exception as suggestion_error:
                    print(f"WARNING: Error generating promotion suggestion: {suggestion_error}")
                    result['promotion_suggestion'] = "Natural promotion opportunity identified."
                    final_results.append(result)
            
            print(f"SUCCESS: Discovery completed. Found {len(final_results)} opportunities.")
            return final_results
            
        except Exception as e:
            print(f"ERROR: Error during discovery: {e}")
            return self._handle_error_and_suggest_fix(e)
    
    def _score_against_knowledge_base(self, text: str) -> int:
        """
        Score text against the Kilo Knowledge Base for additional relevance.
        
        Args:
            text (str): Text to score
            
        Returns:
            int: Knowledge-based relevance score (0-100)
        """
        score = 0
        text_lower = text.lower()
        
        # Score based on problems Kilo Code solves
        for problem in self.kilo_knowledge.get("problems_it_solves", []):
            if problem.lower() in text_lower:
                score += 15
        
        # Score based on keywords
        for keyword in self.kilo_knowledge.get("keywords", []):
            if keyword.lower() in text_lower:
                score += 10
        
        # Score based on product name
        if "kilo code" in text_lower:
            score += 25
        
        # Ensure score is within bounds
        return min(max(score, 0), 100)
    
    def _generate_promotion_suggestion(self, result: Dict[str, Any]) -> str:
        """
        Generate a natural promotion suggestion based on the content.
        
        Args:
            result (Dict[str, Any]): Scored Reddit result
            
        Returns:
            str: Promotion suggestion
        """
        content = result['content'].lower()
        
        # Analyze content to determine appropriate promotion approach
        if any(problem.lower() in content for problem in self.kilo_knowledge.get("problems_it_solves", [])):
            return (f"This post discusses {self.kilo_knowledge['product']} related problems. "
                   f"Suggest mentioning how {self.kilo_knowledge['product']} can help with "
                   f"these specific issues.")
        
        elif any(keyword.lower() in content for keyword in self.kilo_knowledge.get("keywords", [])):
            return (f"This post contains relevant keywords. "
                   f"Suggest sharing personal experience with {self.kilo_knowledge['product']} "
                   f"in this context.")
        
        else:
            return (f"This post is generally relevant to software development. "
                   f"Suggest mentioning {self.kilo_knowledge['product']} as a helpful tool "
                   f"for developers working on similar projects.")
    
    def _handle_error_and_suggest_fix(self, error: Exception) -> List[Dict[str, Any]]:
        """
        Handle errors and suggest fixes.
        
        Args:
            error (Exception): The error that occurred
            
        Returns:
            List[Dict[str, Any]]: Error response with suggestions
        """
        error_type = type(error).__name__
        suggestions = []
        
        if "connection" in str(error).lower() or "timeout" in str(error).lower():
            suggestions = [
                "Check your internet connection",
                "Verify Reddit is accessible",
                "Try again later if Reddit is down",
                "Consider using a VPN if you're in a restricted region"
            ]
        
        elif "rate limit" in str(error).lower() or "429" in str(error):
            suggestions = [
                "Wait before making more requests",
                "Reduce the number of concurrent requests",
                "Increase delay between requests",
                "Consider using official Reddit API with proper authentication"
            ]
        
        elif "not found" in str(error).lower() or "404" in str(error):
            suggestions = [
                "Verify the search query is valid",
                "Check if the subreddit exists",
                "Try a more general search term"
            ]
        
        else:
            suggestions = [
                "Check the error message for details",
                "Verify your search query",
                "Try again with different parameters",
                "Report the issue if it persists"
            ]
        
        return [{
            "error": str(error),
            "error_type": error_type,
            "suggestions": suggestions,
            "status": "error"
        }]
    
    def search_and_return_json(self, query: str, limit: int = 10) -> str:
        """
        Search Reddit and return results in JSON format.
        
        Args:
            query (str): Search query
            limit (int): Maximum number of results
            
        Returns:
            str: JSON formatted results
        """
        results = self.discover_opportunities(query, limit)
        
        # Convert to JSON with proper formatting
        try:
            json_results = json.dumps({
                "query": query,
                "timestamp": int(time.time()),
                "results_count": len(results),
                "results": results,
                "status": "success",
                "agent_info": {
                    "name": "Kilo Code Discovery Agent",
                    "version": "1.0.0",
                    "description": "Autonomous agent for finding Kilo Code promotion opportunities"
                }
            }, indent=2, ensure_ascii=False)
            
            return json_results
            
        except Exception as json_error:
            return json.dumps({
                "error": f"Failed to convert results to JSON: {json_error}",
                "status": "error"
            }, indent=2)


def main():
    """
    Main function for testing the discovery agent.
    """
    agent = KiloCodeDiscoveryAgent()
    
    # Example usage
    print("INFO: Kilo Code Discovery Agent")
    print("Enter your search query (or 'exit' to quit):")
    
    while True:
        query = input(">>> ")
        
        if query.lower() == 'exit':
            break
            
        if query:
            # Get results as JSON
            json_results = agent.search_and_return_json(query, limit=5)
            print("\n" + json_results + "\n")
        else:
            print("Please enter a valid query.")


if __name__ == "__main__":
    main()