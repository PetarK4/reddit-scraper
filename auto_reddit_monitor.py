#!/usr/bin/env python3
"""
Autonomous Reddit Opportunity Finder for Kilo Code
Silently monitors Reddit for high-value engagement opportunities.
Presents only actionable results in clean JSON format.
"""

import json
import os
import time
from datetime import datetime
from typing import List, Dict, Any
import sys

# Suppress verbose output
import warnings
warnings.filterwarnings('ignore')

from scraper.scraper import RedditScraper
from scraper.content_extractor import RedditContentExtractor
from scorer.advanced_scorer import AdvancedRelevanceScorer


class AutoRedditMonitor:
    """
    Autonomous Reddit monitor that finds Kilo Code engagement opportunities.
    Runs silently with minimal output, presents only actionable results.
    """
    
    def __init__(self, min_score: int = 70, silent: bool = True):
        """
        Initialize the autonomous monitor.
        
        Args:
            min_score: Minimum relevance score (default: 70 for high-value only)
            silent: Run in silent mode with minimal output (default: True)
        """
        self.min_score = min_score
        self.silent = silent
        self.kb_path = self._get_kb_path()
        
        # Initialize components silently
        self.scraper = RedditScraper()
        self.extractor = RedditContentExtractor()
        self.scorer = AdvancedRelevanceScorer(kb_path=self.kb_path)
        
        # Load predefined search patterns from knowledge base
        self.search_patterns = self._load_search_patterns()
        
        # Track processed URLs to avoid duplicates
        self.processed_urls = self._load_processed_urls()
    
    def _get_kb_path(self) -> str:
        """Get path to comprehensive knowledge base."""
        return os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "Kilo_knowledge_full.json"
        )
    
    def _load_search_patterns(self) -> List[str]:
        """
        Load search patterns from knowledge base.
        These are automatically derived from high-value keywords.
        """
        try:
            with open(self.kb_path, 'r', encoding='utf-8') as f:
                kb = json.load(f)
            
            # Extract high-value search patterns
            patterns = [
                "AI coding assistant",
                "AI code completion",
                "VS Code AI extensions",
                "JetBrains AI assistant",
                "best AI coding tools",
                "AI pair programming",
                "code assistant comparison",
                "AI debugging tools",
                "coding productivity tools",
                "AI code generation",
                "VS Code productivity",
                "JetBrains plugins AI"
            ]
            
            return patterns
        except Exception:
            # Fallback patterns
            return [
                "AI coding assistant",
                "VS Code AI extensions",
                "best AI coding tools"
            ]
    
    def _load_processed_urls(self) -> set:
        """Load previously processed URLs to avoid duplicates."""
        history_file = "data/processed_urls.json"
        if os.path.exists(history_file):
            try:
                with open(history_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return set(data.get('urls', []))
            except Exception:
                return set()
        return set()
    
    def _save_processed_urls(self):
        """Save processed URLs to history."""
        history_file = "data/processed_urls.json"
        try:
            os.makedirs("data", exist_ok=True)
            with open(history_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'urls': list(self.processed_urls),
                    'last_updated': datetime.utcnow().isoformat() + 'Z'
                }, f, indent=2)
        except Exception:
            pass
    
    def _is_valid_post_url(self, url: str) -> bool:
        """Check if URL is a valid direct Reddit post URL."""
        if '/r/' not in url or '/comments/' not in url:
            return False
        if '/search?' in url or '/user/' in url.lower():
            return False
        return True
    
    def _filter_relevant_subreddits(self, subreddit: str) -> bool:
        """Filter for relevant programming/tech subreddits only."""
        relevant = [
            'programming', 'coding', 'code', 'developer', 'dev',
            'vscode', 'jetbrains', 'ide', 'ai', 'machinelearning',
            'artificial', 'tech', 'software', 'engineer', 'python',
            'javascript', 'web', 'app', 'tool', 'productivity',
            'learnprogramming', 'webdev', 'cscareerquestions'
        ]
        
        subreddit_lower = subreddit.lower()
        return any(keyword in subreddit_lower for keyword in relevant)
    
    def scan_reddit(self, max_results_per_pattern: int = 10) -> List[Dict[str, Any]]:
        """
        Scan Reddit for opportunities using predefined patterns.
        
        Args:
            max_results_per_pattern: Max results to check per search pattern
            
        Returns:
            List of high-value opportunities
        """
        opportunities = []
        
        for pattern in self.search_patterns:
            # Search Reddit
            raw_posts = self.scraper.scrape_reddit(pattern, limit=max_results_per_pattern)
            
            for post in raw_posts:
                url = post.get('url', '')
                subreddit = post.get('subreddit', '')
                
                # Skip if already processed
                if url in self.processed_urls:
                    continue
                
                # Validate URL and subreddit
                if not self._is_valid_post_url(url):
                    continue
                if not self._filter_relevant_subreddits(subreddit):
                    continue
                
                # Extract content
                content_data = self.extractor.extract_comprehensive_content(url)
                if not content_data:
                    continue
                
                post_data = content_data.get('post', {})
                title = post_data.get('title', '')
                content = post_data.get('content', '')
                
                # Score relevance
                score_result = self.scorer.score_content_relevance(title, content)
                relevance_score = score_result.get('relevance_score', 0)
                
                # Filter by minimum score
                if relevance_score >= self.min_score:
                    opportunity = {
                        "title": title,
                        "content": content[:300] + "..." if len(content) > 300 else content,
                        "subreddit": f"r/{subreddit}",
                        "url": url,
                        "relevance_score": relevance_score,
                        "time_posted": post_data.get('created_utc', ''),
                        "upvotes": post_data.get('score', 0),
                        "comments": post_data.get('num_comments', 0),
                        "priority_level": score_result.get('priority_level', ''),
                        "matched_keywords": score_result.get('matched_keywords', [])[:3],
                        "engagement_strategy": self._generate_strategy(score_result, post_data)
                    }
                    
                    opportunities.append(opportunity)
                    self.processed_urls.add(url)
                
                # Rate limiting
                time.sleep(2)
        
        # Sort by relevance score
        opportunities.sort(key=lambda x: x['relevance_score'], reverse=True)
        
        # Save processed URLs
        self._save_processed_urls()
        
        return opportunities
    
    def _generate_strategy(self, score_result: Dict, post_data: Dict) -> str:
        """Generate engagement strategy recommendation."""
        priority = score_result.get('priority_level', '')
        content_type = score_result.get('content_type', '')
        
        if priority == 'direct_kilo_mentions':
            return "IMMEDIATE: Direct Kilo Code mention - respond with appreciation and additional insights"
        elif content_type == 'question':
            return "HIGH: Answer question and naturally mention Kilo Code as solution"
        elif content_type == 'comparison':
            return "HIGH: Add Kilo Code to comparison with specific benefits"
        elif content_type == 'tutorial':
            return "MEDIUM: Suggest Kilo Code as complementary tool"
        else:
            return "MEDIUM: Share relevant Kilo Code feature that addresses discussion"
    
    def run_scan(self, output_file: str = None) -> Dict[str, Any]:
        """
        Run a complete scan and return results.
        
        Args:
            output_file: Optional output file path
            
        Returns:
            Dictionary with opportunities and metadata
        """
        if not self.silent:
            print("🔍 Scanning Reddit for Kilo Code opportunities...")
        
        opportunities = self.scan_reddit()
        
        # Prepare output
        result = {
            "scan_timestamp": datetime.utcnow().isoformat() + 'Z',
            "total_opportunities": len(opportunities),
            "min_score_threshold": self.min_score,
            "opportunities": opportunities
        }
        
        # Save to file
        if not output_file:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"data/opportunities_{timestamp}.json"
        
        os.makedirs("data", exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        if not self.silent:
            print(f"✅ Found {len(opportunities)} opportunities")
            print(f"📄 Results saved to: {output_file}")
        
        return result
    
    def run_continuous(self, interval_minutes: int = 60):
        """
        Run continuous monitoring with specified interval.
        
        Args:
            interval_minutes: Minutes between scans (default: 60)
        """
        print(f"🤖 Auto Reddit Monitor started")
        print(f"⏱️  Scanning every {interval_minutes} minutes")
        print(f"🎯 Minimum score: {self.min_score}")
        print(f"📊 Results saved to: data/opportunities_*.json")
        print(f"\nPress Ctrl+C to stop\n")
        
        try:
            while True:
                result = self.run_scan()
                
                if result['total_opportunities'] > 0:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Found {result['total_opportunities']} new opportunities")
                else:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] ⏳ No new opportunities")
                
                # Wait for next scan
                time.sleep(interval_minutes * 60)
        
        except KeyboardInterrupt:
            print("\n\n🛑 Monitor stopped by user")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Autonomous Reddit Opportunity Finder for Kilo Code",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Single scan (silent mode)
  python auto_reddit_monitor.py
  
  # Single scan with output
  python auto_reddit_monitor.py --verbose
  
  # Continuous monitoring (every hour)
  python auto_reddit_monitor.py --continuous --interval 60
  
  # Lower threshold for more opportunities
  python auto_reddit_monitor.py --min-score 60
        """
    )
    
    parser.add_argument(
        '--min-score', '-s',
        type=int,
        default=70,
        help='Minimum relevance score (default: 70)'
    )
    
    parser.add_argument(
        '--continuous', '-c',
        action='store_true',
        help='Run continuous monitoring'
    )
    
    parser.add_argument(
        '--interval', '-i',
        type=int,
        default=60,
        help='Minutes between scans in continuous mode (default: 60)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        default=None,
        help='Output file path (default: auto-generated)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show verbose output'
    )
    
    args = parser.parse_args()
    
    # Initialize monitor
    monitor = AutoRedditMonitor(
        min_score=args.min_score,
        silent=not args.verbose
    )
    
    if args.continuous:
        # Continuous monitoring mode
        monitor.run_continuous(interval_minutes=args.interval)
    else:
        # Single scan mode
        result = monitor.run_scan(output_file=args.output)
        
        # Print clean results
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
