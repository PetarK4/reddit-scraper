# 🚀 Kilo Code Reddit Monitor - Quick Start

## What This Does

**Automatically finds Reddit posts where you can promote Kilo Code.**

- ✅ Runs silently in the background
- ✅ Uses AI to find relevant opportunities
- ✅ Scores and ranks by relevance
- ✅ Provides engagement strategies
- ✅ Prevents duplicates automatically
- ✅ Clean JSON output

## 3-Step Quick Start

### Step 1: Run the Monitor

```bash
python auto_reddit_monitor.py
```

This scans Reddit and saves opportunities to `data/opportunities_TIMESTAMP.json`

### Step 2: View the Results

```bash
python view_opportunities.py
```

This displays opportunities in clean, readable format with:
- Title and content
- Relevance score
- Engagement strategy
- Direct link to post

### Step 3: Engage

Visit the URLs and post your Kilo Code comments!

## 📊 Example Output

```
================================================================================
#1 | Score: 85/100 | AI_CODING_ASSISTANTS
================================================================================

📌 TITLE:
   Best AI coding assistants for VS Code?

📍 LOCATION:
   Subreddit: r/vscode
   Posted: 2 hours ago
   Engagement: 156 upvotes, 67 comments

📝 CONTENT:
   Looking for recommendations on AI coding assistants that integrate well 
   with VS Code. I've tried GitHub Copilot but wondering what else is out there...

🎯 MATCHED KEYWORDS:
   • VS Code AI
   • AI code assistant
   • coding assistant

💡 ENGAGEMENT STRATEGY:
   HIGH: Answer question and naturally mention Kilo Code as solution

🔗 URL:
   https://reddit.com/r/vscode/comments/abc123/...
```

## 🎮 Usage Modes

### Mode 1: Single Scan (Default)
```bash
python auto_reddit_monitor.py
```
- Runs once
- Finds new opportunities
- Saves to JSON
- Silent operation

### Mode 2: Continuous Monitoring
```bash
python auto_reddit_monitor.py --continuous --interval 60
```
- Scans every 60 minutes
- Runs until you stop it (Ctrl+C)
- Perfect for "set and forget"

### Mode 3: More Opportunities (Lower Threshold)
```bash
python auto_reddit_monitor.py --min-score 60
```
- Includes medium-value posts (score 60-69)
- More results, slightly lower relevance

### Mode 4: View Latest Results
```bash
python view_opportunities.py
```
- Shows latest scan results
- Clean, formatted output
- Includes engagement strategies

### Mode 5: View Summary Only
```bash
python view_opportunities.py --summary-only
```
- Quick overview
- Statistics and metrics
- No detailed listings

### Mode 6: View Top N Results
```bash
python view_opportunities.py --top 5
```
- Shows only top 5 opportunities
- Sorted by relevance score

## 🔍 What It Searches For

The monitor automatically searches 12 patterns:

1. AI coding assistant
2. AI code completion
3. VS Code AI extensions
4. JetBrains AI assistant
5. best AI coding tools
6. AI pair programming
7. code assistant comparison
8. AI debugging tools
9. coding productivity tools
10. AI code generation
11. VS Code productivity
12. JetBrains plugins AI

## 🎯 Scoring System

- **90-100**: Direct Kilo Code mentions (IMMEDIATE action)
- **70-89**: AI coding assistant discussions (HIGH priority)
- **60-69**: General coding tools (MEDIUM priority)
- **Below 60**: Filtered out (not shown)

## 📁 Files Generated

- **`data/opportunities_TIMESTAMP.json`** - Scan results
- **`data/processed_urls.json`** - Duplicate prevention (auto-managed)

## 💡 Pro Workflow

### Morning Routine
```bash
# 1. Run scan
python auto_reddit_monitor.py

# 2. View results
python view_opportunities.py --top 10

# 3. Engage with top opportunities
```

### Set and Forget
```bash
# Run continuous monitoring
python auto_reddit_monitor.py --continuous --interval 120

# Check results anytime
python view_opportunities.py
```

### Quick Check
```bash
# Just see the summary
python view_opportunities.py --summary-only
```

## 🔧 Troubleshooting

**No opportunities found?**
```bash
# Lower the threshold
python auto_reddit_monitor.py --min-score 60
```

**Want to rescan old posts?**
```bash
# Delete history (use with caution)
del data\processed_urls.json

# Then run scan again
python auto_reddit_monitor.py
```

**Too many results?**
```bash
# Increase threshold
python auto_reddit_monitor.py --min-score 80

# Or view only top results
python view_opportunities.py --top 5
```

## 📊 Integration

This system uses:
- ✅ **Comprehensive Knowledge Base**: `Kilo_knowledge_full.json`
- ✅ **Advanced Scorer**: Multi-level relevance algorithm
- ✅ **Reddit JSON API**: Direct content extraction
- ✅ **Google Search**: Reddit post discovery
- ✅ **Automatic Deduplication**: Never see the same post twice

## 🎯 Success Tips

1. **Run regularly**: Daily scans find fresh opportunities
2. **Check scores**: Focus on 80+ for best results
3. **Read strategies**: Each opportunity has engagement guidance
4. **Be natural**: Don't spam - provide value first
5. **Track results**: Monitor which subreddits work best

## 📝 Example Workflow

```bash
# Monday morning
python auto_reddit_monitor.py
python view_opportunities.py --top 10

# Engage with top 3-5 posts

# Set up monitoring for the week
python auto_reddit_monitor.py --continuous --interval 180

# Check results daily
python view_opportunities.py --summary-only
```

## 🚀 Ready to Start?

```bash
# Run your first scan
python auto_reddit_monitor.py

# View the results
python view_opportunities.py
```

That's it! The system will find high-value Reddit opportunities for Kilo Code engagement.

---

**Need help?** Check [`AUTO_MONITOR_README.md`](AUTO_MONITOR_README.md) for detailed documentation.
