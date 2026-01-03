#!/usr/bin/env python3
"""
Comprehensive Reddit Scraper Diagnostic Tool
Identifies why scraping is returning 0 results and implements multiple fallback strategies.
"""

import json
import os
import time
import random
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from urllib.parse import quote_plus, urlparse
import re

# User agent pool for rotation
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/120.0.0.0',
    'Mozilla/5.0 (iPad; CPU OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (Android 14; Mobile; rv:121.0) Gecko/121.0 Firefox/121.0'
]


class RedditScraperDiagnostic:
    """
    Comprehensive diagnostic tool for Reddit scraping with multiple fallback strategies.
    """
    
    def __init__(self, verbose: bool = True):
        """Initialize diagnostic tool."""
        self.verbose = verbose
        self.session = requests.Session()
        self.results = {
            'strategies_attempted': [],
            'strategies_successful': [],
            'strategies_failed': [],
            'posts_found': [],
            'errors': [],
            'diagnostics': {}
        }
    
    def log(self, message: str, level: str = "INFO"):
        """Log diagnostic message."""
        if self.verbose:
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] [{level}] {message}")
    
    def get_random_user_agent(self) -> str:
        """Get random user agent from pool."""
        return random.choice(USER_AGENTS)
    
    def test_reddit_accessibility(self) -> Dict[str, Any]:
        """Test if Reddit is accessible."""
        self.log("Testing Reddit accessibility...", "TEST")
        
        test_url = "https://www.reddit.com"
        headers = {'User-Agent': self.get_random_user_agent()}
        
        try:
            response = self.session.get(test_url, headers=headers, timeout=10)
            self.log(f"Reddit response code: {response.status_code}", "TEST")
            self.log(f"Response headers: {dict(response.headers)}", "DEBUG")
            
            return {
                'accessible': response.status_code == 200,
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'content_length': len(response.content)
            }
        except Exception as e:
            self.log(f"Reddit accessibility test failed: {e}", "ERROR")
            return {'accessible': False, 'error': str(e)}
    
    def strategy_1_reddit_json_api(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Strategy 1: Direct Reddit JSON API
        Most reliable method - uses Reddit's official JSON endpoints.
        """
        self.log("=== STRATEGY 1: Reddit JSON API ===", "STRATEGY")
        self.results['strategies_attempted'].append('reddit_json_api')
        
        posts = []
        
        # Search relevant subreddits directly
        subreddits = ['programming', 'vscode', 'Python', 'webdev', 'learnprogramming', 
                     'coding', 'javascript', 'ArtificialIntelligence', 'MachineLearning']
        
        for subreddit in subreddits[:3]:  # Test first 3
            try:
                # Use Reddit's JSON API
                url = f"https://www.reddit.com/r/{subreddit}/search.json"
                params = {
                    'q': query,
                    'restrict_sr': 'on',
                    'sort': 'relevance',
                    'limit': limit,
                    't': 'week'  # Last week
                }
                
                headers = {
                    'User-Agent': self.get_random_user_agent()
                }
                
                self.log(f"Requesting: {url}", "DEBUG")
                self.log(f"Params: {params}", "DEBUG")
                
                response = self.session.get(url, params=params, headers=headers, timeout=15)
                
                self.log(f"Response code: {response.status_code}", "DEBUG")
                
                if response.status_code == 200:
                    data = response.json()
                    children = data.get('data', {}).get('children', [])
                    
                    self.log(f"Found {len(children)} posts in r/{subreddit}", "SUCCESS")
                    
                    for child in children:
                        post_data = child.get('data', {})
                        post = {
                            'title': post_data.get('title', ''),
                            'url': f"https://reddit.com{post_data.get('permalink', '')}",
                            'subreddit': post_data.get('subreddit', ''),
                            'score': post_data.get('score', 0),
                            'num_comments': post_data.get('num_comments', 0),
                            'created_utc': post_data.get('created_utc', 0),
                            'selftext': post_data.get('selftext', ''),
                            'author': post_data.get('author', ''),
                            'upvote_ratio': post_data.get('upvote_ratio', 0),
                            'strategy': 'reddit_json_api'
                        }
                        posts.append(post)
                
                elif response.status_code == 429:
                    self.log("Rate limited by Reddit", "WARNING")
                    time.sleep(5)
                else:
                    self.log(f"Unexpected status code: {response.status_code}", "WARNING")
                
                # Rate limiting
                time.sleep(random.uniform(2, 4))
                
            except Exception as e:
                self.log(f"Error in r/{subreddit}: {e}", "ERROR")
                self.results['errors'].append(f"reddit_json_api/{subreddit}: {str(e)}")
        
        if posts:
            self.results['strategies_successful'].append('reddit_json_api')
            self.log(f"Strategy 1 SUCCESS: Found {len(posts)} posts", "SUCCESS")
        else:
            self.results['strategies_failed'].append('reddit_json_api')
            self.log("Strategy 1 FAILED: No posts found", "FAIL")
        
        return posts
    
    def strategy_2_reddit_rss(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Strategy 2: Reddit RSS Feeds
        Alternative method using RSS feeds.
        """
        self.log("=== STRATEGY 2: Reddit RSS Feeds ===", "STRATEGY")
        self.results['strategies_attempted'].append('reddit_rss')
        
        posts = []
        
        try:
            # Use Reddit's RSS feed for search
            encoded_query = quote_plus(query)
            url = f"https://www.reddit.com/search.rss?q={encoded_query}&sort=relevance&t=week"
            
            headers = {
                'User-Agent': self.get_random_user_agent()
            }
            
            self.log(f"Requesting RSS: {url}", "DEBUG")
            
            response = self.session.get(url, headers=headers, timeout=15)
            
            self.log(f"Response code: {response.status_code}", "DEBUG")
            
            if response.status_code == 200:
                # Parse RSS (simple text parsing since we don't want to add XML dependencies)
                content = response.text
                
                # Extract entries using regex
                entries = re.findall(r'<entry>(.*?)</entry>', content, re.DOTALL)
                
                self.log(f"Found {len(entries)} RSS entries", "DEBUG")
                
                for entry in entries[:limit]:
                    # Extract title
                    title_match = re.search(r'<title>(.*?)</title>', entry)
                    title = title_match.group(1) if title_match else ''
                    
                    # Extract link
                    link_match = re.search(r'<link href="(.*?)"', entry)
                    url = link_match.group(1) if link_match else ''
                    
                    # Extract content
                    content_match = re.search(r'<content type="html">(.*?)</content>', entry, re.DOTALL)
                    content_text = content_match.group(1) if content_match else ''
                    
                    if title and url:
                        post = {
                            'title': title,
                            'url': url,
                            'content': content_text[:500],  # Truncate
                            'strategy': 'reddit_rss'
                        }
                        posts.append(post)
                
                if posts:
                    self.results['strategies_successful'].append('reddit_rss')
                    self.log(f"Strategy 2 SUCCESS: Found {len(posts)} posts", "SUCCESS")
                else:
                    self.results['strategies_failed'].append('reddit_rss')
                    self.log("Strategy 2 FAILED: No posts extracted from RSS", "FAIL")
            else:
                self.results['strategies_failed'].append('reddit_rss')
                self.log(f"Strategy 2 FAILED: Status {response.status_code}", "FAIL")
        
        except Exception as e:
            self.log(f"Strategy 2 ERROR: {e}", "ERROR")
            self.results['strategies_failed'].append('reddit_rss')
            self.results['errors'].append(f"reddit_rss: {str(e)}")
        
        return posts
    
    def strategy_3_old_reddit_html(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Strategy 3: Old Reddit HTML Scraping
        Scrape old.reddit.com which has simpler HTML structure.
        """
        self.log("=== STRATEGY 3: Old Reddit HTML Scraping ===", "STRATEGY")
        self.results['strategies_attempted'].append('old_reddit_html')
        
        posts = []
        
        try:
            encoded_query = quote_plus(query)
            url = f"https://old.reddit.com/search?q={encoded_query}&sort=relevance&t=week"
            
            headers = {
                'User-Agent': self.get_random_user_agent()
            }
            
            self.log(f"Requesting: {url}", "DEBUG")
            
            response = self.session.get(url, headers=headers, timeout=15)
            
            self.log(f"Response code: {response.status_code}", "DEBUG")
            self.log(f"Content length: {len(response.content)}", "DEBUG")
            
            if response.status_code == 200:
                html = response.text
                
                # Extract post data using regex (simple parsing)
                # Look for post links
                post_links = re.findall(r'<a class="search-link.*?href="(/r/.*?/comments/.*?)".*?>(.*?)</a>', html, re.DOTALL)
                
                self.log(f"Found {len(post_links)} post links", "DEBUG")
                
                for link, title in post_links[:limit]:
                    # Clean title
                    title = re.sub(r'<.*?>', '', title).strip()
                    
                    post = {
                        'title': title,
                        'url': f"https://reddit.com{link}",
                        'strategy': 'old_reddit_html'
                    }
                    posts.append(post)
                
                if posts:
                    self.results['strategies_successful'].append('old_reddit_html')
                    self.log(f"Strategy 3 SUCCESS: Found {len(posts)} posts", "SUCCESS")
                else:
                    self.results['strategies_failed'].append('old_reddit_html')
                    self.log("Strategy 3 FAILED: No posts extracted from HTML", "FAIL")
                    # Save HTML sample for debugging
                    self.results['diagnostics']['html_sample'] = html[:1000]
            else:
                self.results['strategies_failed'].append('old_reddit_html')
                self.log(f"Strategy 3 FAILED: Status {response.status_code}", "FAIL")
        
        except Exception as e:
            self.log(f"Strategy 3 ERROR: {e}", "ERROR")
            self.results['strategies_failed'].append('old_reddit_html')
            self.results['errors'].append(f"old_reddit_html: {str(e)}")
        
        return posts
    
    def run_diagnostic(self, query: str = "AI coding assistant") -> Dict[str, Any]:
        """
        Run complete diagnostic with all strategies.
        """
        self.log("="*80, "INFO")
        self.log("REDDIT SCRAPER DIAGNOSTIC TOOL", "INFO")
        self.log("="*80, "INFO")
        
        # Test Reddit accessibility
        accessibility = self.test_reddit_accessibility()
        self.results['diagnostics']['reddit_accessibility'] = accessibility
        
        if not accessibility.get('accessible'):
            self.log("WARNING: Reddit may not be accessible", "WARNING")
        
        # Try all strategies
        all_posts = []
        
        # Strategy 1: Reddit JSON API
        posts_1 = self.strategy_1_reddit_json_api(query)
        all_posts.extend(posts_1)
        
        # Strategy 2: Reddit RSS
        if len(all_posts) < 5:  # Only try if we don't have enough posts
            posts_2 = self.strategy_2_reddit_rss(query)
            all_posts.extend(posts_2)
        
        # Strategy 3: Old Reddit HTML
        if len(all_posts) < 5:
            posts_3 = self.strategy_3_old_reddit_html(query)
            all_posts.extend(posts_3)
        
        # Deduplicate by URL
        seen_urls = set()
        unique_posts = []
        for post in all_posts:
            url = post.get('url', '')
            if url and url not in seen_urls:
                seen_urls.add(url)
                unique_posts.append(post)
        
        self.results['posts_found'] = unique_posts
        
        # Generate report
        self.log("="*80, "INFO")
        self.log("DIAGNOSTIC REPORT", "INFO")
        self.log("="*80, "INFO")
        self.log(f"Query: {query}", "INFO")
        self.log(f"Strategies attempted: {len(self.results['strategies_attempted'])}", "INFO")
        self.log(f"Strategies successful: {len(self.results['strategies_successful'])}", "INFO")
        self.log(f"Strategies failed: {len(self.results['strategies_failed'])}", "INFO")
        self.log(f"Total posts found: {len(unique_posts)}", "INFO")
        self.log(f"Errors encountered: {len(self.results['errors'])}", "INFO")
        
        if self.results['strategies_successful']:
            self.log(f"Successful strategies: {', '.join(self.results['strategies_successful'])}", "SUCCESS")
        
        if self.results['errors']:
            self.log("Errors:", "ERROR")
            for error in self.results['errors']:
                self.log(f"  - {error}", "ERROR")
        
        # Save detailed report
        report_file = f"data/diagnostic_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs("data", exist_ok=True)
        
        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        
        self.log(f"Detailed report saved to: {report_file}", "INFO")
        
        return self.results


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Reddit Scraper Diagnostic Tool")
    parser.add_argument('--query', '-q', default="AI coding assistant", help="Search query")
    parser.add_argument('--quiet', '-s', action='store_true', help="Quiet mode")
    
    args = parser.parse_args()
    
    diagnostic = RedditScraperDiagnostic(verbose=not args.quiet)
    results = diagnostic.run_diagnostic(args.query)
    
    # Print summary
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Posts found: {len(results['posts_found'])}")
    print(f"Successful strategies: {', '.join(results['strategies_successful']) if results['strategies_successful'] else 'None'}")
    
    if results['posts_found']:
        print("\nSample posts:")
        for i, post in enumerate(results['posts_found'][:3], 1):
            print(f"\n{i}. {post.get('title', 'No title')}")
            print(f"   URL: {post.get('url', 'No URL')}")
            print(f"   Strategy: {post.get('strategy', 'Unknown')}")


if __name__ == "__main__":
    main()
