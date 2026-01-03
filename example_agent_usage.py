#!/usr/bin/env python3
"""
Example Usage Script for Kilo Orchestrator Agent

This script demonstrates various ways to use the Kilo Orchestrator Agent
for finding high-value Reddit posts about AI coding tools.
"""

import json
from datetime import datetime
from kilo_orchestrator_agent import KiloOrchestratorAgent


def example_1_basic_usage():
    """
    Example 1: Basic usage with a single query
    """
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Usage - Single Query")
    print("="*80 + "\n")
    
    # Initialize agent with default settings
    agent = KiloOrchestratorAgent(min_score=70)
    
    # Process a single query
    query = "best AI coding tools"
    results = agent.process_query(query, limit=10)
    
    # Display results
    print(f"\nFound {len(results)} high-value posts for query: '{query}'")
    
    for i, result in enumerate(results[:3], 1):  # Show top 3
        print(f"\n{i}. {result['title']}")
        print(f"   Score: {result['relevance_score']}/100")
        print(f"   Subreddit: {result['subreddit']}")
        print(f"   URL: {result['url']}")
    
    # Save results
    agent.save_results({query: results}, "example_1_results.json")
    agent.print_statistics()


def example_2_multiple_queries():
    """
    Example 2: Processing multiple related queries
    """
    print("\n" + "="*80)
    print("EXAMPLE 2: Multiple Queries")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = KiloOrchestratorAgent(min_score=70, max_results=5)
    
    # Define multiple queries
    queries = [
        "AI code assistant",
        "VS Code AI extensions",
        "JetBrains AI assistant"
    ]
    
    # Process all queries
    all_results = agent.process_multiple_queries(queries, limit=10)
    
    # Display summary
    print("\n" + "="*80)
    print("RESULTS SUMMARY")
    print("="*80)
    
    for query, results in all_results.items():
        print(f"\nQuery: '{query}'")
        print(f"High-value posts found: {len(results)}")
        
        if results:
            top_post = results[0]
            print(f"Top post: {top_post['title'][:60]}...")
            print(f"Score: {top_post['relevance_score']}/100")
    
    # Save results
    agent.save_results(all_results, "example_2_results.json")
    agent.print_statistics()


def example_3_custom_threshold():
    """
    Example 3: Using custom relevance score threshold
    """
    print("\n" + "="*80)
    print("EXAMPLE 3: Custom Threshold - Lower for More Results")
    print("="*80 + "\n")
    
    # Initialize agent with lower threshold
    agent = KiloOrchestratorAgent(min_score=60)  # Lower threshold
    
    # Process query
    query = "AI debugging tools"
    results = agent.process_query(query, limit=10)
    
    # Analyze score distribution
    score_ranges = {
        "90-100": 0,
        "80-89": 0,
        "70-79": 0,
        "60-69": 0
    }
    
    for result in results:
        score = result['relevance_score']
        if score >= 90:
            score_ranges["90-100"] += 1
        elif score >= 80:
            score_ranges["80-89"] += 1
        elif score >= 70:
            score_ranges["70-79"] += 1
        else:
            score_ranges["60-69"] += 1
    
    print(f"\nScore Distribution for '{query}':")
    for range_name, count in score_ranges.items():
        print(f"  {range_name}: {count} posts")
    
    # Save results
    agent.save_results({query: results}, "example_3_results.json")
    agent.print_statistics()


def example_4_filtering_analysis():
    """
    Example 4: Analyzing filtering and scoring details
    """
    print("\n" + "="*80)
    print("EXAMPLE 4: Detailed Filtering Analysis")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = KiloOrchestratorAgent(min_score=75)
    
    # Process query
    query = "AI pair programming"
    results = agent.process_query(query, limit=10)
    
    # Analyze results
    print(f"\nDetailed Analysis for '{query}':")
    print(f"Total high-value posts: {len(results)}")
    
    if results:
        print("\nTop 3 Posts with Scoring Details:")
        
        for i, result in enumerate(results[:3], 1):
            print(f"\n{i}. {result['title'][:60]}...")
            print(f"   Relevance Score: {result['relevance_score']}/100")
            print(f"   Priority Level: {result['scoring_details']['priority_level']}")
            print(f"   Content Type: {result['scoring_details']['content_type']}")
            print(f"   Matched Keywords: {', '.join(result['scoring_details']['matched_keywords'][:2])}")
            print(f"   Rationale: {result['scoring_details']['scoring_rationale'][:100]}...")
    
    # Save results
    agent.save_results({query: results}, "example_4_results.json")
    agent.print_statistics()


def example_5_targeted_research():
    """
    Example 5: Targeted research for specific use case
    """
    print("\n" + "="*80)
    print("EXAMPLE 5: Targeted Research - Kilo Code Engagement")
    print("="*80 + "\n")
    
    # Initialize agent with high threshold for quality
    agent = KiloOrchestratorAgent(min_score=80, max_results=10)
    
    # Queries specifically for Kilo Code engagement
    engagement_queries = [
        "AI coding assistant comparison",
        "best VS Code AI extension",
        "AI code generation tools"
    ]
    
    # Process queries
    all_results = agent.process_multiple_queries(engagement_queries, limit=15)
    
    # Compile engagement opportunities
    engagement_opportunities = []
    
    for query, results in all_results.items():
        for result in results:
            if result['relevance_score'] >= 85:  # Very high value
                engagement_opportunities.append({
                    "query": query,
                    "post": result,
                    "engagement_priority": "HIGH"
                })
            elif result['relevance_score'] >= 80:
                engagement_opportunities.append({
                    "query": query,
                    "post": result,
                    "engagement_priority": "MEDIUM"
                })
    
    # Display engagement opportunities
    print(f"\nEngagement Opportunities Found: {len(engagement_opportunities)}")
    print("\nTop 5 Opportunities:")
    
    for i, opp in enumerate(engagement_opportunities[:5], 1):
        post = opp['post']
        print(f"\n{i}. [{opp['engagement_priority']}] {post['title'][:60]}...")
        print(f"   Score: {post['relevance_score']}/100")
        print(f"   Subreddit: {post['subreddit']}")
        print(f"   URL: {post['url']}")
    
    # Save engagement opportunities
    output = {
        "metadata": {
            "generated_at": datetime.utcnow().isoformat() + 'Z',
            "purpose": "Kilo Code Engagement Opportunities",
            "total_opportunities": len(engagement_opportunities)
        },
        "opportunities": engagement_opportunities
    }
    
    with open("example_5_engagement_opportunities.json", 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print(f"\n[SUCCESS] Engagement opportunities saved to example_5_engagement_opportunities.json")
    agent.print_statistics()


def example_6_batch_processing():
    """
    Example 6: Batch processing with result aggregation
    """
    print("\n" + "="*80)
    print("EXAMPLE 6: Batch Processing with Aggregation")
    print("="*80 + "\n")
    
    # Initialize agent
    agent = KiloOrchestratorAgent(min_score=70)
    
    # Define batch of queries
    batch_queries = [
        "AI code completion",
        "AI code review",
        "AI refactoring tools"
    ]
    
    # Process batch
    batch_results = agent.process_multiple_queries(batch_queries, limit=10)
    
    # Aggregate results
    all_posts = []
    for query, results in batch_results.items():
        for result in results:
            result['source_query'] = query
            all_posts.append(result)
    
    # Sort by relevance score
    all_posts.sort(key=lambda x: x['relevance_score'], reverse=True)
    
    # Display top posts across all queries
    print(f"\nTop 10 Posts Across All Queries:")
    
    for i, post in enumerate(all_posts[:10], 1):
        print(f"\n{i}. [{post['relevance_score']}/100] {post['title'][:60]}...")
        print(f"   Source Query: {post['source_query']}")
        print(f"   Subreddit: {post['subreddit']}")
    
    # Save aggregated results
    output = {
        "metadata": {
            "generated_at": datetime.utcnow().isoformat() + 'Z',
            "total_queries": len(batch_queries),
            "total_posts": len(all_posts)
        },
        "queries": batch_queries,
        "aggregated_results": all_posts
    }
    
    with open("example_6_batch_results.json", 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    
    print(f"\n[SUCCESS] Batch results saved to example_6_batch_results.json")
    agent.print_statistics()


def main():
    """
    Main function to run all examples
    """
    print("\n" + "#"*80)
    print("# KILO ORCHESTRATOR AGENT - EXAMPLE USAGE DEMONSTRATIONS")
    print("#"*80)
    
    examples = [
        ("Basic Usage", example_1_basic_usage),
        ("Multiple Queries", example_2_multiple_queries),
        ("Custom Threshold", example_3_custom_threshold),
        ("Filtering Analysis", example_4_filtering_analysis),
        ("Targeted Research", example_5_targeted_research),
        ("Batch Processing", example_6_batch_processing)
    ]
    
    print("\nAvailable Examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    
    print("\nOptions:")
    print("  - Enter a number (1-6) to run a specific example")
    print("  - Enter 'all' to run all examples")
    print("  - Enter 'quit' to exit")
    
    while True:
        choice = input("\nYour choice: ").strip().lower()
        
        if choice in ['quit', 'exit', 'q']:
            print("\nExiting...")
            break
        
        if choice == 'all':
            for name, func in examples:
                print(f"\n{'#'*80}")
                print(f"# Running: {name}")
                print(f"{'#'*80}")
                try:
                    func()
                except Exception as e:
                    print(f"\n[ERROR] Example failed: {e}")
                
                input("\nPress Enter to continue to next example...")
            break
        
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(examples):
                name, func = examples[idx]
                print(f"\n{'#'*80}")
                print(f"# Running: {name}")
                print(f"{'#'*80}")
                func()
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input. Please enter a number, 'all', or 'quit'.")
        except Exception as e:
            print(f"\n[ERROR] Example failed: {e}")


if __name__ == "__main__":
    # Note: These examples will make real API calls to Google and Reddit
    # Make sure you have internet connection and respect rate limits
    
    print("\n" + "!"*80)
    print("! WARNING: These examples will make real API calls to Google and Reddit")
    print("! Make sure you have:")
    print("!   - Internet connection")
    print("!   - Kilo_knowledge_full.json in the project root")
    print("!   - Time to wait for API responses (each example takes 2-5 minutes)")
    print("!"*80)
    
    proceed = input("\nProceed with examples? (y/n): ").strip().lower()
    
    if proceed == 'y':
        main()
    else:
        print("\nExamples cancelled. You can run individual examples by calling their functions.")
        print("Example: python -c 'from example_agent_usage import example_1_basic_usage; example_1_basic_usage()'")
