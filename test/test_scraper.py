#!/usr/bin/env python3
"""
Test script for the Scraper Module.
This script tests the functionality of the RedditScraper class.
"""

import sys
import os

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scraper.scraper import RedditScraper

def test_scraper():
    """
    Test the RedditScraper class.
    """
    scraper = RedditScraper()
    
    # Test scraping with a sample query
    query = "Kilo Code"
    results = scraper.scrape_reddit(query, limit=5)
    
    print(f"Scraped {len(results)} results for query: {query}")
    for result in results:
        print(f"Title: {result['title']}")
        print(f"URL: {result['url']}")
        print(f"Subreddit: {result['subreddit']}")
        print(f"Type: {result['type']}")
        print(f"Time Posted: {result['time_posted']}")
        print(f"Content: {result['content']}")
        print("---")

if __name__ == "__main__":
    test_scraper()