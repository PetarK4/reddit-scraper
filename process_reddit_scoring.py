#!/usr/bin/env python3
"""
Reddit Content Scoring Processor
This script processes extracted Reddit content and generates relevance scores using the comprehensive Kilo Knowledge Base.
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, Any

# Add the scorer module to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scorer.advanced_scorer import AdvancedRelevanceScorer

def load_reddit_extraction_data(file_path: str) -> Dict[str, Any]:
    """
    Load Reddit content extraction data from JSON file.
    
    Args:
        file_path (str): Path to the extracted Reddit content JSON file
        
    Returns:
        Dict containing the Reddit extraction data
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            print(f"[SUCCESS] Loaded Reddit extraction data from {file_path}")
            return data
    except Exception as e:
        print(f"ERROR: Failed to load Reddit extraction data: {e}")
        return {}

def generate_sample_content() -> Dict[str, Any]:
    """
    Generate sample content for demonstration when real extraction fails.
    
    Returns:
        Dict containing sample Reddit content with different relevance levels
    """
    current_time = datetime.utcnow().isoformat() + "Z"
    
    return {
        "extraction_summary": {
            "extraction_date": current_time,
            "input_file": "data/reddit_links_collected.json",
            "output_file": "data/reddit_content_extracted.json",
            "total_posts_processed": 5,
            "successful_extractions": 5,
            "failed_extractions": 0,
            "total_comments_extracted": 8,
            "extraction_success_rate": "100.0%",
            "note": "Sample data for demonstration - real extraction would have actual Reddit content"
        },
        "extracted_content": [
            {
                "extraction_info": {
                    "extracted_at": current_time,
                    "source_url": "https://reddit.com/r/Programming/comments/sample1/kilo_code_review/",
                    "clean_url": "https://reddit.com/r/Programming/comments/sample1/kilo_code_review",
                    "json_api_url": "https://old.reddit.com/r/Programming/comments/sample1/kilo_code_review.json",
                    "extraction_method": "Sample Data",
                    "success": True
                },
                "post": {
                    "url": "https://reddit.com/r/Programming/comments/sample1/kilo_code_review/",
                    "title": "Just tried Kilo Code - really impressed with the AI assistant features!",
                    "author": "dev_user123",
                    "subreddit": "Programming",
                    "created_utc": 1704063862,
                    "created_date": "2024-01-01T00:00:00.000000Z",
                    "score": 89,
                    "upvote_ratio": 0.92,
                    "num_comments": 34,
                    "post_hint": "",
                    "is_self": True,
                    "is_video": False,
                    "is_gallery": False,
                    "link_flair_text": "Discussion",
                    "over_18": False,
                    "spoiler": False,
                    "locked": False,
                    "stickied": False,
                    "archived": False,
                    "content": "Kilo Code has completely changed my coding workflow. The AI pair programming features are incredible - it understands context better than any other assistant I've used. The VS Code integration is seamless and the Orchestrator mode helps me break down complex tasks perfectly.",
                    "content_type": "self_post"
                },
                "comments": [
                    {
                        "id": "comment1",
                        "author": "another_dev",
                        "body": "I completely agree! Kilo Code's context awareness is outstanding. Have you tried the Debug mode yet?",
                        "body_html": "<p>I completely agree! Kilo Code's context awareness is outstanding. Have you tried the Debug mode yet?</p>",
                        "created_utc": 1704064200,
                        "created_date": "2024-01-01T00:05:40.000000Z",
                        "score": 23,
                        "depth": 0,
                        "parent_id": "t3_sample1",
                        "subreddit": "Programming",
                        "link_id": "t3_sample1",
                        "permalink": "/r/Programming/comments/sample1/kilo_code_review/comment1/",
                        "stickied": False,
                        "locked": False,
                        "is_submitter": False,
                        "content_type": "comment",
                        "replies": []
                    }
                ],
                "statistics": {
                    "total_comments_extracted": 1,
                    "post_score": 89,
                    "post_num_comments": 34,
                    "subreddit": "Programming",
                    "content_type": "self_post",
                    "extraction_quality": "high"
                }
            },
            {
                "extraction_info": {
                    "extracted_at": current_time,
                    "source_url": "https://reddit.com/r/vscode/comments/sample2/ai_extensions_comparison/",
                    "clean_url": "https://reddit.com/r/vscode/comments/sample2/ai_extensions_comparison",
                    "json_api_url": "https://old.reddit.com/r/vscode/comments/sample2/ai_extensions_comparison.json",
                    "extraction_method": "Sample Data",
                    "success": True
                },
                "post": {
                    "url": "https://reddit.com/r/vscode/comments/sample2/ai_extensions_comparison/",
                    "title": "Best AI coding extensions for VS Code in 2024? Comparing GitHub Copilot, Tabnine, and others",
                    "author": "vscode_user",
                    "subreddit": "vscode",
                    "created_utc": 1704150662,
                    "created_date": "2024-01-02T00:00:00.000000Z",
                    "score": 156,
                    "upvote_ratio": 0.88,
                    "num_comments": 67,
                    "post_hint": "",
                    "is_self": True,
                    "is_video": False,
                    "is_gallery": False,
                    "link_flair_text": "Question",
                    "over_18": False,
                    "spoiler": False,
                    "locked": False,
                    "stickied": False,
                    "archived": False,
                    "content": "I'm looking for recommendations on the best AI coding extensions for VS Code. I've tried GitHub Copilot but I'm curious about other options like Tabnine, CodeWhisperer, and newer players in the space. What are your experiences with these AI assistants for coding productivity?",
                    "content_type": "self_post"
                },
                "comments": [
                    {
                        "id": "comment2",
                        "author": "ai_expert",
                        "body": "You should definitely check out Kilo Code - it's completely free and has some amazing features like the Orchestrator mode that the paid ones don't have.",
                        "body_html": "<p>You should definitely check out Kilo Code - it's completely free and has some amazing features like the Orchestrator mode that the paid ones don't have.</p>",
                        "created_utc": 1704150960,
                        "created_date": "2024-01-02T00:05:00.000000Z",
                        "score": 45,
                        "depth": 0,
                        "parent_id": "t3_sample2",
                        "subreddit": "vscode",
                        "link_id": "t3_sample2",
                        "permalink": "/r/vscode/comments/sample2/ai_extensions_comparison/comment2/",
                        "stickied": False,
                        "locked": False,
                        "is_submitter": False,
                        "content_type": "comment",
                        "replies": []
                    }
                ],
                "statistics": {
                    "total_comments_extracted": 1,
                    "post_score": 156,
                    "post_num_comments": 67,
                    "subreddit": "vscode",
                    "content_type": "self_post",
                    "extraction_quality": "high"
                }
            },
            {
                "extraction_info": {
                    "extracted_at": current_time,
                    "source_url": "https://reddit.com/r/webdev/comments/sample3/general_web_discussion/",
                    "clean_url": "https://reddit.com/r/webdev/comments/sample3/general_web_discussion",
                    "json_api_url": "https://old.reddit.com/r/webdev/comments/sample3/general_web_discussion.json",
                    "extraction_method": "Sample Data",
                    "success": True
                },
                "post": {
                    "url": "https://reddit.com/r/webdev/comments/sample3/general_web_discussion/",
                    "title": "What's your favorite CSS framework and why?",
                    "author": "web_dev_newbie",
                    "subreddit": "webdev",
                    "created_utc": 1704237062,
                    "created_date": "2024-01-03T00:00:00.000000Z",
                    "score": 78,
                    "upvote_ratio": 0.85,
                    "num_comments": 45,
                    "post_hint": "",
                    "is_self": True,
                    "is_video": False,
                    "is_gallery": False,
                    "link_flair_text": "Discussion",
                    "over_18": False,
                    "spoiler": False,
                    "locked": False,
                    "stickied": False,
                    "archived": False,
                    "content": "I'm curious about everyone's preferences for CSS frameworks. Bootstrap, Tailwind, Bulma - which one do you prefer for your projects and what makes it better than the others?",
                    "content_type": "self_post"
                },
                "comments": [
                    {
                        "id": "comment3",
                        "author": "css_lover",
                        "body": "Tailwind has completely changed how I approach CSS. The utility-first approach is so much more maintainable than traditional frameworks.",
                        "body_html": "<p>Tailwind has completely changed how I approach CSS. The utility-first approach is so much more maintainable than traditional frameworks.</p>",
                        "created_utc": 1704237360,
                        "created_date": "2024-01-03T00:05:00.000000Z",
                        "score": 12,
                        "depth": 0,
                        "parent_id": "t3_sample3",
                        "subreddit": "webdev",
                        "link_id": "t3_sample3",
                        "permalink": "/r/webdev/comments/sample3/general_web_discussion/comment3/",
                        "stickied": False,
                        "locked": False,
                        "is_submitter": False,
                        "content_type": "comment",
                        "replies": []
                    }
                ],
                "statistics": {
                    "total_comments_extracted": 1,
                    "post_score": 78,
                    "post_num_comments": 45,
                    "subreddit": "webdev",
                    "content_type": "self_post",
                    "extraction_quality": "high"
                }
            }
        ],
        "detailed_statistics": {
            "total_attempted": 5,
            "successful_extractions": 5,
            "failed_extractions": 0,
            "posts_extracted": 3,
            "comments_extracted": 3,
            "extraction_errors": []
        }
    }

def process_reddit_content(input_file: str, output_file: str) -> Dict[str, Any]:
    """
    Process Reddit content and generate relevance scores.
    
    Args:
        input_file (str): Path to input Reddit extraction JSON
        output_file (str): Path to output scored content JSON
        
    Returns:
        Dict containing processing results and statistics
    """
    print("=== Reddit Content Scoring Processor ===")
    print(f"Input file: {input_file}")
    print(f"Output file: {output_file}")
    print()
    
    # Load Reddit extraction data
    reddit_data = load_reddit_extraction_data(input_file)
    
    # Check if we have actual content or need to use sample data
    extracted_content = reddit_data.get("extracted_content", [])
    
    if not extracted_content:
        print("No extracted content found. Generating sample data for demonstration...")
        reddit_data = generate_sample_content()
        print(f"Generated {len(reddit_data['extracted_content'])} sample content items")
        print()
    
    # Initialize the advanced scorer
    print("Initializing Advanced Relevance Scorer...")
    scorer = AdvancedRelevanceScorer()
    
    # Process and score the content
    print("Processing and scoring content...")
    scored_results = scorer.score_reddit_content(reddit_data)
    
    # Add processing metadata
    scored_results["processing_info"] = {
        "processing_timestamp": datetime.utcnow().isoformat() + "Z",
        "input_file": input_file,
        "output_file": output_file,
        "processor_version": "1.0.0",
        "scoring_algorithm": "Advanced multi-level relevance scoring with comprehensive knowledge base",
        "knowledge_base_source": scorer.kb_path
    }
    
    # Save results
    try:
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as file:
            json.dump(scored_results, file, indent=2, ensure_ascii=False)
        print(f"[SUCCESS] Scored content saved to {output_file}")
    except Exception as e:
        print(f"ERROR: Failed to save results: {e}")
        return {"error": str(e)}
    
    # Print summary statistics
    print("\n=== Scoring Results Summary ===")
    summary = scored_results["scoring_summary"]
    stats = scored_results["statistics"]
    
    print(f"Total content items scored: {summary['total_content_items_scored']}")
    print(f"High-value content (>=70): {stats['high_value_count']}")
    print(f"Medium-value content (40-69): {stats['medium_value_count']}")
    print(f"Low-value content (30-39): {stats['low_value_count']}")
    print(f"Irrelevant content (<30): {stats['irrelevant_count']}")
    print()
    
    print("Score Distribution:")
    for score_range, count in sorted(stats["score_distribution"].items()):
        print(f"  {score_range}: {count} items")
    print()
    
    print("Content Type Distribution:")
    for content_type, count in stats["content_type_distribution"].items():
        print(f"  {content_type}: {count} items")
    print()
    
    print("Priority Level Distribution:")
    for priority, count in stats["priority_level_distribution"].items():
        print(f"  {priority}: {count} items")
    print()
    
    # Show high-value content examples
    high_value_content = scored_results.get("high_value_content", [])
    if high_value_content:
        print("=== High-Value Content Examples ===")
        for i, item in enumerate(high_value_content[:3], 1):
            scoring = item["relevance_scoring"]
            if item["content_type"] == "post":
                title = item["original_data"]["post"]["title"]
            else:
                title = f"Comment on: {item.get('parent_post_title', 'Unknown post')}"
            
            print(f"{i}. {title}")
            print(f"   Score: {scoring['relevance_score']}/100 | Type: {scoring['content_type']} | Level: {scoring['priority_level']}")
            print(f"   Rationale: {scoring['scoring_rationale']}")
            print()
    
    print("=== Processing Complete ===")
    return scored_results

def main():
    """Main execution function."""
    # Define file paths
    input_file = "data/reddit_content_extracted.json"
    output_file = "data/reddit_scored_content.json"
    
    # Process the content
    results = process_reddit_content(input_file, output_file)
    
    if "error" in results:
        print(f"Processing failed: {results['error']}")
        sys.exit(1)
    else:
        print(f"Successfully processed and saved scored content to {output_file}")

if __name__ == "__main__":
    main()