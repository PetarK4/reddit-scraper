# Autonomous Reddit Opportunity Finder for Kilo Code

## 🎯 Purpose

This is a **silent, autonomous Reddit monitor** that automatically finds high-value posts and comments where you can promote Kilo Code. No manual queries needed - it runs automatically using predefined search patterns from the knowledge base.

## ⚡ Quick Start

### Single Scan (Recommended for First Use)

```bash
python auto_reddit_monitor.py
```

This will:
- ✅ Silently scan Reddit using 12 predefined search patterns
- ✅ Filter for high-value opportunities (score ≥70)
- ✅ Remove duplicates automatically
- ✅ Save results to `data/opportunities_TIMESTAMP.json`
- ✅ Output clean JSON with actionable opportunities

### Continuous Monitoring

```bash
python auto_reddit_monitor.py --continuous --interval 60
```

Runs every 60 minutes, continuously finding new opportunities.

## 📊 Output Format

Results are saved as clean JSON:

```json
{
  "scan_timestamp": "2026-01-03T00:00:00Z",
  "total_opportunities": 3,
  "min_score_threshold": 70,
  "opportunities": [
    {
      "title": "Best AI coding assistants for VS Code?",
      "content": "Looking for recommendations...",
      "subreddit": "r/vscode",
      "url": "https://reddit.com/r/vscode/comments/...",
      "relevance_score": 85,
      "time_posted": "2026-01-02T15:30:00Z",
      "upvotes": 156,
      "comments": 67,
      "priority_level": "ai_coding_assistants",
      "matched_keywords": ["VS Code AI", "AI code assistant"],
      "engagement_strategy": "HIGH: Answer question and naturally mention Kilo Code as solution"
    }
  ]
}
```

## 🎮 Usage Options

### Option 1: Silent Single Scan (Default)
```bash
python auto_reddit_monitor.py
```
- Runs once
- Minimal output
- Saves JSON results

### Option 2: Verbose Single Scan
```bash
python auto_reddit_monitor.py --verbose
```
- Shows progress messages
- Displays found opportunities count

### Option 3: Continuous Monitoring
```bash
python auto_reddit_monitor.py --continuous --interval 60
```
- Scans every 60 minutes
- Runs indefinitely until Ctrl+C
- Tracks processed URLs to avoid duplicates

### Option 4: Lower Threshold (More Opportunities)
```bash
python auto_reddit_monitor.py --min-score 60
```
- Includes medium-value opportunities (score 60-69)
- More results, slightly lower relevance

### Option 5: Custom Output File
```bash
python auto_reddit_monitor.py --output my_opportunities.json
```
- Saves to specific file instead of auto-generated name

## 🔍 What It Searches For

The monitor automatically searches for:

1. **AI coding assistant** - General AI coding tool discussions
2. **AI code completion** - Code completion tool questions
3. **VS Code AI extensions** - VS Code AI extension recommendations
4. **JetBrains AI assistant** - JetBrains AI tool discussions
5. **best AI coding tools** - Tool comparison threads
6. **AI pair programming** - Pair programming discussions
7. **code assistant comparison** - Direct comparison posts
8. **AI debugging tools** - Debugging tool questions
9. **coding productivity tools** - Productivity tool recommendations
10. **AI code generation** - Code generation discussions
11. **VS Code productivity** - VS Code productivity questions
12. **JetBrains plugins AI** - JetBrains plugin recommendations

## 📋 Engagement Strategies

Each opportunity includes a recommended engagement strategy:

- **IMMEDIATE**: Direct Kilo Code mentions - respond with appreciation
- **HIGH**: Questions or comparisons - answer and mention Kilo Code naturally
- **MEDIUM**: Tutorials or discussions - suggest Kilo Code as complementary tool

## 🔄 Duplicate Prevention

The system automatically:
- Tracks all processed URLs in `data/processed_urls.json`
- Skips previously seen posts
- Only shows new opportunities on each scan

## 📁 Output Files

- **`data/opportunities_TIMESTAMP.json`** - Scan results with timestamp
- **`data/processed_urls.json`** - History of processed URLs (auto-managed)

## 🎯 Filtering

The monitor automatically filters:
- ✅ Only direct post URLs (`/r/.../comments/...`)
- ✅ Only relevant subreddits (programming, tech, AI, developer tools)
- ✅ Only high-value content (score ≥70 by default)
- ❌ Excludes memes, jokes, off-topic subreddits
- ❌ Excludes search URLs, user profiles
- ❌ Excludes previously processed posts

## 💡 Pro Tips

1. **First Run**: Use default settings to see high-value opportunities
   ```bash
   python auto_reddit_monitor.py
   ```

2. **Need More Results**: Lower the threshold to 60
   ```bash
   python auto_reddit_monitor.py --min-score 60
   ```

3. **Set and Forget**: Run continuous monitoring
   ```bash
   python auto_reddit_monitor.py --continuous --interval 120
   ```
   (Scans every 2 hours)

4. **Quick Check**: View latest results
   ```bash
   python -c "import json; print(json.dumps(json.load(open(max([f for f in __import__('os').listdir('data') if f.startswith('opportunities_')], key=lambda x: x))), indent=2))"
   ```

## 🚀 Integration with Existing System

This monitor integrates seamlessly with:
- ✅ **Comprehensive Knowledge Base**: `Kilo_knowledge_full.json`
- ✅ **Advanced Scorer**: Multi-level relevance scoring
- ✅ **Content Extractor**: Reddit JSON API extraction
- ✅ **Scraper**: Google search + Reddit scraping
- ✅ **Deduplication**: Automatic duplicate prevention

## 📊 Example Workflow

1. **Morning**: Run scan to find overnight opportunities
   ```bash
   python auto_reddit_monitor.py
   ```

2. **Review**: Check the JSON output for high-value posts
   ```bash
   type data\opportunities_*.json
   ```

3. **Engage**: Visit the URLs and post your Kilo Code comments

4. **Continuous**: Set up monitoring for the day
   ```bash
   python auto_reddit_monitor.py --continuous --interval 60
   ```

## 🎯 Success Metrics

The system tracks:
- Total opportunities found
- Relevance scores (70-100)
- Engagement potential (upvotes, comments)
- Priority levels (direct mentions, AI coding, general)
- Matched keywords from knowledge base

## 🔧 Troubleshooting

**No opportunities found?**
- Lower the threshold: `--min-score 60`
- Check `data/processed_urls.json` - may have already processed recent posts
- Delete `data/processed_urls.json` to rescan all posts (not recommended)

**Too many results?**
- Increase threshold: `--min-score 80`
- Focus on specific patterns by editing `_load_search_patterns()` in the code

**Rate limiting errors?**
- The system includes automatic 2-second delays
- Increase interval in continuous mode: `--interval 120`

## 📝 Notes

- **Silent by default**: Minimal terminal output for clean operation
- **Automatic deduplication**: Never shows the same post twice
- **Knowledge base driven**: Search patterns derived from `Kilo_knowledge_full.json`
- **Production ready**: Handles errors gracefully, continues on failures
- **Clean JSON output**: Easy to parse and integrate with other tools

---

**Ready to find Kilo Code opportunities? Run:**
```bash
python auto_reddit_monitor.py
```
