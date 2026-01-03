#!/usr/bin/env python3
"""
Reddit Content Extractor Module.
Extracts comprehensive content from Reddit posts and comments using Reddit's JSON API.
"""

import json
import time
import random
import re
import requests
from typing import List, Dict, Optional, Union
from datetime import datetime
from scraper.scraper import RedditScraper


class RedditContentExtractor:
    """
    A comprehensive Reddit content extractor that extracts posts and comments.
    """
    
    def __init__(self):
        """Initialize the content extractor."""
        self.scraper = RedditScraper()
        self.extraction_stats = {
            "total_attempted": 0,
            "successful_extractions": 0,
            "failed_extractions": 0,
            "posts_extracted": 0,
            "comments_extracted": 0,
            "extraction_errors": []
        }
    
    def load_collected_urls(self, json_file_path: str) -> Dict:
        """
        Load the collected Reddit URLs from the previous subtask.
        
        Args:
            json_file_path: Path to the JSON file containing collected URLs
            
        Returns:
            Dictionary containing the loaded data
        """
        try:
            with open(json_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"[INFO] Loaded {len(data.get('posts', []))} URLs from {json_file_path}")
            return data
        except Exception as e:
            print(f"[ERROR] Failed to load URLs from {json_file_path}: {e}")
            raise
    
    def _clean_reddit_url(self, url: str) -> str:
        """
        Clean and normalize Reddit URLs for API access.
        
        Args:
            url: Raw Reddit URL
            
        Returns:
            Cleaned Reddit URL
        """
        # Remove trailing slashes
        url = url.rstrip('/')
        
        # Handle different URL formats
        if 'reddit.com' not in url and 'redd.it' not in url:
            if url.startswith('/'):
                url = 'https://www.reddit.com' + url
            else:
                url = 'https://www.reddit.com/r/' + url
        
        return url
    
    def _to_json_api_url(self, url: str) -> str:
        """
        Convert Reddit URL to JSON API format.
        
        Args:
            url: Clean Reddit URL
            
        Returns:
            JSON API URL
        """
        if url.endswith('.json'):
            return url
        
        # Handle different Reddit URL formats
        if 'old.reddit.com' in url:
            return url.replace('old.reddit.com', 'old.reddit.com') + '.json'
        else:
            return url.replace('www.reddit.com', 'old.reddit.com') + '.json'
    
    def _extract_post_data(self, post_json: Dict) -> Optional[Dict]:
        """
        Extract comprehensive post data from Reddit JSON.
        
        Args:
            post_json: Raw post data from Reddit API
            
        Returns:
            Extracted post data dictionary
        """
        try:
            post_data = post_json.get('data', {})
            
            # Basic post information
            extracted_post = {
                "url": post_data.get('url', ''),
                "title": post_data.get('title', ''),
                "author": post_data.get('author', ''),
                "subreddit": post_data.get('subreddit', ''),
                "created_utc": post_data.get('created_utc', 0),
                "created_date": self._convert_timestamp(post_data.get('created_utc', 0)),
                "score": post_data.get('score', 0),
                "upvote_ratio": post_data.get('upvote_ratio', 0),
                "num_comments": post_data.get('num_comments', 0),
                "post_hint": post_data.get('post_hint', ''),
                "is_self": post_data.get('is_self', False),
                "is_video": post_data.get('is_video', False),
                "is_gallery": post_data.get('is_gallery', False),
                "link_flair_text": post_data.get('link_flair_text', ''),
                "over_18": post_data.get('over_18', False),
                "spoiler": post_data.get('spoiler', False),
                "locked": post_data.get('locked', False),
                "stickied": post_data.get('stickied', False),
                "archived": post_data.get('archived', False),
                "content_type": "post"
            }
            
            # Post content extraction
            selftext = post_data.get('selftext', '')
            url_content = post_data.get('url', '')
            
            if selftext and selftext not in ['[removed]', '[deleted]', '']:
                extracted_post["content"] = selftext
                extracted_post["content_type"] = "self_post"
            elif url_content:
                extracted_post["content"] = f"[External Link: {url_content}]"
                extracted_post["content_type"] = "link_post"
            else:
                extracted_post["content"] = "No content available"
                extracted_post["content_type"] = "no_content"
            
            # Extract media information if present
            if 'media' in post_data and post_data['media']:
                extracted_post["media"] = post_data['media']
            
            if 'media_metadata' in post_data and post_data['media_metadata']:
                extracted_post["media_metadata"] = post_data['media_metadata']
            
            # Extract crosspost information
            if 'crosspost' in post_data:
                extracted_post["crosspost"] = post_data['crosspost']
            
            return extracted_post
            
        except Exception as e:
            print(f"[ERROR] Failed to extract post data: {e}")
            return None
    
    def _extract_comment_data(self, comment_json: Dict, depth: int = 0) -> Optional[Dict]:
        """
        Extract comprehensive comment data from Reddit JSON.
        
        Args:
            comment_json: Raw comment data from Reddit API
            depth: Nesting depth of the comment
            
        Returns:
            Extracted comment data dictionary
        """
        try:
            comment_data = comment_json.get('data', {})
            
            # Skip deleted/removed comments
            if comment_data.get('body') in ['[deleted]', '[removed]', '']:
                return None
            
            extracted_comment = {
                "id": comment_data.get('id', ''),
                "author": comment_data.get('author', ''),
                "body": comment_data.get('body', ''),
                "body_html": comment_data.get('body_html', ''),
                "created_utc": comment_data.get('created_utc', 0),
                "created_date": self._convert_timestamp(comment_data.get('created_utc', 0)),
                "score": comment_data.get('score', 0),
                "depth": depth,
                "parent_id": comment_data.get('parent_id', ''),
                "subreddit": comment_data.get('subreddit', ''),
                "link_id": comment_data.get('link_id', ''),
                "permalink": comment_data.get('permalink', ''),
                "stickied": comment_data.get('stickied', False),
                "locked": comment_data.get('locked', False),
                "is_submitter": comment_data.get('is_submitter', False),
                "content_type": "comment"
            }
            
            # Extract replies if present
            replies = comment_data.get('replies', {})
            if replies and isinstance(replies, dict) and 'data' in replies:
                extracted_comment["replies"] = []
                for reply in replies['data'].get('children', []):
                    if reply['kind'] == 't1':  # Comment type
                        reply_data = self._extract_comment_data(reply, depth + 1)
                        if reply_data:
                            extracted_comment["replies"].append(reply_data)
            
            return extracted_comment
            
        except Exception as e:
            print(f"[ERROR] Failed to extract comment data: {e}")
            return None
    
    def _convert_timestamp(self, timestamp: Union[int, float]) -> str:
        """
        Convert Unix timestamp to ISO format.
        
        Args:
            timestamp: Unix timestamp
            
        Returns:
            ISO formatted timestamp string
        """
        if not timestamp:
            return ""
        
        try:
            dt = datetime.utcfromtimestamp(timestamp)
            return dt.isoformat() + 'Z'
        except (ValueError, OSError):
            return ""
    
    def extract_comprehensive_content(self, reddit_url: str) -> Optional[Dict]:
        """
        Extract comprehensive content from a Reddit URL (post + all comments).
        
        Args:
            reddit_url: Reddit post or comment URL
            
        Returns:
            Comprehensive content data or None if extraction fails
        """
        try:
            self.extraction_stats["total_attempted"] += 1
            
            # Clean and convert URL
            clean_url = self._clean_reddit_url(reddit_url)
            json_api_url = self._to_json_api_url(clean_url)
            
            print(f"[INFO] Extracting content from: {clean_url}")
            print(f"[INFO] Using JSON API: {json_api_url}")
            
            # Fetch Reddit JSON data
            response = self.scraper.session.get(json_api_url, timeout=20)
            
            # Handle rate limiting
            if response.status_code == 429:
                print("[WARNING] Rate limited, waiting...")
                time.sleep(random.uniform(10, 20))
                response = self.scraper.session.get(json_api_url, timeout=20)
            
            # Handle other errors
            if response.status_code == 403:
                print(f"[ERROR] Access forbidden (403) for {json_api_url}")
                self.extraction_stats["failed_extractions"] += 1
                self.extraction_stats["extraction_errors"].append(f"403 Forbidden: {reddit_url}")
                return None
            
            if response.status_code == 404:
                print(f"[ERROR] Not found (404) for {json_api_url}")
                self.extraction_stats["failed_extractions"] += 1
                self.extraction_stats["extraction_errors"].append(f"404 Not Found: {reddit_url}")
                return None
            
            response.raise_for_status()
            
            # Parse JSON data
            data = response.json()
            
            # Reddit API returns a list with 2 elements: post data and comments data
            if not isinstance(data, list) or len(data) < 2:
                print(f"[ERROR] Unexpected Reddit API response structure")
                self.extraction_stats["failed_extractions"] += 1
                self.extraction_stats["extraction_errors"].append(f"Invalid response structure: {reddit_url}")
                return None
            
            # Extract post data
            post_listing = data[0].get('data', {}).get('children', [])
            if not post_listing:
                print(f"[ERROR] No post data found in response")
                self.extraction_stats["failed_extractions"] += 1
                self.extraction_stats["extraction_errors"].append(f"No post data: {reddit_url}")
                return None
            
            post_data = self._extract_post_data(post_listing[0])
            if not post_data:
                print(f"[ERROR] Failed to extract post data")
                self.extraction_stats["failed_extractions"] += 1
                self.extraction_stats["extraction_errors"].append(f"Post extraction failed: {reddit_url}")
                return None
            
            # Extract comments data
            comments_listing = data[1].get('data', {}).get('children', [])
            comments = []
            
            for comment_item in comments_listing:
                if comment_item.get('kind') == 't1':  # Comment type
                    comment_data = self._extract_comment_data(comment_item)
                    if comment_data:
                        comments.append(comment_data)
                        self.extraction_stats["comments_extracted"] += 1
            
            # Compile comprehensive result
            comprehensive_result = {
                "extraction_info": {
                    "extracted_at": datetime.utcnow().isoformat() + 'Z',
                    "source_url": reddit_url,
                    "clean_url": clean_url,
                    "json_api_url": json_api_url,
                    "extraction_method": "Reddit JSON API",
                    "success": True
                },
                "post": post_data,
                "comments": comments,
                "statistics": {
                    "total_comments_extracted": len(comments),
                    "post_score": post_data.get('score', 0),
                    "post_num_comments": post_data.get('num_comments', 0),
                    "subreddit": post_data.get('subreddit', ''),
                    "content_type": post_data.get('content_type', ''),
                    "extraction_quality": "high" if len(comments) > 0 else "medium"
                }
            }
            
            self.extraction_stats["successful_extractions"] += 1
            self.extraction_stats["posts_extracted"] += 1
            
            print(f"[SUCCESS] Extracted post '{post_data.get('title', 'Untitled')[:50]}...' with {len(comments)} comments")
            return comprehensive_result
            
        except requests.exceptions.RequestException as e:
            print(f"[ERROR] Network error extracting {reddit_url}: {e}")
            self.extraction_stats["failed_extractions"] += 1
            self.extraction_stats["extraction_errors"].append(f"Network error: {reddit_url} - {str(e)}")
            return None
        except Exception as e:
            print(f"[ERROR] Unexpected error extracting {reddit_url}: {e}")
            self.extraction_stats["failed_extractions"] += 1
            self.extraction_stats["extraction_errors"].append(f"Unexpected error: {reddit_url} - {str(e)}")
            return None
    
    def process_collected_urls(self, input_file: str, output_file: str, max_posts: int = None) -> Dict:
        """
        Process all collected URLs and extract comprehensive content.
        
        Args:
            input_file: Path to input JSON file with collected URLs
            output_file: Path to output JSON file for extracted content
            max_posts: Maximum number of posts to process (None for all)
            
        Returns:
            Summary of extraction process
        """
        print(f"[INFO] Starting comprehensive content extraction from {input_file}")
        
        # Load collected URLs
        collected_data = self.load_collected_urls(input_file)
        posts = collected_data.get('posts', [])
        
        if max_posts:
            posts = posts[:max_posts]
            print(f"[INFO] Limiting to first {max_posts} posts")
        
        print(f"[INFO] Processing {len(posts)} posts...")
        
        # Extract content from each URL
        extracted_content = []
        
        for i, post_info in enumerate(posts, 1):
            url = post_info.get('url', '')
            if not url:
                print(f"[WARNING] Skipping post {i} - no URL found")
                continue
            
            print(f"\n--- Processing Post {i}/{len(posts)} ---")
            
            # Add delay to avoid rate limiting
            if i > 1:
                delay = random.uniform(3, 7)
                print(f"[INFO] Waiting {delay:.1f} seconds before next extraction...")
                time.sleep(delay)
            
            # Rotate user agent occasionally
            if i % 5 == 0:
                self.scraper._rotate_headers()
                print("[INFO] Rotated user agent")
            
            # Extract comprehensive content
            content_data = self.extract_comprehensive_content(url)
            
            if content_data:
                # Add original post metadata for reference
                content_data["original_metadata"] = {
                    "original_title": post_info.get('title', ''),
                    "original_content": post_info.get('content', ''),
                    "original_subreddit": post_info.get('subreddit', ''),
                    "original_time_posted": post_info.get('time_posted', ''),
                    "original_score": post_info.get('score', 0),
                    "original_num_comments": post_info.get('num_comments', 0)
                }
                extracted_content.append(content_data)
            else:
                print(f"[ERROR] Failed to extract content from post {i}")
        
        # Compile final results
        final_results = {
            "extraction_summary": {
                "extraction_date": datetime.utcnow().isoformat() + 'Z',
                "input_file": input_file,
                "output_file": output_file,
                "total_posts_processed": len(posts),
                "successful_extractions": self.extraction_stats["successful_extractions"],
                "failed_extractions": self.extraction_stats["failed_extractions"],
                "total_comments_extracted": self.extraction_stats["comments_extracted"],
                "extraction_success_rate": f"{(self.extraction_stats['successful_extractions'] / len(posts) * 100):.1f}%",
                "extraction_errors": self.extraction_stats["extraction_errors"][:10]  # First 10 errors
            },
            "extracted_content": extracted_content,
            "detailed_statistics": self.extraction_stats
        }
        
        # Save results
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(final_results, f, indent=2, ensure_ascii=False)
            print(f"\n[SUCCESS] Extracted content saved to {output_file}")
        except Exception as e:
            print(f"[ERROR] Failed to save results to {output_file}: {e}")
        
        # Print summary
        print(f"\n=== EXTRACTION SUMMARY ===")
        print(f"Total posts processed: {len(posts)}")
        print(f"Successful extractions: {self.extraction_stats['successful_extractions']}")
        print(f"Failed extractions: {self.extraction_stats['failed_extractions']}")
        print(f"Total comments extracted: {self.extraction_stats['comments_extracted']}")
        print(f"Success rate: {(self.extraction_stats['successful_extractions'] / len(posts) * 100):.1f}%")
        
        if self.extraction_stats["extraction_errors"]:
            print(f"\nFirst few errors:")
            for error in self.extraction_stats["extraction_errors"][:5]:
                print(f"  - {error}")
        
        return final_results