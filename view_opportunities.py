#!/usr/bin/env python3
"""
Simple viewer for Reddit opportunities.
Displays results in clean, readable format.
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, List, Any


def find_latest_opportunities_file() -> str:
    """Find the most recent opportunities file."""
    data_dir = "data"
    if not os.path.exists(data_dir):
        return None
    
    files = [f for f in os.listdir(data_dir) if f.startswith('opportunities_') and f.endswith('.json')]
    if not files:
        return None
    
    # Sort by filename (which includes timestamp)
    latest = max(files)
    return os.path.join(data_dir, latest)


def format_time(timestamp: str) -> str:
    """Format timestamp to readable format."""
    try:
        if isinstance(timestamp, (int, float)):
            dt = datetime.utcfromtimestamp(timestamp)
        else:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        
        # Calculate time ago
        now = datetime.utcnow()
        diff = now - dt.replace(tzinfo=None)
        
        hours = diff.total_seconds() / 3600
        if hours < 1:
            return f"{int(diff.total_seconds() / 60)} minutes ago"
        elif hours < 24:
            return f"{int(hours)} hours ago"
        else:
            return f"{int(hours / 24)} days ago"
    except Exception:
        return str(timestamp)


def display_opportunity(opp: Dict[str, Any], index: int):
    """Display a single opportunity in formatted style."""
    print(f"\n{'='*80}")
    print(f"#{index} | Score: {opp['relevance_score']}/100 | {opp['priority_level'].upper()}")
    print(f"{'='*80}")
    
    print(f"\n📌 TITLE:")
    print(f"   {opp['title']}")
    
    print(f"\n📍 LOCATION:")
    print(f"   Subreddit: {opp['subreddit']}")
    print(f"   Posted: {format_time(opp.get('time_posted', ''))}")
    print(f"   Engagement: {opp.get('upvotes', 0)} upvotes, {opp.get('comments', 0)} comments")
    
    print(f"\n📝 CONTENT:")
    content = opp.get('content', '')
    if len(content) > 200:
        print(f"   {content[:200]}...")
    else:
        print(f"   {content}")
    
    print(f"\n🎯 MATCHED KEYWORDS:")
    keywords = opp.get('matched_keywords', [])
    if keywords:
        for kw in keywords[:3]:
            print(f"   • {kw}")
    else:
        print(f"   (No keywords listed)")
    
    print(f"\n💡 ENGAGEMENT STRATEGY:")
    print(f"   {opp.get('engagement_strategy', 'No strategy provided')}")
    
    print(f"\n🔗 URL:")
    print(f"   {opp['url']}")


def display_summary(data: Dict[str, Any]):
    """Display summary statistics."""
    print("\n" + "="*80)
    print("REDDIT OPPORTUNITIES SUMMARY")
    print("="*80)
    
    print(f"\n📊 SCAN INFORMATION:")
    print(f"   Scan Time: {data.get('scan_timestamp', 'Unknown')}")
    print(f"   Total Opportunities: {data.get('total_opportunities', 0)}")
    print(f"   Min Score Threshold: {data.get('min_score_threshold', 70)}")
    
    opportunities = data.get('opportunities', [])
    
    if opportunities:
        # Calculate statistics
        scores = [opp['relevance_score'] for opp in opportunities]
        avg_score = sum(scores) / len(scores)
        max_score = max(scores)
        min_score = min(scores)
        
        print(f"\n📈 SCORE STATISTICS:")
        print(f"   Average Score: {avg_score:.1f}")
        print(f"   Highest Score: {max_score}")
        print(f"   Lowest Score: {min_score}")
        
        # Priority distribution
        priorities = {}
        for opp in opportunities:
            priority = opp.get('priority_level', 'unknown')
            priorities[priority] = priorities.get(priority, 0) + 1
        
        print(f"\n🎯 PRIORITY DISTRIBUTION:")
        for priority, count in sorted(priorities.items(), key=lambda x: x[1], reverse=True):
            print(f"   {priority}: {count}")
        
        # Subreddit distribution
        subreddits = {}
        for opp in opportunities:
            sub = opp.get('subreddit', 'unknown')
            subreddits[sub] = subreddits.get(sub, 0) + 1
        
        print(f"\n📍 TOP SUBREDDITS:")
        for sub, count in sorted(subreddits.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"   {sub}: {count}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="View Reddit opportunities in clean format"
    )
    
    parser.add_argument(
        'file',
        nargs='?',
        default=None,
        help='Opportunities JSON file (default: latest in data/)'
    )
    
    parser.add_argument(
        '--summary-only', '-s',
        action='store_true',
        help='Show only summary, not individual opportunities'
    )
    
    parser.add_argument(
        '--top', '-t',
        type=int,
        default=None,
        help='Show only top N opportunities'
    )
    
    args = parser.parse_args()
    
    # Find file
    if args.file:
        filepath = args.file
    else:
        filepath = find_latest_opportunities_file()
    
    if not filepath or not os.path.exists(filepath):
        print("❌ No opportunities file found.")
        print("\nRun the monitor first:")
        print("   python auto_reddit_monitor.py")
        sys.exit(1)
    
    # Load data
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        sys.exit(1)
    
    # Display summary
    display_summary(data)
    
    # Display opportunities
    if not args.summary_only:
        opportunities = data.get('opportunities', [])
        
        if not opportunities:
            print("\n\n📭 No opportunities found in this scan.")
            print("\nTry:")
            print("   • Lowering the score threshold: python auto_reddit_monitor.py --min-score 60")
            print("   • Waiting for new posts and running another scan")
        else:
            # Limit if requested
            if args.top:
                opportunities = opportunities[:args.top]
            
            print(f"\n\n{'='*80}")
            print(f"OPPORTUNITIES DETAILS ({len(opportunities)} items)")
            print(f"{'='*80}")
            
            for i, opp in enumerate(opportunities, 1):
                display_opportunity(opp, i)
            
            print(f"\n\n{'='*80}")
            print(f"END OF OPPORTUNITIES ({len(opportunities)} total)")
            print(f"{'='*80}\n")


if __name__ == "__main__":
    main()
