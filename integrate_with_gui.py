#!/usr/bin/env python3
"""
Reddit Scraper to GUI Integration Script
Runs the Reddit scraper and outputs data in the format expected by the Kilo Code Compass GUI.
"""

import json
import os
import sys
from datetime import datetime, timedelta
from typing import List, Dict, Any
import hashlib
import html
import re

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from diagnose_scraper import RedditScraperDiagnostic
from scorer.advanced_scorer import AdvancedRelevanceScorer


class GUIIntegration:
    """
    Integrates Reddit scraper with the Kilo Code Compass GUI.
    """
    
    def __init__(self, gui_path: str = None):
        """
        Initialize GUI integration.
        
        Args:
            gui_path: Path to GUI directory (default: auto-detect)
        """
        self.gui_path = gui_path or self._find_gui_path()
        self.gui_data_file = os.path.join(self.gui_path, 'src', 'data', 'scrapedResults.ts')
        self.scorer = AdvancedRelevanceScorer()
    
    def _find_gui_path(self) -> str:
        """Find the GUI directory."""
        possible_paths = [
            r"C:\Users\Desktop\Documents\reddit_scraper\kilo-code-compass-main",
            os.path.join(os.path.dirname(__file__), "kilo-code-compass-main"),
            os.path.join(os.path.dirname(__file__), "..", "kilo-code-compass-main")
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        
        raise FileNotFoundError("Could not find GUI directory. Please specify path manually.")
    
    def _format_time_ago(self, timestamp: float) -> str:
        """
        Format timestamp as relative time (e.g., '2 hours ago').
        
        Args:
            timestamp: Unix timestamp
            
        Returns:
            Formatted time string
        """
        if not timestamp:
            return 'unknown'
        
        try:
            post_time = datetime.utcfromtimestamp(timestamp)
            now = datetime.utcnow()
            diff = now - post_time
            
            if diff.days >= 7:
                weeks = diff.days // 7
                return f"{weeks} week{'s' if weeks > 1 else ''} ago"
            elif diff.days > 0:
                return f"{diff.days} day{'s' if diff.days > 1 else ''} ago"
            elif diff.seconds >= 3600:
                hours = diff.seconds // 3600
                return f"{hours} hour{'s' if hours > 1 else ''} ago"
            elif diff.seconds >= 60:
                minutes = diff.seconds // 60
                return f"{minutes} minute{'s' if minutes > 1 else ''} ago"
            else:
                return "just now"
        except Exception:
            return 'unknown'
    
    def _format_exact_date(self, timestamp: float) -> str:
        """
        Format timestamp as exact date (e.g., 'January 3, 2026 at 10:30 AM').
        
        Args:
            timestamp: Unix timestamp
            
        Returns:
            Formatted date string
        """
        if not timestamp:
            return 'unknown'
        
        try:
            post_time = datetime.utcfromtimestamp(timestamp)
            return post_time.strftime("%B %d, %Y at %I:%M %p")
        except Exception:
            return 'unknown'
    
    def _clean_html_content(self, text: str) -> str:
        """
        Clean HTML entities and tags from text.
        
        Args:
            text: Text with HTML entities/tags
            
        Returns:
            Clean text
        """
        if not text:
            return ''
        
        # Decode HTML entities
        text = html.unescape(text)
        
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def _determine_priority(self, score: int) -> str:
        """
        Determine priority based on relevance score.
        
        Args:
            score: Relevance score (0-100)
            
        Returns:
            Priority level ('high' or 'medium')
        """
        return 'high' if score >= 70 else 'medium'
    
    def _generate_id(self, url: str) -> str:
        """Generate unique ID from URL."""
        return hashlib.md5(url.encode()).hexdigest()[:8]
    
    def _convert_to_gui_format(self, posts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Convert scraped posts to GUI format matching the exact interface expected.
        
        Args:
            posts: List of scraped posts
            
        Returns:
            List of posts in GUI format
        """
        gui_results = []
        
        for post in posts:
            # Score relevance
            title = post.get('title', '')
            content = post.get('selftext', post.get('content', ''))
            
            # Clean HTML from content
            content = self._clean_html_content(content)
            
            score_result = self.scorer.score_content_relevance(title, content)
            relevance_score = score_result.get('relevance_score', 0)
            
            # Only include posts with score >= 40
            if relevance_score < 40:
                continue
            
            # Get timestamp
            timestamp = post.get('created_utc', 0)
            
            # Format for GUI - matching the exact interface from Index.tsx
            gui_post = {
                'id': self._generate_id(post.get('url', '')),
                'title': title,
                'type': 'post',  # Default to 'post', could be enhanced to detect comments
                'timeAgo': self._format_time_ago(timestamp),
                'exactDate': self._format_exact_date(timestamp),
                'subreddit': f"r/{post.get('subreddit', 'unknown')}",
                'link': post.get('url', ''),
                'score': relevance_score,
                'status': 'pending'
            }
            
            gui_results.append(gui_post)
        
        # Sort by score (highest first)
        gui_results.sort(key=lambda x: x['score'], reverse=True)
        
        return gui_results
    
    def _generate_typescript_file(self, results: List[Dict[str, Any]]) -> str:
        """
        Generate TypeScript file content matching GUI's expected format.
        
        Args:
            results: List of results in GUI format
            
        Returns:
            TypeScript file content
        """
        # Extract unique subreddits
        subreddits = set()
        for result in results:
            subreddits.add(result['subreddit'])
        
        subreddit_list = ['All'] + sorted(list(subreddits))
        
        # Generate TypeScript content with proper typing
        # Note: We're exporting as RedditPost[] to match Index.tsx interface
        ts_content = f"""// Auto-generated by Reddit Scraper Integration
// Generated: {datetime.now().isoformat()}
// DO NOT EDIT MANUALLY - This file is auto-generated

type Status = 'pending' | 'completed' | 'bad';

interface RedditPost {{
  id: string;
  title: string;
  type: 'post' | 'comment';
  timeAgo: string;
  exactDate: string;
  subreddit: string;
  link: string;
  score: number;
  status: Status;
}}

export const scrapedResults: RedditPost[] = {json.dumps(results, indent=2)};

export const subreddits = {json.dumps(subreddit_list, indent=2)};
"""
        
        return ts_content
    
    def run_scraper_and_integrate(self, queries: List[str] = None) -> Dict[str, Any]:
        """
        Run the Reddit scraper and integrate results with GUI.
        
        Args:
            queries: List of search queries (default: predefined queries)
            
        Returns:
            Dictionary with status and results
        """
        print("="*80)
        print("REDDIT SCRAPER TO GUI INTEGRATION")
        print("="*80)
        
        # Default queries
        if not queries:
            queries = [
                "AI coding assistant",
                "VS Code AI extensions",
                "JetBrains AI assistant",
                "best AI coding tools",
                "AI pair programming"
            ]
        
        print(f"\n[1/4] Running Reddit scraper with {len(queries)} queries...")
        
        # Run scraper
        diagnostic = RedditScraperDiagnostic(verbose=False)
        all_posts = []
        
        for i, query in enumerate(queries, 1):
            print(f"  Query {i}/{len(queries)}: {query}")
            results = diagnostic.run_diagnostic(query)
            posts = results.get('posts_found', [])
            all_posts.extend(posts)
            print(f"    Found {len(posts)} posts")
        
        print(f"\n[OK] Scraping complete: {len(all_posts)} total posts found")
        
        # Convert to GUI format
        print(f"\n[2/4] Converting to GUI format...")
        gui_results = self._convert_to_gui_format(all_posts)
        print(f"[OK] Converted {len(gui_results)} posts (filtered by relevance >= 40)")
        
        # Generate TypeScript file
        print(f"\n[3/4] Generating TypeScript file...")
        ts_content = self._generate_typescript_file(gui_results)
        
        # Write to GUI data file
        print(f"\n[4/4] Writing to GUI...")
        try:
            with open(self.gui_data_file, 'w', encoding='utf-8') as f:
                f.write(ts_content)
            print(f"[OK] Successfully wrote to: {self.gui_data_file}")
        except Exception as e:
            print(f"[ERROR] Failed to write to GUI file: {e}")
            # Save to backup location
            backup_file = "data/gui_results_backup.ts"
            os.makedirs("data", exist_ok=True)
            with open(backup_file, 'w', encoding='utf-8') as f:
                f.write(ts_content)
            print(f"  Saved backup to: {backup_file}")
        
        # Summary
        print("\n" + "="*80)
        print("INTEGRATION COMPLETE")
        print("="*80)
        print(f"Total posts scraped: {len(all_posts)}")
        print(f"High-value posts (score >= 70): {sum(1 for r in gui_results if r['score'] >= 70)}")
        print(f"Medium-value posts (score 40-69): {sum(1 for r in gui_results if 40 <= r['score'] < 70)}")
        print(f"GUI data file: {self.gui_data_file}")
        
        # Top 5 results
        if gui_results:
            print("\nTop 5 Results:")
            for i, result in enumerate(gui_results[:5], 1):
                print(f"  {i}. [{result['score']}/100] {result['title'][:60]}...")
                print(f"     {result['subreddit']} | {result['timeAgo']}")
        
        print("\n[OK] GUI is ready to display results!")
        print(f"\nTo view in GUI:")
        print(f"  1. cd {self.gui_path}")
        print(f"  2. npm install (if first time)")
        print(f"  3. npm run dev")
        print(f"  4. Open browser to http://localhost:5173")
        
        return {
            'success': True,
            'total_posts': len(all_posts),
            'gui_posts': len(gui_results),
            'gui_file': self.gui_data_file,
            'results': gui_results
        }


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Integrate Reddit Scraper with Kilo Code Compass GUI"
    )
    
    parser.add_argument(
        '--gui-path', '-g',
        type=str,
        default=None,
        help='Path to GUI directory'
    )
    
    parser.add_argument(
        '--queries', '-q',
        nargs='+',
        default=None,
        help='Custom search queries'
    )
    
    parser.add_argument(
        '--silent', '-s',
        action='store_true',
        help='Silent mode (minimal output)'
    )
    
    args = parser.parse_args()
    
    # Redirect output if silent
    if args.silent:
        import io
        sys.stdout = io.StringIO()
    
    try:
        integration = GUIIntegration(gui_path=args.gui_path)
        result = integration.run_scraper_and_integrate(queries=args.queries)
        
        # Restore stdout if silent
        if args.silent:
            sys.stdout = sys.__stdout__
            print(json.dumps(result, indent=2))
        
        sys.exit(0 if result['success'] else 1)
    
    except Exception as e:
        if args.silent:
            sys.stdout = sys.__stdout__
        print(f"\n[ERROR] Integration failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
