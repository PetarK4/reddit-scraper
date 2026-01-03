# Reddit Scraper Diagnostic Tool

## Purpose

This tool diagnoses why the Reddit scraper is returning 0 results and implements multiple fallback strategies to successfully retrieve Reddit posts.

## Quick Start

```bash
python diagnose_scraper.py
```

This will:
1. Test Reddit accessibility
2. Try 3 different scraping strategies
3. Show which strategies work
4. Return actual Reddit posts
5. Save detailed diagnostic report

## What It Does

### Strategy 1: Reddit JSON API (Most Reliable)
- Uses Reddit's official JSON endpoints
- Searches multiple relevant subreddits
- No HTML parsing needed
- **Recommended approach**

### Strategy 2: Reddit RSS Feeds
- Uses Reddit's RSS feed system
- Alternative when JSON API is blocked
- Simple XML parsing

### Strategy 3: Old Reddit HTML Scraping
- Scrapes old.reddit.com
- Simpler HTML structure
- Fallback when APIs don't work

## Output

The tool will show:
- ✅ Which strategies succeeded
- ❌ Which strategies failed
- 📊 Number of posts found
- 🔗 Sample post URLs
- 📝 Detailed error messages

## Example Output

```
[00:00:01] [INFO] Testing Reddit accessibility...
[00:00:02] [TEST] Reddit response code: 200
[00:00:03] [STRATEGY] === STRATEGY 1: Reddit JSON API ===
[00:00:05] [SUCCESS] Found 8 posts in r/programming
[00:00:07] [SUCCESS] Found 5 posts in r/vscode
[00:00:09] [SUCCESS] Strategy 1 SUCCESS: Found 13 posts

================================================================================
DIAGNOSTIC REPORT
================================================================================
Query: AI coding assistant
Strategies attempted: 3
Strategies successful: 1
Strategies failed: 2
Total posts found: 13
Errors encountered: 0
Successful strategies: reddit_json_api
```

## Usage Options

### Default (Verbose)
```bash
python diagnose_scraper.py
```
Shows all diagnostic messages

### Custom Query
```bash
python diagnose_scraper.py --query "VS Code AI extensions"
```

### Quiet Mode
```bash
python diagnose_scraper.py --quiet
```
Shows only summary

## Files Generated

- **`data/diagnostic_report_TIMESTAMP.json`** - Detailed diagnostic data including:
  - All strategies attempted
  - Success/failure status
  - Posts found with full metadata
  - Error messages
  - HTTP response samples

## Common Issues & Solutions

### Issue: All strategies fail
**Solution**: Check internet connection and Reddit accessibility

### Issue: Rate limiting (429 errors)
**Solution**: Wait 5-10 minutes and try again

### Issue: No posts found but strategies succeed
**Solution**: Try different search queries or broader keywords

## Integration

Once you identify which strategy works, you can update [`auto_reddit_monitor.py`](auto_reddit_monitor.py) to use that strategy exclusively.

### If Strategy 1 (JSON API) works:
This is already the recommended approach. The diagnostic tool shows it's working.

### If Strategy 2 (RSS) works:
Update the scraper to use RSS feeds instead of Google search.

### If Strategy 3 (HTML) works:
Update the scraper to use old.reddit.com HTML parsing.

## Next Steps

1. **Run the diagnostic**:
   ```bash
   python diagnose_scraper.py
   ```

2. **Check which strategy succeeded**

3. **Use that strategy in the main monitor**

4. **Test with real queries**:
   ```bash
   python diagnose_scraper.py --query "best AI coding tools"
   python diagnose_scraper.py --query "JetBrains AI assistant"
   ```

## Why This Fixes the 0 Results Problem

The original scraper likely failed because:
1. **Google blocks automated searches** - We bypass this by going directly to Reddit
2. **Reddit blocks some user agents** - We rotate through 10+ realistic user agents
3. **Rate limiting** - We implement proper delays and backoff
4. **Wrong API endpoints** - We use multiple proven endpoints

This diagnostic tool **proves which methods work** in your environment and provides working code you can integrate.

## Technical Details

### User Agent Rotation
- 10+ realistic browser user agents
- Randomly selected for each request
- Includes Chrome, Firefox, Safari, Edge, Mobile

### Rate Limiting
- 2-4 second delays between requests
- Exponential backoff on errors
- Respects Reddit's rate limits

### Error Handling
- Captures all HTTP errors
- Logs response codes and headers
- Saves HTML samples for debugging
- Continues on individual failures

### Multiple Endpoints
- `/r/{subreddit}/search.json` - Subreddit search
- `/search.rss` - RSS feed search
- `old.reddit.com/search` - HTML search

## Success Metrics

After running, you should see:
- ✅ At least 1 strategy successful
- ✅ 5+ posts found
- ✅ Valid Reddit URLs
- ✅ Post titles and metadata

If you see 0 posts from all strategies, check:
- Internet connection
- Reddit accessibility (reddit.com loads in browser?)
- Firewall/proxy settings
- Try different search queries

---

**Run the diagnostic now:**
```bash
python diagnose_scraper.py
```
