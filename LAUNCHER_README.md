# 🚀 Unified Reddit Monitor Launcher

## One Command to Rule Them All

**[`run_reddit_monitor.py`](run_reddit_monitor.py)** - Complete Reddit monitoring workflow in a single command.

## What It Does

Executes the complete workflow automatically:

1. **Stage 1: Reddit Scraping** - Collects posts from targeted subreddits
2. **Stage 2: Relevance Analysis** - Scores posts and generates engagement strategies
3. **Stage 3: Results Display** - Shows opportunities and generates reports

## Quick Start

```bash
# Run the complete workflow
python run_reddit_monitor.py
```

That's it! The launcher handles everything automatically.

## Features

✅ **Automatic Workflow** - Runs all stages in sequence  
✅ **Dependency Checking** - Verifies and installs required packages  
✅ **Progress Tracking** - Real-time status updates with colored output  
✅ **Error Handling** - Graceful failure recovery with detailed error messages  
✅ **Dual Modes** - Interactive (default) or silent background execution  
✅ **Resume Capability** - Can skip stages and use existing data  
✅ **Comprehensive Logging** - Timestamped logs in `logs/` directory  
✅ **Multiple Output Formats** - JSON, text summary, and console display  

## Usage Options

### Default (Interactive Mode)
```bash
python run_reddit_monitor.py
```
- Colored console output
- Real-time progress updates
- Shows top opportunities
- Generates all reports

### Silent Mode (Background)
```bash
python run_reddit_monitor.py --silent
```
- No console output
- Runs in background
- Logs to file only
- Perfect for automation

### Custom Configuration
```bash
python run_reddit_monitor.py --config my_config.json
```

**Config file format**:
```json
{
  "search_queries": [
    "AI coding assistant",
    "VS Code AI extensions"
  ],
  "min_relevance_score": 70,
  "max_posts_per_query": 10,
  "target_subreddits": [
    "programming",
    "vscode",
    "Python"
  ]
}
```

### Custom Output Directory
```bash
python run_reddit_monitor.py --output my_results
```
Saves all results to `my_results/` instead of `results/`

### Skip Scraping (Use Existing Data)
```bash
python run_reddit_monitor.py --skip-scrape
```
- Skips Stage 1
- Uses most recent scraped data
- Faster for re-analysis

### Combined Options
```bash
python run_reddit_monitor.py --silent --config my_config.json --output daily_scan
```

## Output Files

The launcher generates multiple output files:

### Results Directory (`results/` or custom)
- **`opportunities_TIMESTAMP.json`** - Complete opportunities data
- **`summary_TIMESTAMP.txt`** - Human-readable summary report

### Data Directory (`data/`)
- **`scraped_posts_TIMESTAMP.json`** - Raw scraped Reddit data

### Logs Directory (`logs/`)
- **`reddit_monitor_TIMESTAMP.log`** - Detailed execution log

## Example Output

### Console (Interactive Mode)
```
================================================================================
REDDIT MONITOR LAUNCHER
================================================================================
[00:00:01] [INFO] Checking dependencies...
[00:00:02] [INFO] ✓ requests
[00:00:02] [SUCCESS] All dependencies satisfied

================================================================================
STAGE 1: Reddit Scraping
================================================================================
[00:00:03] [INFO] Running Reddit scraper with diagnostic mode...
[00:00:05] [INFO] Query 1/5: AI coding assistant
[00:00:10] [SUCCESS] Found 8 posts for query: AI coding assistant
[00:00:15] [SUCCESS] ✓ Stage 1 complete: 42 posts scraped in 12.3s

================================================================================
STAGE 2: Relevance Analysis
================================================================================
[00:00:16] [INFO] Loading scraped data from data/scraped_posts_20260103_010016.json
[00:00:17] [INFO] Analyzing 42 posts...
[00:00:20] [INFO] Progress: 50.0% (21/42)
[00:00:23] [SUCCESS] ✓ Stage 2 complete: 15 opportunities identified in 7.2s

================================================================================
STAGE 3: Results Display
================================================================================

================================================================================
REDDIT ENGAGEMENT OPPORTUNITIES
================================================================================

#1 | Score: 92/100 | AI_CODING_ASSISTANTS
Title: Best AI coding assistants for VS Code?
Subreddit: r/vscode | Upvotes: 156 | Comments: 67
Strategy: HIGH: Answer question comprehensively and naturally mention Kilo Code
URL: https://reddit.com/r/vscode/comments/abc123/...

#2 | Score: 85/100 | AI_CODING_ASSISTANTS
Title: Looking for AI pair programming tools
Subreddit: r/programming | Upvotes: 89 | Comments: 34
Strategy: HIGH: Answer question comprehensively and naturally mention Kilo Code
URL: https://reddit.com/r/programming/comments/def456/...

================================================================================
WORKFLOW COMPLETE
================================================================================
Total execution time: 25.8s
Posts scraped: 42
Opportunities identified: 15
Average relevance score: 78.3

Results saved to: results/
Log file: logs/reddit_monitor_20260103_010001.log
```

### Summary Report (`results/summary_TIMESTAMP.txt`)
```
================================================================================
REDDIT MONITOR EXECUTION SUMMARY
================================================================================

Execution Date: 2026-01-03 01:00:01
Total Execution Time: 25.8s

STAGE EXECUTION TIMES:
  Reddit Scraping: 12.3s
  Relevance Analysis: 7.2s
  Results Display: 6.3s

STATISTICS:
  Total Posts Scraped: 42
  Opportunities Identified: 15
  Average Relevance Score: 78.3

TOP SUBREDDITS:
  r/vscode: 12 posts
  r/programming: 10 posts
  r/Python: 8 posts
  r/webdev: 7 posts
  r/learnprogramming: 5 posts

TOP OPPORTUNITIES:

1. [92/100] Best AI coding assistants for VS Code?
   Subreddit: r/vscode
   URL: https://reddit.com/r/vscode/comments/abc123/...
   Strategy: HIGH: Answer question comprehensively and naturally mention Kilo Code

2. [85/100] Looking for AI pair programming tools
   Subreddit: r/programming
   URL: https://reddit.com/r/programming/comments/def456/...
   Strategy: HIGH: Answer question comprehensively and naturally mention Kilo Code
```

### JSON Output (`results/opportunities_TIMESTAMP.json`)
```json
{
  "timestamp": "2026-01-03T01:00:25Z",
  "total_opportunities": 15,
  "min_score_threshold": 70,
  "average_score": 78.3,
  "opportunities": [
    {
      "title": "Best AI coding assistants for VS Code?",
      "url": "https://reddit.com/r/vscode/comments/abc123/...",
      "subreddit": "vscode",
      "author": "username123",
      "upvotes": 156,
      "comments": 67,
      "created_utc": 1704240000,
      "relevance_score": 92,
      "priority_level": "ai_coding_assistants",
      "matched_keywords": ["VS Code AI", "AI code assistant"],
      "engagement_strategy": "HIGH: Answer question comprehensively...",
      "talking_points": [
        "Highlight Kilo Code's AI-powered features",
        "Mention seamless VS Code integration",
        "Share specific use case or success story"
      ],
      "risk_assessment": "LOW: Highly relevant, direct engagement recommended"
    }
  ]
}
```

## Workflow Stages

### Stage 1: Reddit Scraping
- Uses diagnostic scraper with multiple fallback strategies
- Searches 5 default queries (customizable)
- Targets relevant programming subreddits
- Implements rate limiting and user agent rotation
- Saves raw data to `data/scraped_posts_TIMESTAMP.json`

### Stage 2: Relevance Analysis
- Loads scraped data
- Scores each post using advanced relevance algorithm
- Filters by minimum score threshold (default: 70)
- Generates engagement strategies
- Creates talking points
- Assesses risk levels
- Saves opportunities to `results/opportunities_TIMESTAMP.json`

### Stage 3: Results Display
- Loads analyzed opportunities
- Displays top 10 in console (interactive mode)
- Generates summary report
- Creates timestamped archives

## Error Handling

The launcher includes comprehensive error handling:

### Dependency Errors
```
[WARNING] Missing packages: requests
Install missing packages? (y/n):
```
Offers to install missing packages automatically

### Stage Failures
```
[ERROR] ✗ Stage 1 failed: Connection timeout
Workflow failed at stage: stage_1_scrape_reddit
```
Shows clear error message and stops workflow

### Missing Data
```
[ERROR] No scraped data found. Run scraping stage first.
```
Provides actionable error messages

## Resume Capability

If a stage fails, you can resume from the next stage:

```bash
# Stage 1 completed, Stage 2 failed
# Resume from Stage 2 using existing scraped data
python run_reddit_monitor.py --skip-scrape
```

## Automation

### Daily Cron Job (Linux/Mac)
```bash
# Add to crontab
0 9 * * * cd /path/to/reddit_scraper && python run_reddit_monitor.py --silent --output daily_results
```

### Windows Task Scheduler
```powershell
# Create scheduled task
schtasks /create /tn "Reddit Monitor" /tr "python C:\path\to\reddit_scraper\run_reddit_monitor.py --silent" /sc daily /st 09:00
```

## Troubleshooting

### No posts found
**Solution**: Check internet connection, try different queries

### Rate limiting errors
**Solution**: Wait 5-10 minutes, reduce `max_posts_per_query` in config

### Import errors
**Solution**: Run with dependency check, install missing packages

### Permission errors
**Solution**: Ensure write permissions for `data/`, `logs/`, `results/` directories

## Advanced Usage

### Custom Search Queries
Create `config.json`:
```json
{
  "search_queries": [
    "AI code completion",
    "VS Code productivity extensions",
    "JetBrains AI plugins",
    "coding assistant comparison",
    "AI debugging tools"
  ],
  "min_relevance_score": 60,
  "max_posts_per_query": 15
}
```

Run with config:
```bash
python run_reddit_monitor.py --config config.json
```

### Integration with Other Tools
```python
# Import and use programmatically
from run_reddit_monitor import RedditMonitorLauncher

launcher = RedditMonitorLauncher(silent=True, output_dir="api_results")
success = launcher.run()

if success:
    # Process results
    with open(launcher.state['opportunities_file']) as f:
        opportunities = json.load(f)
```

## Performance

Typical execution times:
- **Stage 1 (Scraping)**: 10-20 seconds (5 queries, 10 posts each)
- **Stage 2 (Analysis)**: 5-10 seconds (50 posts)
- **Stage 3 (Display)**: 2-5 seconds
- **Total**: 20-35 seconds

## Best Practices

1. **Run daily** to find fresh opportunities
2. **Use custom config** for targeted searches
3. **Review logs** to optimize queries
4. **Archive results** for historical analysis
5. **Adjust min_score** based on your needs (70-80 recommended)

---

**Ready to start?**
```bash
python run_reddit_monitor.py
```
