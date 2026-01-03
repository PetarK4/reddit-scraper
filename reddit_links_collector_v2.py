#!/usr/bin/env python3
"""
Reddit Links Collector for Kilo Code - Alternative Approach
Uses Reddit's native search API instead of Google scraping
"""

import json
import os
import sys
import time
import random
import requests
from datetime import datetime
from typing import List, Dict
from scraper.scraper import RedditScraper

def search_reddit_directly(query: str, limit: int = 25) -> List[Dict[str, str]]:
    """
    Search Reddit directly using Reddit's search endpoint.
    
    Args:
        query: Search query
        limit: Maximum number of results
        
    Returns:
        List of Reddit posts
    """
    results = []
    
    # Reddit search URL format
    search_url = f"https://www.reddit.com/search.json?q={query.replace(' ', '+')}&sort=new&limit={limit}"
    
    print(f"[INFO] Searching Reddit directly: {query}")
    print(f"[INFO] URL: {search_url}")
    
    try:
        # Create a new session for this search
        session = requests.Session()
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'application/json',
            'Accept-Language': 'en-US,en;q=0.9',
        })
        
        response = session.get(search_url, timeout=15)
        
        if response.status_code == 429:
            print(f"[WARNING] Rate limited, waiting...")
            time.sleep(10)
            response = session.get(search_url, timeout=15)
        
        if response.status_code == 403:
            print(f"[ERROR] Access forbidden (403)")
            return []
            
        response.raise_for_status()
        
        data = response.json()
        
        # Extract posts from Reddit's JSON response
        if 'data' in data and 'children' in data['data']:
            posts = data['data']['children']
            
            for post_data in posts:
                if post_data['kind'] == 't3':  # Link post
                    post = post_data['data']
                    
                    # Extract relevant information
                    result = {
                        'url': f"https://reddit.com{post['permalink']}",
                        'title': post.get('title', 'No title'),
                        'content': post.get('selftext', '') or '[Link post]',
                        'subreddit': post.get('subreddit', 'unknown'),
                        'time_posted': datetime.fromtimestamp(post.get('created_utc', 0)).isoformat(),
                        'type': 'self' if post.get('is_self') else 'link',
                        'score': post.get('score', 0),
                        'num_comments': post.get('num_comments', 0),
                    }
                    results.append(result)
        
        print(f"[INFO] Found {len(results)} posts from Reddit search")
        return results
        
    except Exception as e:
        print(f"[ERROR] Reddit search failed: {e}")
        return []

def collect_reddit_links_alternative() -> List[Dict[str, str]]:
    """
    Collect Reddit links using direct Reddit search (alternative approach).
    
    Returns:
        List of collected Reddit posts with metadata
    """
    
    # Define search queries focused on Kilo Code and related topics
    search_queries = [
        # Direct Kilo Code searches
        '"Kilo Code"',
        '"kilo code"', 
        '"KiloCode"',
        
        # AI coding assistant searches
        '"AI coding assistant"',
        '"coding assistant"',
        '"AI code assistant"',
        '"code completion AI"',
        
        # VS Code and IDE searches
        '"VS Code AI"',
        '"VS Code assistant"',
        '"AI IDE"',
        '"intelligent code completion"',
        
        # JetBrains searches  
        '"JetBrains AI"',
        '"JetBrains assistant"',
        
        # General AI programming tools
        '"AI programming assistant"',
        '"programmer AI assistant"',
        '"AI powered IDE"',
    ]
    
    all_results = []
    seen_urls = set()
    
    print(f"[INFO] Starting Reddit links collection (Alternative Method)...")
    print(f"[INFO] Total queries to process: {len(search_queries)}")
    
    for i, query in enumerate(search_queries, 1):
        print(f"\n{'='*60}")
        print(f"[INFO] Processing query {i}/{len(search_queries)}: {query}")
        print(f"{'='*60}")
        
        try:
            # Search Reddit directly
            results = search_reddit_directly(query, limit=15)
            
            # Filter out duplicates and add new results
            new_results = 0
            for result in results:
                url = result.get('url', '')
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    all_results.append(result)
                    new_results += 1
            
            print(f"[INFO] Found {len(results)} results, {new_results} new unique posts")
            
            # Add delay between requests
            delay = random.uniform(2, 4)
            print(f"[INFO] Waiting {delay:.1f} seconds...")
            time.sleep(delay)
            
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
            "collection_purpose": "Find Reddit posts about Kilo Code for actionable commenting",
            "method": "Reddit native search API",
            "search_focus": [
                "Kilo Code mentions",
                "AI coding assistants", 
                "VS Code / JetBrains workflows",
                "AI programming tools discussions"
            ]
        },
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
        print("Reddit Links Collector for Kilo Code (Alternative Method)")
        print("=" * 60)
        
        # Collect Reddit links
        collected_posts = collect_reddit_links_alternative()
        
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
        for i, post in enumerate(collected_posts[:5], 1):
            print(f"{i}. [{post.get('subreddit', 'unknown')}] {post.get('title', 'No title')[:80]}...")
            print(f"   URL: {post.get('url', 'No URL')}")
            print(f"   Score: {post.get('score', 0)} | Comments: {post.get('num_comments', 0)}")
            print()
        
        return 0
        
    except Exception as e:
        print(f"[ERROR] Main execution failed: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)