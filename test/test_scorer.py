#!/usr/bin/env python3
"""
Test script for the Relevance Scorer Module.
This script tests the functionality of the RelevanceScorer class.
"""

import sys
import os

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scorer.scorer import RelevanceScorer

def test_scorer():
    """
    Test the RelevanceScorer class.
    """
    scorer = RelevanceScorer()
    
    # Test scoring with sample texts
    texts = [
        "Kilo Code is an amazing tool for developers.",
        "I love using Kilo Code for my projects.",
        "This post is about something else."
    ]
    
    for text in texts:
        score = scorer.score_relevance(text)
        print(f"Text: {text}")
        print(f"Relevance Score: {score}")
        print("---")

if __name__ == "__main__":
    test_scorer()