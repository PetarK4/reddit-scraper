#!/usr/bin/env python3
"""
Subtask 5: Generate Actionable Insights for Kilo Code Reddit Engagement
Processes final deduplicated Reddit content and creates actionable presentation formats
"""

import json
import os
from datetime import datetime, timezone
from typing import Dict, List, Any, Tuple
from urllib.parse import urlparse

def load_dataset(file_path: str) -> Dict[str, Any]:
    """Load the final deduplicated dataset"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def calculate_relative_time(created_date: str) -> str:
    """Calculate relative time from now"""
    try:
        created = datetime.fromisoformat(created_date.replace('Z', '+00:00'))
        now = datetime.now(timezone.utc)
        diff = now - created
        
        if diff.days > 365:
            years = diff.days // 365
            return f"{years} year{'s' if years > 1 else ''} ago"
        elif diff.days > 30:
            months = diff.days // 30
            return f"{months} month{'s' if months > 1 else ''} ago"
        elif diff.days > 0:
            return f"{diff.days} day{'s' if diff.days > 1 else ''} ago"
        elif diff.seconds > 3600:
            hours = diff.seconds // 3600
            return f"{hours} hour{'s' if hours > 1 else ''} ago"
        elif diff.seconds > 60:
            minutes = diff.seconds // 60
            return f"{minutes} minute{'s' if minutes > 1 else ''} ago"
        else:
            return "Just now"
    except:
        return "Unknown"

def extract_kilo_mentions(title: str, content: str) -> List[str]:
    """Extract key Kilo Code mentions and keywords"""
    mentions = []
    text = f"{title} {content}".lower()
    
    # Direct mentions
    if "kilo code" in text:
        mentions.append("Direct Kilo Code mention")
    
    # Related terms
    keywords = {
        "ai coding assistant": ["ai coding assistant", "ai code assistant"],
        "ai pair programming": ["ai pair programming", "pair programming"],
        "vs code integration": ["vs code", "vscode", "visual studio code"],
        "code completion": ["code completion", "autocomplete"],
        "debug mode": ["debug mode", "debugging"],
        "orchestrator mode": ["orchestrator mode", "orchestrator"],
        "context awareness": ["context awareness", "context understanding"],
        "free alternative": ["free", "alternative to"]
    }
    
    for category, terms in keywords.items():
        if any(term in text for term in terms):
            mentions.append(category.replace("_", " ").title())
    
    return mentions

def analyze_engagement_potential(item: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze engagement potential for an item"""
    score = item.get('score', 0)
    num_comments = 0
    
    # Extract comment count if available
    if item.get('original_data') and item['original_data'].get('post', {}).get('num_comments'):
        num_comments = item['original_data']['post']['num_comments']
    elif item.get('original_data') and item['original_data'].get('statistics', {}).get('post_num_comments'):
        num_comments = item['original_data']['statistics']['post_num_comments']
    
    # Calculate engagement metrics
    upvote_ratio = 0
    if item.get('original_data') and item['original_data'].get('post', {}).get('upvote_ratio'):
        upvote_ratio = item['original_data']['post']['upvote_ratio']
    
    # Engagement potential scoring
    engagement_score = min(1.0, (score / 500) * 0.4 + (num_comments / 100) * 0.3 + upvote_ratio * 0.3)
    
    return {
        "upvotes": score,
        "comments": num_comments,
        "upvote_ratio": upvote_ratio,
        "engagement_score": engagement_score,
        "engagement_level": "High" if engagement_score > 0.7 else "Medium" if engagement_score > 0.4 else "Low"
    }

def generate_scoring_rationale(item: Dict[str, Any]) -> str:
    """Generate scoring rationale based on content analysis"""
    title = item.get('title', '')
    content = item.get('content', '')
    
    rationale = []
    
    # Check for direct mentions
    if "kilo code" in f"{title} {content}".lower():
        rationale.append("Direct Kilo Code mention")
    
    # Check relevance score if available
    relevance = item.get('relevance_score')
    if relevance is not None:
        if relevance >= 90:
            rationale.append("High relevance score (90+)")
        elif relevance >= 70:
            rationale.append("Good relevance score (70-89)")
        elif relevance >= 50:
            rationale.append("Moderate relevance score (50-69)")
    
    # Check priority level
    priority = item.get('priority_level')
    if priority:
        rationale.append(f"Priority: {priority.replace('_', ' ')}")
    
    # Check subreddit relevance
    subreddit = item.get('subreddit', '').lower()
    relevant_subreddits = ['programming', 'vscode', 'coding', 'webdev', 'python', 'artificial']
    if any(sub in subreddit for sub in relevant_subreddits):
        rationale.append("Relevant programming subreddit")
    
    return "; ".join(rationale) if rationale else "Standard engagement opportunity"

def categorize_content(items: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """Categorize content by relevance score"""
    categories = {
        "high_value": [],  # ≥70
        "medium_value": [],  # 50-69
        "low_value": [],  # <50
        "unscored": []  # No relevance score
    }
    
    for item in items:
        relevance_score = item.get('relevance_score')
        
        if relevance_score is None:
            categories["unscored"].append(item)
        elif relevance_score >= 70:
            categories["high_value"].append(item)
        elif relevance_score >= 50:
            categories["medium_value"].append(item)
        else:
            categories["low_value"].append(item)
    
    # Sort each category by relevance score (descending) then by reddit score
    for category in categories:
        categories[category].sort(key=lambda x: (
            x.get('relevance_score', 0),
            x.get('score', 0)
        ), reverse=True)
    
    return categories

def create_presentation_table(items: List[Dict[str, Any]], title: str) -> str:
    """Create a markdown table for presentation"""
    if not items:
        return f"## {title}\n\nNo items in this category.\n"
    
    table_rows = []
    
    for i, item in enumerate(items, 1):
        # Basic info
        title_text = item.get('title', 'No title')[:60] + "..." if len(item.get('title', '')) > 60 else item.get('title', 'No title')
        content_text = item.get('content', 'No content')[:200] + "..." if len(item.get('content', '')) > 200 else item.get('content', 'No content')
        subreddit = item.get('subreddit', 'Unknown')
        content_type = item.get('content_type', 'post')
        created_date = item.get('created_date', 'Unknown')
        relative_time = calculate_relative_time(created_date) if created_date != 'Unknown' else 'Unknown'
        relevance_score = item.get('relevance_score', 'N/A')
        url = item.get('url', '#')
        
        # Engagement analysis
        engagement = analyze_engagement_potential(item)
        scoring_rationale = generate_scoring_rationale(item)
        
        # Extract key mentions
        kilo_mentions = extract_kilo_mentions(item.get('title', ''), item.get('content', ''))
        mentions_text = ", ".join(kilo_mentions[:3]) if kilo_mentions else "None detected"
        
        table_rows.append(f"| **{i}** | {title_text} | {content_text} | r/{subreddit} | {content_type} | {relative_time} | {relevance_score} | [{url}]({url}) | {scoring_rationale} | {engagement['upvotes']} ↑, {engagement['comments']} 💬 |")
    
    table_header = """| # | Title | Content | Subreddit | Type | Time Posted | Relevance | URL | Scoring Rationale | Engagement |
|---|-------|---------|-----------|------|-------------|-----------|-----|-------------------|------------|"""
    
    return f"""## {title}

{table_header}
{chr(10).join(table_rows)}

**Total Items**: {len(items)}
"""

def generate_summary_statistics(dataset: Dict[str, Any], categories: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """Generate comprehensive summary statistics"""
    all_items = dataset.get('unique_content', [])
    merge_info = dataset.get('merge_info', {})
    merge_stats = dataset.get('merge_statistics', {})
    
    # Basic stats
    stats = {
        "dataset_overview": {
            "total_items": len(all_items),
            "data_sources": merge_stats.get('total_items_before', 0),
            "unique_items": merge_stats.get('total_items_after', 0),
            "duplicates_removed": merge_stats.get('total_duplicates_removed', 0),
            "merge_date": merge_info.get('merge_date', 'Unknown')
        },
        "relevance_distribution": {
            "high_value_count": len(categories["high_value"]),
            "medium_value_count": len(categories["medium_value"]),
            "low_value_count": len(categories["low_value"]),
            "unscored_count": len(categories["unscored"])
        },
        "subreddit_analysis": {},
        "engagement_analysis": {
            "high_engagement": 0,
            "medium_engagement": 0,
            "low_engagement": 0,
            "avg_engagement_score": 0
        },
        "content_themes": {},
        "immediate_opportunities": [],
        "strategic_opportunities": []
    }
    
    # Subreddit analysis
    subreddit_counts = {}
    for item in all_items:
        subreddit = item.get('subreddit', 'Unknown')
        subreddit_counts[subreddit] = subreddit_counts.get(subreddit, 0) + 1
    stats["subreddit_analysis"] = dict(sorted(subreddit_counts.items(), key=lambda x: x[1], reverse=True))
    
    # Engagement analysis
    engagement_scores = []
    for item in all_items:
        engagement = analyze_engagement_potential(item)
        engagement_scores.append(engagement['engagement_score'])
        
        if engagement['engagement_level'] == 'High':
            stats["engagement_analysis"]["high_engagement"] += 1
        elif engagement['engagement_level'] == 'Medium':
            stats["engagement_analysis"]["medium_engagement"] += 1
        else:
            stats["engagement_analysis"]["low_engagement"] += 1
    
    if engagement_scores:
        stats["engagement_analysis"]["avg_engagement_score"] = sum(engagement_scores) / len(engagement_scores)
    
    # Identify immediate opportunities (high relevance + high engagement)
    for item in categories["high_value"]:
        engagement = analyze_engagement_potential(item)
        if engagement['engagement_level'] in ['High', 'Medium']:
            stats["immediate_opportunities"].append({
                "title": item.get('title', 'No title'),
                "url": item.get('url', '#'),
                "engagement": engagement['engagement_level'],
                "relevance": item.get('relevance_score', 'N/A')
            })
    
    # Identify strategic opportunities (medium relevance + good engagement)
    for item in categories["medium_value"]:
        engagement = analyze_engagement_potential(item)
        if engagement['engagement_level'] in ['High', 'Medium']:
            stats["strategic_opportunities"].append({
                "title": item.get('title', 'No title'),
                "url": item.get('url', '#'),
                "engagement": engagement['engagement_level'],
                "relevance": item.get('relevance_score', 'N/A')
            })
    
    return stats

def generate_strategic_recommendations(categories: Dict[str, List[Dict[str, Any]]], stats: Dict[str, Any]) -> str:
    """Generate strategic engagement recommendations"""
    recommendations = []
    
    # High-value recommendations
    if categories["high_value"]:
        recommendations.append("### IMMEDIATE ACTION ITEMS (High Priority)")
        recommendations.append("**Engagement Strategy**: Direct, appreciative responses")
        recommendations.append("**Tone**: Confident but humble, focus on value addition")
        recommendations.append("")
        
        for item in categories["high_value"]:
            title = item.get('title', 'No title')
            url = item.get('url', '#')
            subreddit = item.get('subreddit', 'Unknown')
            engagement = analyze_engagement_potential(item)
            
            recommendations.append(f"- **{title}**")
            recommendations.append(f"  - URL: {url}")
            recommendations.append(f"  - Community: r/{subreddit}")
            recommendations.append(f"  - Engagement Level: {engagement['engagement_level']} ({engagement['upvotes']} upvotes, {engagement['comments']} comments)")
            recommendations.append(f"  - Strategy: Respond positively, offer additional insights, invite further discussion")
            recommendations.append("")
    
    # Medium-value recommendations
    if categories["medium_value"]:
        recommendations.append("### STRATEGIC OPPORTUNITIES (Medium Priority)")
        recommendations.append("**Engagement Strategy**: Informative, helpful contributions")
        recommendations.append("**Tone**: Educational, positioning Kilo Code as solution")
        recommendations.append("")
        
        for item in categories["medium_value"]:
            title = item.get('title', 'No title')
            url = item.get('url', '#')
            subreddit = item.get('subreddit', 'Unknown')
            engagement = analyze_engagement_potential(item)
            
            recommendations.append(f"- **{title}**")
            recommendations.append(f"  - URL: {url}")
            recommendations.append(f"  - Community: r/{subreddit}")
            recommendations.append(f"  - Strategy: Provide valuable information, naturally mention Kilo Code benefits")
            recommendations.append("")
    
    # Content themes analysis
    recommendations.append("### CONTENT THEMES & PATTERNS")
    recommendations.append("**High-Value Themes**:")
    for item in categories["high_value"]:
        mentions = extract_kilo_mentions(item.get('title', ''), item.get('content', ''))
        if mentions:
            recommendations.append(f"- {', '.join(mentions[:2])}")
    
    recommendations.append("")
    recommendations.append("**Most Active Subreddits**:")
    for subreddit, count in list(stats["subreddit_analysis"].items())[:5]:
        recommendations.append(f"- r/{subreddit}: {count} posts")
    
    recommendations.append("")
    recommendations.append("### TIMING RECOMMENDATIONS")
    recommendations.append("- **Peak Engagement Times**: Weekdays 9 AM - 5 PM (developer active hours)")
    recommendations.append("- **Response Speed**: Engage within 2-4 hours for maximum visibility")
    recommendations.append("- **Follow-up**: Check high-engagement posts 24 hours later for additional opportunities")
    
    recommendations.append("")
    recommendations.append("### COMMUNITY-SPECIFIC APPROACHES")
    recommendations.append("- **r/Programming**: Technical depth, feature comparisons")
    recommendations.append("- **r/vscode**: Extension benefits, integration ease")
    recommendations.append("- **r/webdev**: Practical use cases, workflow improvements")
    recommendations.append("- **r/Python**: Code quality, debugging features")
    
    return "\n".join(recommendations)

def main():
    """Main execution function"""
    print(">>> Starting Subtask 5: Actionable Insights Generation")
    
    # Load dataset
    dataset_path = "data/reddit_final_unique_content.json"
    print(f"[DATA] Loading dataset from {dataset_path}")
    
    try:
        dataset = load_dataset(dataset_path)
        print(f"[OK] Loaded {len(dataset.get('unique_content', []))} unique items")
    except Exception as e:
        print(f"[ERROR] Error loading dataset: {e}")
        return
    
    # Categorize content
    print("[ANALYZE] Categorizing content by relevance score...")
    categories = categorize_content(dataset.get('unique_content', []))
    
    print(f"[STATS] High-value items (>=70): {len(categories['high_value'])}")
    print(f"[STATS] Medium-value items (50-69): {len(categories['medium_value'])}")
    print(f"[STATS] Low-value items (<50): {len(categories['low_value'])}")
    print(f"[STATS] Unscored items: {len(categories['unscored'])}")
    
    # Generate summary statistics
    print("[STATS] Generating summary statistics...")
    stats = generate_summary_statistics(dataset, categories)
    
    # Create presentation tables
    print("[TABLES] Creating presentation tables...")
    
    high_value_table = create_presentation_table(categories["high_value"], "HIGH-VALUE OPPORTUNITIES (Relevance Score ≥70)")
    medium_value_table = create_presentation_table(categories["medium_value"], "MEDIUM-VALUE OPPORTUNITIES (Relevance Score 50-69)")
    low_value_table = create_presentation_table(categories["low_value"], "LOW-VALUE CONTENT (Relevance Score <50)")
    unscored_table = create_presentation_table(categories["unscored"], "UNSCORED CONTENT (Needs Manual Review)")
    
    # Generate strategic recommendations
    print("[STRATEGY] Generating strategic recommendations...")
    recommendations = generate_strategic_recommendations(categories, stats)
    
    # Create markdown report
    print("[MARKDOWN] Creating markdown report...")
    markdown_report = f"""# Kilo Code Reddit Engagement - Actionable Insights Report

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}  
**Dataset**: {dataset.get('merge_info', {}).get('merge_date', 'Unknown')}  
**Total Unique Items**: {len(dataset.get('unique_content', []))}

## Executive Summary

This report provides actionable insights for Kilo Code community engagement on Reddit. Based on analysis of {len(dataset.get('unique_content', []))} unique Reddit posts, we have identified **{len(categories['high_value'])} high-priority** and **{len(categories['medium_value'])} medium-priority** opportunities for engagement.

### Key Metrics
- **Total Items Analyzed**: {stats['dataset_overview']['total_items']}
- **Duplicates Removed**: {stats['dataset_overview']['duplicates_removed']}
- **High-Value Opportunities**: {stats['relevance_distribution']['high_value_count']}
- **Medium-Value Opportunities**: {stats['relevance_distribution']['medium_value_count']}
- **Average Engagement Score**: {stats['engagement_analysis']['avg_engagement_score']:.2f}

---

{high_value_table}

---

{medium_value_table}

---

{low_value_table}

---

{unscored_table}

---

## Strategic Recommendations

{recommendations}

---

## Content Distribution Analysis

### Subreddit Activity
"""
    
    for subreddit, count in stats["subreddit_analysis"].items():
        markdown_report += f"- **r/{subreddit}**: {count} posts\n"
    
    markdown_report += f"""
### Engagement Distribution
- **High Engagement**: {stats['engagement_analysis']['high_engagement']} items
- **Medium Engagement**: {stats['engagement_analysis']['medium_engagement']} items  
- **Low Engagement**: {stats['engagement_analysis']['low_engagement']} items

---

## Next Steps

1. **Immediate Actions**: Focus on high-value opportunities with high engagement
2. **Strategic Planning**: Develop content for medium-value opportunities
3. **Community Monitoring**: Set up alerts for new relevant posts
4. **Performance Tracking**: Monitor engagement metrics for optimization

---
*Report generated by Kilo Code Reddit Analysis System - Subtask 5*
"""
    
    # Save markdown report
    markdown_path = "data/kilo_code_actionable_insights.md"
    with open(markdown_path, 'w', encoding='utf-8') as f:
        f.write(markdown_report)
    print(f"[OK] Saved markdown report: {markdown_path}")
    
    # Create structured JSON presentation
    print("[JSON] Creating structured JSON presentation...")
    
    json_presentation = {
        "metadata": {
            "report_title": "Kilo Code Reddit Engagement - Actionable Insights",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "dataset_source": dataset_path,
            "total_items": len(dataset.get('unique_content', [])),
            "analysis_version": "1.0.0"
        },
        "summary_statistics": stats,
        "categorized_content": {
            "high_value": [
                {
                    "title": item.get('title', ''),
                    "content": item.get('content', ''),
                    "subreddit": item.get('subreddit', ''),
                    "content_type": item.get('content_type', ''),
                    "created_date": item.get('created_date', ''),
                    "relative_time": calculate_relative_time(item.get('created_date', '')),
                    "relevance_score": item.get('relevance_score'),
                    "url": item.get('url', ''),
                    "engagement_analysis": analyze_engagement_potential(item),
                    "scoring_rationale": generate_scoring_rationale(item),
                    "key_mentions": extract_kilo_mentions(item.get('title', ''), item.get('content', ''))
                }
                for item in categories["high_value"]
            ],
            "medium_value": [
                {
                    "title": item.get('title', ''),
                    "content": item.get('content', ''),
                    "subreddit": item.get('subreddit', ''),
                    "content_type": item.get('content_type', ''),
                    "created_date": item.get('created_date', ''),
                    "relative_time": calculate_relative_time(item.get('created_date', '')),
                    "relevance_score": item.get('relevance_score'),
                    "url": item.get('url', ''),
                    "engagement_analysis": analyze_engagement_potential(item),
                    "scoring_rationale": generate_scoring_rationale(item),
                    "key_mentions": extract_kilo_mentions(item.get('title', ''), item.get('content', ''))
                }
                for item in categories["medium_value"]
            ],
            "low_value": [
                {
                    "title": item.get('title', ''),
                    "content": item.get('content', ''),
                    "subreddit": item.get('subreddit', ''),
                    "content_type": item.get('content_type', ''),
                    "created_date": item.get('created_date', ''),
                    "relative_time": calculate_relative_time(item.get('created_date', '')),
                    "relevance_score": item.get('relevance_score'),
                    "url": item.get('url', ''),
                    "engagement_analysis": analyze_engagement_potential(item)
                }
                for item in categories["low_value"]
            ],
            "unscored": [
                {
                    "title": item.get('title', ''),
                    "content": item.get('content', ''),
                    "subreddit": item.get('subreddit', ''),
                    "content_type": item.get('content_type', ''),
                    "created_date": item.get('created_date', ''),
                    "relative_time": calculate_relative_time(item.get('created_date', '')),
                    "relevance_score": item.get('relevance_score'),
                    "url": item.get('url', ''),
                    "engagement_analysis": analyze_engagement_potential(item)
                }
                for item in categories["unscored"]
            ]
        },
        "strategic_recommendations": {
            "immediate_actions": [
                {
                    "title": item.get('title', ''),
                    "url": item.get('url', ''),
                    "priority": "HIGH",
                    "engagement_strategy": "Direct, appreciative response",
                    "recommended_approach": "Respond positively, offer additional insights"
                }
                for item in categories["high_value"]
            ],
            "strategic_opportunities": [
                {
                    "title": item.get('title', ''),
                    "url": item.get('url', ''),
                    "priority": "MEDIUM",
                    "engagement_strategy": "Informative, helpful contribution",
                    "recommended_approach": "Provide valuable information, naturally mention benefits"
                }
                for item in categories["medium_value"]
            ]
        }
    }
    
    # Save JSON presentation
    json_path = "data/kilo_code_actionable_insights.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_presentation, f, indent=2, ensure_ascii=False)
    print(f"[OK] Saved JSON presentation: {json_path}")
    
    # Create quick reference text summary
    print("[SUMMARY] Creating quick reference summary...")
    
    action_items = []
    action_items.append("KILO CODE REDDIT ENGAGEMENT - QUICK REFERENCE")
    action_items.append("=" * 50)
    action_items.append("")
    action_items.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    action_items.append(f"Total Items: {len(dataset.get('unique_content', []))}")
    action_items.append("")
    
    if categories["high_value"]:
        action_items.append("🔥 IMMEDIATE ACTION ITEMS (High Priority)")
        action_items.append("-" * 40)
        for i, item in enumerate(categories["high_value"], 1):
            title = item.get('title', 'No title')[:60] + "..." if len(item.get('title', '')) > 60 else item.get('title', 'No title')
            url = item.get('url', '#')
            subreddit = item.get('subreddit', 'Unknown')
            engagement = analyze_engagement_potential(item)
            action_items.append(f"{i}. {title}")
            action_items.append(f"   URL: {url}")
            action_items.append(f"   Community: r/{subreddit}")
            action_items.append(f"   Engagement: {engagement['upvotes']} upvotes, {engagement['comments']} comments")
            action_items.append(f"   Strategy: Direct, appreciative response")
            action_items.append("")
    
    if categories["medium_value"]:
        action_items.append("📈 STRATEGIC OPPORTUNITIES (Medium Priority)")
        action_items.append("-" * 45)
        for i, item in enumerate(categories["medium_value"], 1):
            title = item.get('title', 'No title')[:60] + "..." if len(item.get('title', '')) > 60 else item.get('title', 'No title')
            url = item.get('url', '#')
            subreddit = item.get('subreddit', 'Unknown')
            action_items.append(f"{i}. {title}")
            action_items.append(f"   URL: {url}")
            action_items.append(f"   Community: r/{subreddit}")
            action_items.append(f"   Strategy: Informative contribution, natural mention")
            action_items.append("")
    
    action_items.append("📊 SUBREDDIT PRIORITIES")
    action_items.append("-" * 25)
    for subreddit, count in list(stats["subreddit_analysis"].items())[:5]:
        action_items.append(f"r/{subreddit}: {count} posts")
    
    action_items.append("")
    action_items.append("⏰ TIMING RECOMMENDATIONS")
    action_items.append("-" * 30)
    action_items.append("• Peak hours: Weekdays 9 AM - 5 PM")
    action_items.append("• Response time: Within 2-4 hours")
    action_items.append("• Follow-up: Check after 24 hours")
    
    action_items.append("")
    action_items.append("🎯 ENGAGEMENT APPROACH")
    action_items.append("-" * 25)
    action_items.append("• High-value: Confident, appreciative, value-adding")
    action_items.append("• Medium-value: Educational, helpful, naturally mention benefits")
    action_items.append("• Always: Follow community rules and culture")
    
    txt_path = "data/action_items_summary.txt"
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(action_items))
    print(f"[OK] Saved quick reference: {txt_path}")
    
    print("")
    print("[SUCCESS] Subtask 5 completed successfully!")
    print(f"[ANALYSIS] Complete: {len(categories['high_value'])} high-value, {len(categories['medium_value'])} medium-value opportunities identified")
    print("[FILES] Generated files:")
    print(f"   • {markdown_path}")
    print(f"   • {json_path}")
    print(f"   • {txt_path}")
    print("")
    print(">[READY] Ready for immediate Kilo Code community engagement!")

if __name__ == "__main__":
    main()