# Kilo Code Orchestrator Agent

## Overview

The **Kilo Code Orchestrator Agent** is a production-ready, interactive agent that processes search queries and returns high-value Reddit posts in JSON format. It's designed to help identify actionable Reddit content for Kilo Code engagement strategy.

## Features

### Core Capabilities

- ✅ **Interactive CLI Interface** - User-friendly command-line interface for entering queries
- ✅ **Google Search Integration** - Searches Google for Reddit posts using `site:reddit.com` + query
- ✅ **Smart URL Filtering** - Filters ONLY direct post URLs (`/r/.../comments/...`)
- ✅ **Subreddit Filtering** - Excludes off-topic subreddits (memes, jokes, etc.)
- ✅ **Content Extraction** - Fetches post JSON content from Reddit API
- ✅ **Relevance Scoring** - Scores posts using `Kilo_knowledge_full.json`
- ✅ **High-Value Filtering** - Returns ONLY posts with relevance score ≥70 (or custom threshold)
- ✅ **JSON Output** - Clean, structured JSON format for easy integration
- ✅ **Rate Limiting** - Built-in delays to avoid API rate limits
- ✅ **Error Handling** - Comprehensive error handling and logging
- ✅ **Statistics Tracking** - Detailed statistics on processing results

### Integration

The agent integrates seamlessly with existing infrastructure:
- [`scraper/scraper.py`](scraper/scraper.py) - Google search and Reddit scraping
- [`scraper/content_extractor.py`](scraper/content_extractor.py) - Content extraction
- [`scorer/advanced_scorer.py`](scorer/advanced_scorer.py) - Relevance scoring
- [`Kilo_knowledge_full.json`](Kilo_knowledge_full.json) - Knowledge base

## Installation

### Prerequisites

```bash
# Python 3.7 or higher required
python --version

# Install dependencies
pip install -r requirements.txt
```

### Required Dependencies

```
requests==2.31.0
beautifulsoup4==4.12.2
```

## Usage

### 1. Interactive Mode (Recommended)

Start the agent in interactive mode for a user-friendly experience:

```bash
python kilo_orchestrator_agent.py
```

**Interactive Commands:**
- Enter any search query (e.g., "best AI coding tools")
- Type `stats` to view processing statistics
- Type `help` for more information
- Type `quit` or `exit` to stop

**Example Session:**
```
Enter search query: best AI coding tools
[INFO] Processing query: 'best AI coding tools'
[STEP 1] Searching Google for Reddit posts...
[SUCCESS] Found 15 posts from Google search
[STEP 2] Filtering valid post URLs...
[SUCCESS] Filtered to 12 valid posts
[STEP 3] Extracting comprehensive content...
[SUCCESS] Extracted content from 10 posts
[STEP 4] Scoring relevance using Kilo Knowledge Base...
[SCORE] 85/100 - Best AI coding assistants for VS Code?
[HIGH VALUE] Added to results (score: 85)
...
[SUCCESS] Found 7 high-value posts (score >= 70)

RESULTS FOR: 'best AI coding tools'
1. [85/100] Best AI coding assistants for VS Code?
   Subreddit: r/vscode
   URL: https://reddit.com/r/vscode/comments/...
   Content: Looking for recommendations on AI coding assistants...

Save results to file? (y/n): y
[SUCCESS] Results saved to kilo_results_20260103_001234.json
```

### 2. Single Query Mode

Process a single query from the command line:

```bash
python kilo_orchestrator_agent.py --query "best AI coding tools" --min-score 70
```

**Output:**
```json
{
  "metadata": {
    "generated_at": "2026-01-03T00:12:34Z",
    "agent": "Kilo Orchestrator Agent",
    "min_score_threshold": 70
  },
  "results": {
    "best AI coding tools": [
      {
        "title": "Best AI coding assistants for VS Code?",
        "content": "Looking for recommendations on AI coding assistants that integrate with VS Code. I've heard about Kilo Code...",
        "subreddit": "r/vscode",
        "post_type": "post",
        "time_posted": "2026-01-02T15:30:00Z",
        "relevance_score": 85,
        "url": "https://reddit.com/r/vscode/comments/...",
        "scoring_details": {
          "priority_level": "ai_coding_assistants",
          "content_type": "question",
          "matched_keywords": ["VS Code AI", "AI code assistant", "coding productivity"],
          "scoring_rationale": "High-priority: Strong AI coding assistant content; Keywords matched: VS/JetBrains AI: vs code ai, AI Assistant: ai code assistant; Content type bonus: question"
        }
      }
    ]
  }
}
```

### 3. Multiple Queries Mode

Process multiple queries at once:

```bash
python kilo_orchestrator_agent.py --query "VS Code AI extensions" "JetBrains AI assistant" "AI debugging tools" --output results.json
```

### 4. Custom Settings

Customize the agent behavior:

```bash
# Lower threshold for more results
python kilo_orchestrator_agent.py --query "AI coding tools" --min-score 60

# Limit number of results
python kilo_orchestrator_agent.py --query "AI coding tools" --max-results 10

# Increase posts to scrape per query
python kilo_orchestrator_agent.py --query "AI coding tools" --limit 30

# Custom knowledge base path
python kilo_orchestrator_agent.py --query "AI coding tools" --kb-path /path/to/kb.json
```

## Command-Line Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `--query` | `-q` | Search query or queries | None (interactive mode) |
| `--min-score` | `-s` | Minimum relevance score threshold | 70 |
| `--max-results` | `-m` | Maximum results per query | Unlimited |
| `--output` | `-o` | Output JSON file path | Auto-generated |
| `--kb-path` | - | Path to knowledge base JSON | Auto-detect |
| `--limit` | `-l` | Max posts to scrape per query | 15 |

## Output Format

The agent returns results in a clean JSON format:

```json
{
  "metadata": {
    "generated_at": "2026-01-03T00:12:34Z",
    "agent": "Kilo Orchestrator Agent",
    "min_score_threshold": 70,
    "max_results_per_query": null,
    "knowledge_base": "C:/Users/Desktop/Documents/reddit_scraper/Kilo_knowledge_full.json"
  },
  "statistics": {
    "queries_processed": 1,
    "posts_found": 15,
    "posts_scored": 10,
    "high_value_posts": 7,
    "filtered_posts": 3
  },
  "results": {
    "query_name": [
      {
        "title": "Post title",
        "content": "Content truncated to 200 chars...",
        "subreddit": "r/programming",
        "post_type": "post",
        "time_posted": "2026-01-03T00:00:00Z",
        "relevance_score": 85,
        "url": "https://reddit.com/r/programming/comments/...",
        "scoring_details": {
          "priority_level": "ai_coding_assistants",
          "content_type": "question",
          "matched_keywords": ["AI code assistant", "VS Code AI"],
          "scoring_rationale": "High-priority: Strong AI coding assistant content"
        }
      }
    ]
  }
}
```

## Filtering Criteria

### URL Filtering
- ✅ **Include:** Direct post URLs (`/r/.../comments/...`)
- ❌ **Exclude:** Search URLs (`/search?q=...`)
- ❌ **Exclude:** User profiles (`/user/...`)
- ❌ **Exclude:** Comment threads (extra path segments)

### Subreddit Filtering
- ✅ **Include:** Programming, AI, developer tools subreddits
- ❌ **Exclude:** Memes, jokes, off-topic subreddits
- ❌ **Exclude:** Gaming, sports, politics, news

### Relevance Scoring
- **High Priority (90-100):** Direct Kilo Code mentions
- **High Priority (70-89):** AI coding assistants, VS Code/JetBrains AI
- **Medium Priority (50-69):** General coding assistants
- **Low Priority (30-49):** Programming tools
- **Irrelevant (0-29):** Off-topic content

### Content Focus
- ✅ **Actionable for Kilo Code commenting**
- ✅ **VS Code/JetBrains AI discussions**
- ✅ **Orchestrator/Code Mode workflows**
- ✅ **AI coding assistant comparisons**
- ❌ **General AI discussions unrelated to coding**
- ❌ **Memes, jokes, off-topic content**

## Examples

### Example 1: Finding AI Coding Tools

```bash
python kilo_orchestrator_agent.py --query "best AI coding tools"
```

**Expected Results:**
- Posts asking about AI coding assistants
- Comparisons of AI tools for developers
- Discussions about VS Code AI extensions
- Questions about AI pair programming

### Example 2: VS Code AI Extensions

```bash
python kilo_orchestrator_agent.py --query "VS Code AI extensions" --min-score 75
```

**Expected Results:**
- Posts specifically about VS Code AI extensions
- Recommendations for AI coding tools in VS Code
- Discussions about AI-powered development workflows

### Example 3: Multiple Related Queries

```bash
python kilo_orchestrator_agent.py \
  --query "AI code assistant" "JetBrains AI" "VS Code AI" \
  --min-score 70 \
  --max-results 5 \
  --output ai_tools_results.json
```

**Expected Results:**
- Top 5 high-value posts per query
- Comprehensive coverage of AI coding tools
- Saved to `ai_tools_results.json`

## Architecture

### Component Flow

```
User Query
    ↓
Google Search (site:reddit.com + query)
    ↓
URL Filtering (direct post URLs only)
    ↓
Subreddit Filtering (exclude off-topic)
    ↓
Content Extraction (Reddit JSON API)
    ↓
Relevance Scoring (Kilo Knowledge Base)
    ↓
High-Value Filtering (score >= threshold)
    ↓
JSON Output (sorted by relevance)
```

### Key Components

1. **KiloOrchestratorAgent** - Main agent class
   - Orchestrates the entire pipeline
   - Manages statistics and configuration
   - Handles multiple queries

2. **RedditScraper** - Google search integration
   - Searches Google for Reddit posts
   - Extracts Reddit URLs from results
   - Handles rate limiting

3. **RedditContentExtractor** - Content extraction
   - Fetches post JSON from Reddit API
   - Extracts title, content, metadata
   - Handles errors and retries

4. **AdvancedRelevanceScorer** - Relevance scoring
   - Loads Kilo Knowledge Base
   - Scores content using keywords and context
   - Categorizes by priority level

## Error Handling

The agent includes comprehensive error handling:

- **Network Errors:** Automatic retries with exponential backoff
- **Rate Limiting:** Built-in delays between requests
- **Invalid URLs:** Filtered out before processing
- **Missing Content:** Gracefully skipped with logging
- **API Errors:** Caught and logged with details

## Rate Limiting

To avoid being blocked by Google or Reddit:

- **Between posts:** 2-5 seconds delay
- **Between queries:** 5 seconds delay
- **User-agent rotation:** Every 3-5 requests
- **Exponential backoff:** On rate limit errors

## Statistics

The agent tracks detailed statistics:

```
AGENT STATISTICS
================================================================================
Queries processed:     3
Posts found:           45
Posts scored:          38
High-value posts:      21
Filtered posts:        17
Success rate:          55.3%
================================================================================
```

## Troubleshooting

### Issue: No posts found

**Solution:**
- Try a more specific query
- Check your internet connection
- Verify Google is not blocking requests

### Issue: Low relevance scores

**Solution:**
- Lower the `--min-score` threshold
- Try different search queries
- Check the knowledge base is loaded correctly

### Issue: Rate limiting errors

**Solution:**
- Reduce the `--limit` parameter
- Add longer delays between queries
- Use fewer queries at once

### Issue: Knowledge base not found

**Solution:**
- Verify `Kilo_knowledge_full.json` exists in project root
- Use `--kb-path` to specify custom path
- Check file permissions

## Best Practices

1. **Start with Interactive Mode** - Get familiar with the agent
2. **Use Specific Queries** - More specific = better results
3. **Adjust Thresholds** - Start with 70, adjust based on results
4. **Save Results** - Always save to JSON for later analysis
5. **Monitor Statistics** - Check success rate to optimize queries
6. **Respect Rate Limits** - Don't process too many queries at once
7. **Review Results** - Manually verify high-value posts before engaging

## Integration with Workflow

### Step 1: Find High-Value Posts
```bash
python kilo_orchestrator_agent.py --query "AI coding tools" --output posts.json
```

### Step 2: Review Results
```bash
# Open posts.json and review high-value posts
# Check relevance scores and scoring details
```

### Step 3: Engage on Reddit
```bash
# Use URLs from results to comment on Reddit
# Provide value by mentioning Kilo Code features
# Focus on posts with score >= 80 for best ROI
```

## Future Enhancements

Potential improvements for future versions:

- [ ] Multi-threaded processing for faster results
- [ ] Database storage for historical tracking
- [ ] Web UI for easier interaction
- [ ] Automated commenting suggestions
- [ ] Sentiment analysis integration
- [ ] Duplicate detection across queries
- [ ] Export to CSV/Excel formats
- [ ] Integration with Reddit API for direct posting

## License

This agent is part of the Reddit Scraper project and follows the same license.

## Support

For issues or questions:
1. Check this README first
2. Review the troubleshooting section
3. Check existing code comments
4. Contact the development team

---

**Version:** 1.0.0  
**Last Updated:** 2026-01-03  
**Author:** Kilo Code Team
