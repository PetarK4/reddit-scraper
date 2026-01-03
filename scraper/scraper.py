#!/usr/bin/env python3
"""
Scraper Module for the Reddit Scraper Application.
This module handles scraping Reddit posts using Google search + Reddit JSON API.
"""

import requests
import time
import random
import re
from bs4 import BeautifulSoup
from typing import List, Dict, Optional

class RedditScraper:
    """
    A class to scrape Reddit posts using Google search + Reddit JSON API.
    """
    
    def __init__(self):
        """
        Initialize the RedditScraper with default settings.
        """
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
        ]
        self.session = requests.Session()
        self._rotate_headers()
    
    def _rotate_headers(self):
        """Rotate user-agent and update headers."""
        self.headers = {
            "User-Agent": random.choice(self.user_agents),
            "Accept": "application/json, text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        }
        self.session.headers.update(self.headers)
    
    def _extract_reddit_post_urls(self, links: List[str]) -> List[str]:
        """
        Extract direct Reddit post URLs from a list of links.
        
        Args:
            links: List of URLs from Google search results.
            
        Returns:
            List of cleaned Reddit post URLs.
        """
        post_urls = []
        for link in links:
            # Skip /search?q= URLs - Reddit blocks them
            if '/search?' in link:
                continue
                
            # Extract the actual URL from Google redirect
            # Google redirects to actual URLs with format like: /url?q=...
            if link.startswith('/url?q='):
                link = link.split('/url?q=')[1]
                # Remove any additional params
                if '&' in link:
                    link = link.split('&')[0]
            
            # Ensure we have a full URL
            if not link.startswith('http'):
                if link.startswith('//'):
                    link = 'https:' + link
                else:
                    link = 'https://www.reddit.com' + link
            
            # Only include direct post URLs (not comments, user profiles, etc.)
            # Pattern: /r/subreddit/comments/xxxxxx/post-title/
            if '/r/' in link and '/comments/' in link:
                # Remove trailing slashes and clean up
                link = link.rstrip('/')
                # Skip if it has /user/ or is a comment thread
                if '/user/' in link.lower():
                    continue
                # Skip if it's a comment directly (has extra path after post id)
                parts = link.split('/comments/')
                if len(parts) > 1:
                    # Check if it's a comment URL (has more path segments after post id)
                    after_comments = parts[1]
                    # Post URL format: /r/subreddit/comments/xxxxxx/post-title/
                    # Comment URL format: /r/subreddit/comments/xxxxxx/post-title/comment_id/
                    if after_comments.count('/') > 2:
                        continue  # This is a comment, skip
                
                if link not in post_urls:
                    post_urls.append(link)
        
        return post_urls
    
    def _to_json_url(self, url: str) -> str:
        """
        Convert a Reddit post URL to its .json version.
        
        Args:
            url: The Reddit post URL.
            
 Returns:
            The .json version of the URL.
        """
        if url.endswith('.json'):
            return url
        return url + '.json'
    
    def scrape_reddit(self, query: str, limit: int = 10) -> List[Dict[str, str]]:
        """
        Scrape Reddit for posts based on a query using Google search + JSON API.
        
        Args:
            query (str): The search query.
            limit (int): The maximum number of results to return.
        
        Returns:
            List[Dict[str, str]]: A list of dictionaries containing scraped data.
        """
        results = []
        
        # Search Reddit using Google
        google_url = f"https://www.google.com/search?q=site:reddit.com+{query.replace(' ', '+')}"
        print(f"[INFO] Starting Reddit scrape for query: '{query}'")
        print(f"[INFO] Searching Google: {google_url}")
        
        try:
            # Fetch the Google search results
            print("[INFO] Fetching Google search results...")
            response = self.session.get(google_url, timeout=15)
            
            # Check if request was blocked
            if response.status_code == 429:
                print("[WARNING] Rate limited by Google, waiting and retrying...")
                time.sleep(random.uniform(5, 10))
                response = self.session.get(google_url, timeout=15)
            
            response.raise_for_status()
            print("[SUCCESS] Google search successful")
            
            # Parse the HTML content
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract all links from the search results
            all_links = []
            for link in soup.find_all('a', href=True):
                href = link['href']
                if 'reddit.com' in href:
                    all_links.append(href)
            
            print(f"[INFO] Found {len(all_links)} Reddit links from Google search")
            
            # Extract clean Reddit post URLs
            reddit_links = self._extract_reddit_post_urls(all_links)
            print(f"[INFO] Filtered to {len(reddit_links)} valid post URLs")
            
            # Scrape each Reddit link using JSON API
            for i, url in enumerate(reddit_links[:limit]):
                print(f"[INFO] Scraping Reddit post {i+1}/{min(len(reddit_links), limit)}: {url}")
                reddit_data = self.scrape_reddit_post(url)
                if reddit_data:
                    results.append(reddit_data)
                    print(f"[SUCCESS] Successfully scraped: {reddit_data.get('title', 'Untitled')}")
                else:
                    print(f"[ERROR] Failed to scrape: {url}")
                
                # Add a random delay to avoid rate limiting
                delay = random.uniform(2, 5)
                print(f"[INFO] Waiting {delay:.1f} seconds before next request...")
                time.sleep(delay)
                
                # Rotate user-agent occasionally
                if (i + 1) % 3 == 0:
                    self._rotate_headers()
                    print("[INFO] Rotated user-agent")
        
        except requests.exceptions.HTTPError as e:
            print(f"[ERROR] HTTP error during scraping: {e}")
            if e.response.status_code == 403:
                print("[ERROR] Access forbidden (403). Google or Reddit may be blocking requests.")
        except Exception as e:
            print(f"[ERROR] Error scraping Reddit: {e}")
            return []
        
        print(f"[SUCCESS] Completed scraping. Found {len(results)} valid results.")
        return results
    
    def scrape_reddit_post(self, url: str) -> Optional[Dict[str, str]]:
        """
        Scrape a single Reddit post using the JSON API.
        
        Args:
            url (str): The URL of the Reddit post.
        
        Returns:
            Optional[Dict[str, str]]: A dictionary containing the scraped data, or None if scraping fails.
        """
        try:
            # Convert to JSON URL
            json_url = self._to_json_url(url)
            print(f"[INFO] Fetching JSON API: {json_url}")
            
            # Fetch the Reddit post JSON
            response = self.session.get(json_url, timeout=15)
            
            # Check for rate limiting or blocking
            if response.status_code == 429:
                print("[WARNING] Rate limited by Reddit, waiting longer...")
                time.sleep(random.uniform(10, 20))
                response = self.session.get(json_url, timeout=15)
            
            if response.status_code == 403:
                print(f"[ERROR] Access forbidden (403) for {json_url}")
                return None
            
            response.raise_for_status()
            
            # Parse the JSON response
            data = response.json()
            
            # The JSON structure returns a list, first element is the post data
            if isinstance(data, list) and len(data) > 0:
                post_data = data[0]['data']['children'][0]['data']
            elif isinstance(data, dict) and 'data' in data:
                post_data = data['data']
            else:
                print(f"[ERROR] Unexpected JSON structure: {type(data)}")
                return None
            
            # Extract post information
            title = post_data.get('title', 'No title')
            
            # Get post content - can be selftext (text post) or url (link post)
            selftext = post_data.get('selftext', '')
            url_content = post_data.get('url', '')
            
            if selftext and selftext != '[removed]':
                content = selftext
            elif url_content:
                content = f"[Link: {url_content}]"
            else:
                content = 'No content'
            
            subreddit = post_data.get('subreddit', 'Unknown')
            
            # Get timestamp and convert to readable format
            created_utc = post_data.get('created_utc', 0)
            if created_utc:
                time_posted = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(created_utc))
            else:
                time_posted = 'Unknown'
            
            # Determine post type
            is_self = post_data.get('is_self', False)
            post_type = 'self' if is_self else 'link'
            
            # Return the scraped data
            result = {
                'url': url,
                'title': title,
                'content': content,
                'subreddit': subreddit,
                'time_posted': time_posted,
                'type': post_type,
            }
            print(f"[SUCCESS] Extracted post data: {title[:50]}...")
            return result
        
        except requests.exceptions.HTTPError as e:
            print(f"[ERROR] HTTP error scraping Reddit post: {e}")
            return None
        except Exception as e:
            print(f"[ERROR] Error scraping Reddit post: {e}")
            return None
