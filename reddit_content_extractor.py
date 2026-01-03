#!/usr/bin/env python3
"""
Reddit Content Extraction Main Script
Subtask 2: Convert URLs to JSON and extract post/comment content from Reddit

This script processes the collected Reddit URLs from Subtask 1 and extracts
comprehensive content including posts, comments, and metadata.
"""

import json
import sys
import argparse
from pathlib import Path
from datetime import datetime

# Add the scraper module to the path
sys.path.append(str(Path(__file__).parent))

from scraper.content_extractor import RedditContentExtractor


def main():
    """Main function to run the Reddit content extraction."""
    
    parser = argparse.ArgumentParser(
        description="Extract comprehensive content from Reddit posts and comments",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python reddit_content_extractor.py                    # Process all collected URLs
  python reddit_content_extractor.py --max 10          # Process only first 10 URLs
  python reddit_content_extractor.py --input custom.json --output custom_output.json
        """
    )
    
    parser.add_argument(
        '--input', 
        type=str, 
        default='data/reddit_links_collected.json',
        help='Input JSON file with collected Reddit URLs (default: data/reddit_links_collected.json)'
    )
    
    parser.add_argument(
        '--output', 
        type=str, 
        default='data/reddit_content_extracted.json',
        help='Output JSON file for extracted content (default: data/reddit_content_extracted.json)'
    )
    
    parser.add_argument(
        '--max', 
        type=int, 
        default=None,
        help='Maximum number of posts to process (default: all)'
    )
    
    parser.add_argument(
        '--dry-run', 
        action='store_true',
        help='Show what would be processed without actually extracting content'
    )
    
    parser.add_argument(
        '--verbose', 
        action='store_true',
        help='Enable verbose output'
    )
    
    args = parser.parse_args()
    
    # Validate input file exists
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"[ERROR] Input file not found: {args.input}")
        print(f"[ERROR] Please ensure Subtask 1 has been completed and the file exists.")
        return 1
    
    # Create output directory if it doesn't exist
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    print("=" * 80)
    print("REDDIT CONTENT EXTRACTION - SUBTASK 2")
    print("=" * 80)
    print(f"Started at: {datetime.utcnow().isoformat()}Z")
    print(f"Input file: {args.input}")
    print(f"Output file: {args.output}")
    if args.max:
        print(f"Max posts to process: {args.max}")
    print(f"Dry run: {args.dry_run}")
    print(f"Verbose: {args.verbose}")
    print("-" * 80)
    
    try:
        # Initialize the content extractor
        extractor = RedditContentExtractor()
        
        # Load and preview the collected URLs
        print("[INFO] Loading collected URLs...")
        collected_data = extractor.load_collected_urls(args.input)
        posts = collected_data.get('posts', [])
        
        print(f"[INFO] Found {len(posts)} collected URLs")
        
        if not posts:
            print("[WARNING] No URLs found in the input file")
            return 0
        
        # Show preview of what will be processed
        print(f"\n[PREVIEW] First 3 URLs to be processed:")
        for i, post in enumerate(posts[:3], 1):
            url = post.get('url', 'No URL')
            title = post.get('title', 'No title')[:60]
            subreddit = post.get('subreddit', 'Unknown')
            print(f"  {i}. [{subreddit}] {title}...")
            print(f"     URL: {url}")
        
        if len(posts) > 3:
            print(f"  ... and {len(posts) - 3} more URLs")
        
        if args.dry_run:
            print(f"\n[DRY RUN] Would process {len(posts)} URLs")
            print(f"[DRY RUN] Output would be saved to: {args.output}")
            return 0
        
        # Process the URLs and extract content
        print(f"\n[INFO] Starting content extraction...")
        results = extractor.process_collected_urls(
            input_file=args.input,
            output_file=args.output,
            max_posts=args.max
        )
        
        # Print final summary
        print("\n" + "=" * 80)
        print("EXTRACTION COMPLETED SUCCESSFULLY")
        print("=" * 80)
        print(f"Completed at: {datetime.utcnow().isoformat()}Z")
        print(f"Results saved to: {args.output}")
        
        summary = results.get('extraction_summary', {})
        print(f"Total posts processed: {summary.get('total_posts_processed', 0)}")
        print(f"Successful extractions: {summary.get('successful_extractions', 0)}")
        print(f"Failed extractions: {summary.get('failed_extractions', 0)}")
        print(f"Total comments extracted: {summary.get('total_comments_extracted', 0)}")
        print(f"Success rate: {summary.get('extraction_success_rate', '0%')}")
        
        if args.verbose and summary.get('extraction_errors'):
            print(f"\nExtraction errors ({len(summary['extraction_errors'])} total):")
            for error in summary['extraction_errors']:
                print(f"  - {error}")
        
        print(f"\n[SUCCESS] Content extraction completed!")
        print(f"[INFO] Extracted content is ready for relevance scoring in the next subtask.")
        
        return 0
        
    except KeyboardInterrupt:
        print("\n[WARNING] Extraction interrupted by user")
        return 1
    except Exception as e:
        print(f"[ERROR] Unexpected error during extraction: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)