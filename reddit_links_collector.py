#!/usr/bin/env python3
"""
Reddit Links Collector for Kilo Code
Collects Reddit links using Google site:reddit.com search queries
"""

import json
import os
import sys
from datetime import datetime
from typing import List, Dict
from scraper.scraper import RedditScraper

def collect_reddit_links() -> List[Dict[str, str]]:
    """
    Collect Reddit links using Google site:reddit.com search queries for Kilo Code.
    
    Returns:
        List[Dict[str, str]]: List of collected Reddit posts with metadata
    """
    
    # Initialize the scraper
    scraper = RedditScraper()
    
    # Define search queries for comprehensive coverage
    search_queries = [
        # Primary Kilo Code searches
        '"Kilo Code" site:reddit.com',
        '"kilo code" site:reddit.com', 
        '"KiloCode" site:reddit.com',
        
        # AI coding assistant searches
        '"AI coding assistant" site:reddit.com',
        '"coding assistant" site:reddit.com',
        '"AI code assistant" site:reddit.com',
        
        # VS Code specific searches
        '"VS Code AI" site:reddit.com',
        '"VS Code artificial intelligence" site:reddit.com',
        '"VS Code assistant" site:reddit.com',
        
        # JetBrains searches  
        '"JetBrains AI" site:reddit.com',
        '"JetBrains artificial intelligence" site:reddit.com',
        '"JetBrains assistant" site:reddit.com',
        
        # General coding assistant discussions
        '"code completion AI" site:reddit.com',
        '"intelligent code completion" site:reddit.com',
        '"AI powered IDE" site:reddit.com',
        '"programmer AI assistant" site:reddit.com',
    ]
    
    all_results = []
    seen_urls = set()  # To avoid duplicates
    
    print(f"[INFO] Starting Reddit links collection for Kilo Code...")
    print(f"[INFO] Total queries to process: {len(search_queries)}")
    
    for i, query in enumerate(search_queries, 1):
        print(f"\n{'='*60}")
        print(f"[INFO] Processing query {i}/{len(search_queries)}: {query}")
        print(f"{'='*60}")
        
        try:
            # Use the existing scraper to search Reddit
            # Set a reasonable limit per query to avoid overwhelming the system
            results = scraper.scrape_reddit(query, limit=8)
            
            # Filter out duplicates and add new results
            new_results = 0
            for result in results:
                url = result.get('url', '')
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    all_results.append(result)
                    new_results += 1
            
            print(f"[INFO] Found {len(results)} results, {new_results} new unique posts")
            
        except Exception as e:
            print(f"[ERROR] Failed to process query '{query}': {e}")
            continue
    
    print(f"\n[SUCCESS] Collection completed!")
    print(f"[INFO] Total unique Reddit posts collected: {len(all_results)}")
    
    return all_results

def save_to_json(data: List[Dict[str, str]], filename: str = "data/reddit_links_collected.json"):
    """
    Save collected Reddit links to a JSON file.
    
    Args:
        data: List of Reddit posts with metadata
        filename: Output JSON filename
    """
    
    # Ensure the data directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Prepare the output structure
    output_data = {
        "collection_info": {
            "collected_at": datetime.utcnow().isoformat() + "Z",
            "total_posts": len(data),
            "collection_purpose": "Find Reddit posts about Kilo Code for actionable commenting"
        },
        "search_topics": [
            "Kilo Code",
            "AI coding assistants", 
            "VS Code / JetBrains workflows",
            "Kilo Code tutorials, questions, discussions"
        ],
        "posts": data
    }
    
    # Save to JSON file
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"[SUCCESS] Saved {len(data)} Reddit posts to {filename}")
    return filename

def main():
    """Main execution function."""
    try:
        print("Reddit Links Collector for Kilo Code")
        print("=" * 50)
        
        # Collect Reddit links
        collected_posts = collect_reddit_links()
        
        if not collected_posts:
            print("[WARNING] No Reddit posts were collected!")
            return 1
        
        # Save results to JSON
        output_file = save_to_json(collected_posts)
        
        # Print summary
        print(f"\n{'='*60}")
        print("COLLECTION SUMMARY")
        print(f"{'='*60}")
        print(f"Total unique Reddit posts collected: {len(collected_posts)}")
        print(f"Results saved to: {output_file}")
        
        # Show sample of collected posts
        print(f"\nSample of collected posts:")
        for i, post in enumerate(collected_posts[:3], 1):
            print(f"{i}. [{post.get('subreddit', 'unknown')}] {post.get('title', 'No title')[:80]}...")
            print(f"   URL: {post.get('url', 'No URL')}")
            print()
        
        return 0
        
    except Exception as e:
        print(f"[ERROR] Main execution failed: {e}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)