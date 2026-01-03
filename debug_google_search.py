#!/usr/bin/env python3
"""
Debug script to examine Google search results
"""

import requests
import random
from bs4 import BeautifulSoup
from scraper.scraper import RedditScraper

def debug_google_search():
    """Debug what Google search is returning"""
    
    # Initialize scraper
    scraper = RedditScraper()
    
    # Test with a simple query
    query = '"AI coding assistant" site:reddit.com'
    google_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    
    print(f"[DEBUG] Query: {query}")
    print(f"[DEBUG] Google URL: {google_url}")
    
    try:
        # Make the request
        print("[DEBUG] Making request to Google...")
        response = scraper.session.get(google_url, timeout=15)
        print(f"[DEBUG] Response status: {response.status_code}")
        print(f"[DEBUG] Response length: {len(response.text)}")
        
        # Check if we got blocked
        if response.status_code == 429:
            print("[DEBUG] Rate limited!")
            return
        
        # Parse the HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        print(f"[DEBUG] HTML parsed successfully")
        
        # Find all links
        all_links = []
        for link in soup.find_all('a', href=True):
            href = link['href']
            all_links.append(href)
        
        print(f"[DEBUG] Total links found: {len(all_links)}")
        
        # Look for Reddit links specifically
        reddit_links = []
        for link in all_links:
            if 'reddit.com' in link:
                reddit_links.append(link)
        
        print(f"[DEBUG] Reddit links found: {len(reddit_links)}")
        
        # Show first few links for debugging
        print(f"\n[DEBUG] First 10 links:")
        for i, link in enumerate(all_links[:10]):
            print(f"  {i+1}. {link}")
        
        if reddit_links:
            print(f"\n[DEBUG] First 5 Reddit links:")
            for i, link in enumerate(reddit_links[:5]):
                print(f"  {i+1}. {link}")
        
        # Try the extraction method
        print(f"\n[DEBUG] Testing _extract_reddit_post_urls...")
        extracted = scraper._extract_reddit_post_urls(reddit_links)
        print(f"[DEBUG] Extracted post URLs: {len(extracted)}")
        
        if extracted:
            print(f"[DEBUG] Sample extracted URLs:")
            for url in extracted[:3]:
                print(f"  - {url}")
        
    except Exception as e:
        print(f"[DEBUG] Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_google_search()