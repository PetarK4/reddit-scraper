#!/usr/bin/env python3
"""
Main entry point for the Reddit Scraper Application.
This script initializes the application and integrates all modules.
"""

import sys
import os

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scraper.scraper import RedditScraper
from scorer.scorer import RelevanceScorer
from gui.gui import RedditScraperGUI

def main():
    """
    Main function to initialize and run the Reddit Scraper Application.
    """
    # Initialize the scraper
    scraper = RedditScraper()
    
    # Initialize the relevance scorer
    scorer = RelevanceScorer()
    
    # Initialize the GUI
    gui = RedditScraperGUI(scraper, scorer)
    
    # Run the GUI
    gui.run()

if __name__ == "__main__":
    main()