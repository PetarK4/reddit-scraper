# Kilo Orchestrator Agent - Quick Start Guide

## 🚀 Get Started in 3 Minutes

### Step 1: Install Dependencies (30 seconds)

```bash
pip install requests beautifulsoup4
```

### Step 2: Run Interactive Mode (1 minute)

```bash
python kilo_orchestrator_agent.py
```

### Step 3: Enter Your First Query (1 minute)

```
Enter search query: best AI coding tools
```

**That's it!** The agent will:
1. Search Google for Reddit posts
2. Extract and analyze content
3. Score relevance using Kilo Knowledge Base
4. Return high-value posts in JSON format

---

## 📋 Common Use Cases

### Use Case 1: Find AI Coding Tool Discussions

**Goal:** Find Reddit posts discussing AI coding assistants

```bash
python kilo_orchestrator_agent.py --query "AI coding assistant" --min-score 70
```

**Expected Output:** 5-10 high-value posts about AI coding tools

---

### Use Case 2: VS Code AI Extensions Research

**Goal:** Research what people are saying about VS Code AI extensions

```bash
python kilo_orchestrator_agent.py --query "VS Code AI extensions" --max-results 10 --output vscode_ai.json
```

**Expected Output:** Top 10 posts saved to `vscode_ai.json`

---

### Use Case 3: Multiple Topic Research

**Goal:** Research multiple related topics at once

```bash
python kilo_orchestrator_agent.py \
  --query "AI code assistant" "JetBrains AI" "VS Code AI" \
  --min-score 75 \
  --output comprehensive_research.json
```

**Expected Output:** High-value posts across all 3 topics

---

## 🎯 Quick Reference

### Most Common Commands

```bash
# Interactive mode (easiest)
python kilo_orchestrator_agent.py

# Single query with defaults
python kilo_orchestrator_agent.py --query "your query here"

# Custom threshold (more results)
python kilo_orchestrator_agent.py --query "your query" --min-score 60

# Save to specific file
python kilo_orchestrator_agent.py --query "your query" --output results.json

# Limit results
python kilo_orchestrator_agent.py --query "your query" --max-results 5
```

### Interactive Mode Commands

```
Enter search query: your query here    # Process a query
stats                                  # View statistics
help                                   # Show help
quit                                   # Exit
```

---

## 📊 Understanding Results

### Result Format

Each result includes:

```json
{
  "title": "Post title",
  "content": "First 200 characters of content...",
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
```

### Relevance Score Guide

- **90-100:** Direct Kilo Code mentions (HIGHEST PRIORITY)
- **70-89:** AI coding assistants, VS Code/JetBrains AI (HIGH PRIORITY)
- **50-69:** General coding assistants (MEDIUM PRIORITY)
- **30-49:** Programming tools (LOW PRIORITY)
- **0-29:** Irrelevant (FILTERED OUT)

---

## 💡 Pro Tips

### Tip 1: Start Broad, Then Narrow

```bash
# First, cast a wide net
python kilo_orchestrator_agent.py --query "AI coding" --min-score 60

# Then, get specific
python kilo_orchestrator_agent.py --query "AI coding assistant VS Code" --min-score 75
```

### Tip 2: Use Multiple Related Queries

```bash
python kilo_orchestrator_agent.py \
  --query "AI code assistant" "AI pair programming" "AI debugging" \
  --output comprehensive.json
```

### Tip 3: Adjust Threshold Based on Results

- **Too few results?** Lower `--min-score` to 60 or 50
- **Too many low-quality results?** Raise `--min-score` to 80 or 85
- **Just right?** Keep default at 70

### Tip 4: Save Everything

Always save results for later analysis:

```bash
python kilo_orchestrator_agent.py --query "your query" --output results.json
```

### Tip 5: Check Statistics

Use `stats` command in interactive mode to see:
- How many posts were found
- How many passed the relevance filter
- Success rate percentage

---

## 🔧 Troubleshooting

### Problem: "No posts found"

**Solutions:**
1. Try a more specific query
2. Check internet connection
3. Try a different query

### Problem: "All posts filtered out"

**Solutions:**
1. Lower `--min-score` threshold
2. Try a more relevant query
3. Check if query is too specific

### Problem: "Rate limited"

**Solutions:**
1. Wait a few minutes
2. Reduce `--limit` parameter
3. Process fewer queries at once

---

## 📈 Example Workflow

### Daily Reddit Research Workflow

```bash
# Morning: Find new discussions
python kilo_orchestrator_agent.py \
  --query "AI coding tools" "VS Code AI" \
  --min-score 75 \
  --output morning_$(date +%Y%m%d).json

# Review results
cat morning_20260103.json | jq '.results'

# Afternoon: Deep dive on specific topics
python kilo_orchestrator_agent.py \
  --query "JetBrains AI assistant" \
  --min-score 80 \
  --max-results 5 \
  --output afternoon_$(date +%Y%m%d).json
```

### Weekly Comprehensive Research

```bash
# Monday: Broad research
python kilo_orchestrator_agent.py \
  --query "AI coding assistant" "AI debugging" "AI code generation" \
  --min-score 70 \
  --output week_$(date +%U)_comprehensive.json

# Review and engage on highest-scoring posts (85+)
```

---

## 🎓 Learning Path

### Beginner (Day 1)

1. Run interactive mode
2. Try 3-5 different queries
3. Review the results
4. Understand relevance scores

### Intermediate (Day 2-3)

1. Use command-line mode
2. Experiment with `--min-score`
3. Save results to files
4. Process multiple queries

### Advanced (Week 1+)

1. Create custom query lists
2. Automate daily research
3. Integrate with other tools
4. Build engagement workflows

---

## 📚 Next Steps

After mastering the basics:

1. **Read Full Documentation:** [`KILO_ORCHESTRATOR_AGENT_README.md`](KILO_ORCHESTRATOR_AGENT_README.md)
2. **Explore Knowledge Base:** Review [`Kilo_knowledge_full.json`](Kilo_knowledge_full.json)
3. **Customize Scoring:** Modify scoring rules in [`scorer/advanced_scorer.py`](scorer/advanced_scorer.py)
4. **Build Workflows:** Create scripts for automated research

---

## 🆘 Need Help?

1. **Check the README:** [`KILO_ORCHESTRATOR_AGENT_README.md`](KILO_ORCHESTRATOR_AGENT_README.md)
2. **Run with `--help`:** `python kilo_orchestrator_agent.py --help`
3. **Review Examples:** See examples in this guide
4. **Check Code Comments:** Agent code is well-documented

---

## ✅ Quick Checklist

Before running the agent:

- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip install requests beautifulsoup4`)
- [ ] `Kilo_knowledge_full.json` exists in project root
- [ ] Internet connection active

Ready to go? Run:

```bash
python kilo_orchestrator_agent.py
```

**Happy researching! 🚀**
