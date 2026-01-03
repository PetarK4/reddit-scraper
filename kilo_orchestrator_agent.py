#!/usr/bin/env python3
"""
Kilo Code Orchestrator Agent
Production-ready agent that processes search queries and returns high-value Reddit posts in JSON format.

This agent integrates with the existing Reddit scraper infrastructure to:
- Accept search queries from users
- Search Google for Reddit posts
- Filter and extract relevant content
- Score posts using the Kilo Knowledge Base
- Return only high-value, actionable Reddit posts in JSON format
"""

import json
import argparse
import sys
import os
from datetime import datetime
from typing import List, Dict, Optional, Any
import time

# Import existing infrastructure
from scraper.scraper import RedditScraper
from scraper.content_extractor import RedditContentExtractor
from scorer.advanced_scorer import AdvancedRelevanceScorer


class KiloOrchestratorAgent:
    """
    Interactive agent that processes search queries and returns high-value Reddit posts.
    """
    
    def __init__(self, kb_path: str = None, min_score: int = 70, max_results: int = None):
        """
        Initialize the Kilo Orchestrator Agent.
        
        Args:
            kb_path: Path to Kilo_knowledge_full.json
            min_score: Minimum relevance score threshold (default: 70)
            max_results: Maximum number of results to return (default: None = all)
        """
        self.kb_path = kb_path or self._get_default_kb_path()
        self.min_score = min_score
        self.max_results = max_results
        
        # Initialize components
        print("[INFO] Initializing Kilo Orchestrator Agent...")
        self.scraper = RedditScraper()
        self.extractor = RedditContentExtractor()
        self.scorer = AdvancedRelevanceScorer(kb_path=self.kb_path)
        
        # Statistics
        self.stats = {
            "queries_processed": 0,
            "posts_found": 0,
            "posts_scored": 0,
            "high_value_posts": 0,
            "filtered_posts": 0
        }
        
        print(f"[SUCCESS] Agent initialized with min_score={min_score}")
        print(f"[INFO] Knowledge base: {self.kb_path}")
    
    def _get_default_kb_path(self) -> str:
        """Get default path to Kilo_knowledge_full.json."""
        return os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "Kilo_knowledge_full.json"
        )
    
    def _is_valid_reddit_post_url(self, url: str) -> bool:
        """
        Check if URL is a valid direct Reddit post URL.
        
        Args:
            url: URL to validate
            
        Returns:
            True if valid post URL, False otherwise
        """
        # Must contain /r/ and /comments/
        if '/r/' not in url or '/comments/' not in url:
            return False
        
        # Skip /search?q= URLs
        if '/search?' in url:
            return False
        
        # Skip user profiles
        if '/user/' in url.lower():
            return False
        
        # Check for comment URLs (extra path segments after post)
        # Valid post URL: /r/subreddit/comments/post_id/title/
        # Invalid comment URL: /r/subreddit/comments/post_id/title/comment_id/extra/
        parts = url.split('/comments/')
        if len(parts) > 1:
            after_comments = parts[1].rstrip('/')
            # Count slashes after /comments/
            # Should be: post_id/title (2 segments max)
            # Comment URLs have: post_id/title/comment_id/... (3+ segments)
            segments = [s for s in after_comments.split('/') if s]
            if len(segments) > 2:
                return False  # This is a comment URL
        
        return True
    
    def _filter_off_topic_subreddits(self, subreddit: str) -> bool:
        """
        Filter out off-topic subreddits.
        
        Args:
            subreddit: Subreddit name
            
        Returns:
            True if subreddit is relevant, False if off-topic
        """
        # Off-topic subreddits to exclude
        off_topic = [
            'memes', 'funny', 'jokes', 'dankmemes', 'adviceanimals',
            'gaming', 'sports', 'politics', 'news', 'worldnews',
            'pics', 'gifs', 'videos', 'aww', 'food'
        ]
        
        subreddit_lower = subreddit.lower()
        
        # Check if subreddit is in off-topic list
        if subreddit_lower in off_topic:
            return False
        
        # Relevant subreddits (programming, AI, developer tools)
        relevant_keywords = [
            'programming', 'coding', 'code', 'developer', 'dev',
            'vscode', 'jetbrains', 'ide', 'ai', 'machinelearning',
            'artificial', 'tech', 'software', 'engineer', 'python',
            'javascript', 'web', 'app', 'tool', 'productivity'
        ]
        
        # Check if subreddit contains relevant keywords
        for keyword in relevant_keywords:
            if keyword in subreddit_lower:
                return True
        
        # Default: allow (will be filtered by relevance score anyway)
        return True
    
    def process_query(self, query: str, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Process a single search query and return high-value Reddit posts.
        
        Args:
            query: Search query (e.g., "best AI coding tools")
            limit: Maximum number of posts to scrape from Google
            
        Returns:
            List of high-value Reddit posts in JSON format
        """
        print(f"\n{'='*80}")
        print(f"[INFO] Processing query: '{query}'")
        print(f"{'='*80}\n")
        
        self.stats["queries_processed"] += 1
        
        # Step 1: Search Google for Reddit posts
        print("[STEP 1] Searching Google for Reddit posts...")
        search_query = f"site:reddit.com {query}"
        raw_posts = self.scraper.scrape_reddit(query, limit=limit)
        
        if not raw_posts:
            print("[WARNING] No posts found for this query")
            return []
        
        self.stats["posts_found"] += len(raw_posts)
        print(f"[SUCCESS] Found {len(raw_posts)} posts from Google search")
        
        # Step 2: Filter valid post URLs
        print("\n[STEP 2] Filtering valid post URLs...")
        valid_posts = []
        for post in raw_posts:
            url = post.get('url', '')
            subreddit = post.get('subreddit', '')
            
            # Check if URL is valid
            if not self._is_valid_reddit_post_url(url):
                print(f"[SKIP] Invalid URL format: {url}")
                continue
            
            # Check if subreddit is relevant
            if not self._filter_off_topic_subreddits(subreddit):
                print(f"[SKIP] Off-topic subreddit: r/{subreddit}")
                continue
            
            valid_posts.append(post)
        
        print(f"[SUCCESS] Filtered to {len(valid_posts)} valid posts")
        
        if not valid_posts:
            print("[WARNING] No valid posts after filtering")
            return []
        
        # Step 3: Extract comprehensive content
        print("\n[STEP 3] Extracting comprehensive content...")
        extracted_posts = []
        for i, post in enumerate(valid_posts, 1):
            url = post.get('url', '')
            print(f"[INFO] Extracting post {i}/{len(valid_posts)}: {url}")
            
            # Extract content
            content_data = self.extractor.extract_comprehensive_content(url)
            
            if content_data:
                extracted_posts.append(content_data)
                print(f"[SUCCESS] Extracted: {content_data['post'].get('title', 'Untitled')[:60]}...")
            else:
                print(f"[ERROR] Failed to extract content from {url}")
            
            # Rate limiting delay
            if i < len(valid_posts):
                time.sleep(2)
        
        print(f"[SUCCESS] Extracted content from {len(extracted_posts)} posts")
        
        if not extracted_posts:
            print("[WARNING] No content extracted")
            return []
        
        # Step 4: Score relevance
        print("\n[STEP 4] Scoring relevance using Kilo Knowledge Base...")
        high_value_results = []
        
        for content_item in extracted_posts:
            post_data = content_item.get('post', {})
            
            # Extract post details
            title = post_data.get('title', '')
            content = post_data.get('content', '')
            subreddit = post_data.get('subreddit', '')
            url = content_item.get('extraction_info', {}).get('clean_url', '')
            created_utc = post_data.get('created_utc', 0)
            
            # Score the post
            score_result = self.scorer.score_content_relevance(title, content)
            relevance_score = score_result.get('relevance_score', 0)
            
            self.stats["posts_scored"] += 1
            
            print(f"[SCORE] {relevance_score}/100 - {title[:60]}...")
            
            # Filter by minimum score
            if relevance_score >= self.min_score:
                # Format output
                result = {
                    "title": title,
                    "content": self._truncate_content(content, max_length=200),
                    "subreddit": f"r/{subreddit}",
                    "post_type": "post",
                    "time_posted": self._format_timestamp(created_utc),
                    "relevance_score": relevance_score,
                    "url": url,
                    "scoring_details": {
                        "priority_level": score_result.get('priority_level', ''),
                        "content_type": score_result.get('content_type', ''),
                        "matched_keywords": score_result.get('matched_keywords', [])[:3],
                        "scoring_rationale": score_result.get('scoring_rationale', '')
                    }
                }
                
                high_value_results.append(result)
                self.stats["high_value_posts"] += 1
                print(f"[HIGH VALUE] Added to results (score: {relevance_score})")
            else:
                self.stats["filtered_posts"] += 1
                print(f"[FILTERED] Below threshold (score: {relevance_score} < {self.min_score})")
        
        # Step 5: Sort by relevance score (highest first)
        high_value_results.sort(key=lambda x: x['relevance_score'], reverse=True)
        
        # Apply max_results limit if specified
        if self.max_results and len(high_value_results) > self.max_results:
            high_value_results = high_value_results[:self.max_results]
            print(f"[INFO] Limited to top {self.max_results} results")
        
        print(f"\n[SUCCESS] Found {len(high_value_results)} high-value posts (score >= {self.min_score})")
        
        return high_value_results
    
    def _truncate_content(self, content: str, max_length: int = 200) -> str:
        """
        Truncate content to specified length.
        
        Args:
            content: Content to truncate
            max_length: Maximum length
            
        Returns:
            Truncated content with ellipsis if needed
        """
        if not content:
            return ""
        
        if len(content) <= max_length:
            return content
        
        return content[:max_length].rsplit(' ', 1)[0] + "..."
    
    def _format_timestamp(self, timestamp: float) -> str:
        """
        Format Unix timestamp to ISO 8601 format.
        
        Args:
            timestamp: Unix timestamp
            
        Returns:
            ISO 8601 formatted timestamp
        """
        if not timestamp:
            return ""
        
        try:
            dt = datetime.utcfromtimestamp(timestamp)
            return dt.isoformat() + 'Z'
        except (ValueError, OSError):
            return ""
    
    def process_multiple_queries(self, queries: List[str], limit: int = 20) -> Dict[str, Any]:
        """
        Process multiple search queries.
        
        Args:
            queries: List of search queries
            limit: Maximum posts per query
            
        Returns:
            Dictionary with results for each query
        """
        print(f"\n[INFO] Processing {len(queries)} queries...")
        
        all_results = {}
        
        for i, query in enumerate(queries, 1):
            print(f"\n{'#'*80}")
            print(f"# Query {i}/{len(queries)}")
            print(f"{'#'*80}")
            
            results = self.process_query(query, limit=limit)
            all_results[query] = results
            
            # Delay between queries to avoid rate limiting
            if i < len(queries):
                print(f"\n[INFO] Waiting 5 seconds before next query...")
                time.sleep(5)
        
        return all_results
    
    def save_results(self, results: Any, output_file: str):
        """
        Save results to JSON file.
        
        Args:
            results: Results to save
            output_file: Output file path
        """
        try:
            # Add metadata
            output_data = {
                "metadata": {
                    "generated_at": datetime.utcnow().isoformat() + 'Z',
                    "agent": "Kilo Orchestrator Agent",
                    "min_score_threshold": self.min_score,
                    "max_results_per_query": self.max_results,
                    "knowledge_base": self.kb_path
                },
                "statistics": self.stats,
                "results": results
            }
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)
            
            print(f"\n[SUCCESS] Results saved to {output_file}")
        except Exception as e:
            print(f"\n[ERROR] Failed to save results: {e}")
    
    def print_statistics(self):
        """Print agent statistics."""
        print(f"\n{'='*80}")
        print("AGENT STATISTICS")
        print(f"{'='*80}")
        print(f"Queries processed:     {self.stats['queries_processed']}")
        print(f"Posts found:           {self.stats['posts_found']}")
        print(f"Posts scored:          {self.stats['posts_scored']}")
        print(f"High-value posts:      {self.stats['high_value_posts']}")
        print(f"Filtered posts:        {self.stats['filtered_posts']}")
        if self.stats['posts_scored'] > 0:
            success_rate = (self.stats['high_value_posts'] / self.stats['posts_scored']) * 100
            print(f"Success rate:          {success_rate:.1f}%")
        print(f"{'='*80}\n")


def interactive_mode(agent: KiloOrchestratorAgent):
    """
    Run agent in interactive mode.
    
    Args:
        agent: KiloOrchestratorAgent instance
    """
    print("\n" + "="*80)
    print("KILO CODE ORCHESTRATOR AGENT - INTERACTIVE MODE")
    print("="*80)
    print("\nThis agent searches Reddit for high-value posts related to AI coding tools.")
    print("It filters and scores posts using the Kilo Knowledge Base.")
    print("\nCommands:")
    print("  - Enter a search query (e.g., 'best AI coding tools')")
    print("  - Type 'quit' or 'exit' to stop")
    print("  - Type 'stats' to view statistics")
    print("  - Type 'help' for more information")
    print("="*80 + "\n")
    
    while True:
        try:
            query = input("Enter search query: ").strip()
            
            if not query:
                continue
            
            if query.lower() in ['quit', 'exit', 'q']:
                print("\n[INFO] Exiting interactive mode...")
                agent.print_statistics()
                break
            
            if query.lower() == 'stats':
                agent.print_statistics()
                continue
            
            if query.lower() == 'help':
                print("\nHELP:")
                print("  - Enter any search query to find relevant Reddit posts")
                print("  - Results are filtered by relevance score (min: {})".format(agent.min_score))
                print("  - Posts are scored using the Kilo Knowledge Base")
                print("  - Only high-value, actionable posts are returned")
                print()
                continue
            
            # Process query
            results = agent.process_query(query, limit=15)
            
            # Display results
            if results:
                print(f"\n{'='*80}")
                print(f"RESULTS FOR: '{query}'")
                print(f"{'='*80}\n")
                
                for i, result in enumerate(results, 1):
                    print(f"{i}. [{result['relevance_score']}/100] {result['title']}")
                    print(f"   Subreddit: {result['subreddit']}")
                    print(f"   URL: {result['url']}")
                    print(f"   Content: {result['content'][:100]}...")
                    print()
                
                # Ask if user wants to save
                save = input("Save results to file? (y/n): ").strip().lower()
                if save == 'y':
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"kilo_results_{timestamp}.json"
                    agent.save_results({query: results}, filename)
            else:
                print("\n[INFO] No high-value posts found for this query.")
            
            print()
        
        except KeyboardInterrupt:
            print("\n\n[INFO] Interrupted by user. Exiting...")
            agent.print_statistics()
            break
        except Exception as e:
            print(f"\n[ERROR] An error occurred: {e}")
            print("Please try again.\n")


def main():
    """Main entry point for the Kilo Orchestrator Agent."""
    parser = argparse.ArgumentParser(
        description="Kilo Code Orchestrator Agent - Find high-value Reddit posts for AI coding tools",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python kilo_orchestrator_agent.py

  # Single query mode
  python kilo_orchestrator_agent.py --query "best AI coding tools" --min-score 70

  # Multiple queries with output file
  python kilo_orchestrator_agent.py --query "VS Code AI extensions" "JetBrains AI assistant" --output results.json

  # Custom settings
  python kilo_orchestrator_agent.py --query "AI debugging tools" --min-score 60 --max-results 10
        """
    )
    
    parser.add_argument(
        '--query', '-q',
        nargs='+',
        help='Search query or queries (e.g., "best AI coding tools")'
    )
    
    parser.add_argument(
        '--min-score', '-s',
        type=int,
        default=70,
        help='Minimum relevance score threshold (default: 70)'
    )
    
    parser.add_argument(
        '--max-results', '-m',
        type=int,
        default=None,
        help='Maximum number of results per query (default: unlimited)'
    )
    
    parser.add_argument(
        '--output', '-o',
        type=str,
        default=None,
        help='Output JSON file path (default: auto-generated with timestamp)'
    )
    
    parser.add_argument(
        '--kb-path',
        type=str,
        default=None,
        help='Path to Kilo_knowledge_full.json (default: auto-detect)'
    )
    
    parser.add_argument(
        '--limit', '-l',
        type=int,
        default=15,
        help='Maximum posts to scrape per query (default: 15)'
    )
    
    args = parser.parse_args()
    
    # Initialize agent
    try:
        agent = KiloOrchestratorAgent(
            kb_path=args.kb_path,
            min_score=args.min_score,
            max_results=args.max_results
        )
    except Exception as e:
        print(f"[ERROR] Failed to initialize agent: {e}")
        sys.exit(1)
    
    # Run in appropriate mode
    if args.query:
        # Command-line mode with queries
        print(f"[INFO] Running in command-line mode with {len(args.query)} queries")
        
        if len(args.query) == 1:
            # Single query
            results = agent.process_query(args.query[0], limit=args.limit)
            output_data = {args.query[0]: results}
        else:
            # Multiple queries
            output_data = agent.process_multiple_queries(args.query, limit=args.limit)
        
        # Save results
        if args.output:
            output_file = args.output
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"kilo_results_{timestamp}.json"
        
        agent.save_results(output_data, output_file)
        
        # Print statistics
        agent.print_statistics()
        
        # Print summary
        total_results = sum(len(results) for results in output_data.values())
        print(f"[SUCCESS] Found {total_results} high-value posts across {len(args.query)} queries")
        print(f"[INFO] Results saved to: {output_file}")
    
    else:
        # Interactive mode
        interactive_mode(agent)


if __name__ == "__main__":
    main()
