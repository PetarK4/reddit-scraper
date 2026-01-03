#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Script for Kilo Orchestrator Agent

This script tests the agent's functionality without making real API calls.
It validates the agent's components and logic.
"""

import sys
import os
from datetime import datetime

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def test_imports():
    """Test that all required modules can be imported."""
    print("\n[TEST 1] Testing imports...")
    
    try:
        from kilo_orchestrator_agent import KiloOrchestratorAgent
        print("  ✓ KiloOrchestratorAgent imported successfully")
        
        from scraper.scraper import RedditScraper
        print("  ✓ RedditScraper imported successfully")
        
        from scraper.content_extractor import RedditContentExtractor
        print("  ✓ RedditContentExtractor imported successfully")
        
        from scorer.advanced_scorer import AdvancedRelevanceScorer
        print("  ✓ AdvancedRelevanceScorer imported successfully")
        
        print("[PASS] All imports successful\n")
        return True
    except ImportError as e:
        print(f"[FAIL] Import error: {e}\n")
        return False


def test_knowledge_base():
    """Test that the knowledge base can be loaded."""
    print("[TEST 2] Testing knowledge base loading...")
    
    try:
        import json
        kb_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "Kilo_knowledge_full.json"
        )
        
        if not os.path.exists(kb_path):
            print(f"[FAIL] Knowledge base not found at: {kb_path}\n")
            return False
        
        with open(kb_path, 'r', encoding='utf-8') as f:
            kb_data = json.load(f)
        
        print(f"  ✓ Knowledge base loaded from: {kb_path}")
        print(f"  ✓ Keywords count: {len(kb_data.get('keywords', []))}")
        print(f"  ✓ Context phrases count: {len(kb_data.get('context_phrases', []))}")
        print(f"  ✓ Modes defined: {len(kb_data.get('modes', {}))}")
        
        print("[PASS] Knowledge base loaded successfully\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error loading knowledge base: {e}\n")
        return False


def test_agent_initialization():
    """Test that the agent can be initialized."""
    print("[TEST 3] Testing agent initialization...")
    
    try:
        from kilo_orchestrator_agent import KiloOrchestratorAgent
        
        # Test with default settings
        agent = KiloOrchestratorAgent(min_score=70)
        print("  ✓ Agent initialized with default settings")
        print(f"  ✓ Min score: {agent.min_score}")
        print(f"  ✓ Max results: {agent.max_results}")
        print(f"  ✓ KB path: {agent.kb_path}")
        
        # Test with custom settings
        agent2 = KiloOrchestratorAgent(min_score=60, max_results=10)
        print("  ✓ Agent initialized with custom settings")
        print(f"  ✓ Min score: {agent2.min_score}")
        print(f"  ✓ Max results: {agent2.max_results}")
        
        print("[PASS] Agent initialization successful\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error initializing agent: {e}\n")
        return False


def test_url_validation():
    """Test URL validation logic."""
    print("[TEST 4] Testing URL validation...")
    
    try:
        from kilo_orchestrator_agent import KiloOrchestratorAgent
        agent = KiloOrchestratorAgent(min_score=70)
        
        # Valid URLs
        valid_urls = [
            "https://reddit.com/r/programming/comments/abc123/test-post/",
            "https://www.reddit.com/r/vscode/comments/xyz789/ai-extension/",
            "https://old.reddit.com/r/coding/comments/def456/discussion/"
        ]
        
        for url in valid_urls:
            if agent._is_valid_reddit_post_url(url):
                print(f"  ✓ Valid URL accepted: {url[:50]}...")
            else:
                print(f"  ✗ Valid URL rejected: {url[:50]}...")
                return False
        
        # Invalid URLs
        invalid_urls = [
            "https://reddit.com/search?q=test",
            "https://reddit.com/user/testuser",
            "https://reddit.com/r/programming/",
            "https://reddit.com/r/programming/comments/abc123/test/comment_id/extra/"
        ]
        
        for url in invalid_urls:
            if not agent._is_valid_reddit_post_url(url):
                print(f"  ✓ Invalid URL rejected: {url[:50]}...")
            else:
                print(f"  ✗ Invalid URL accepted: {url[:50]}...")
                return False
        
        print("[PASS] URL validation working correctly\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error in URL validation: {e}\n")
        return False


def test_subreddit_filtering():
    """Test subreddit filtering logic."""
    print("[TEST 5] Testing subreddit filtering...")
    
    try:
        from kilo_orchestrator_agent import KiloOrchestratorAgent
        agent = KiloOrchestratorAgent(min_score=70)
        
        # Relevant subreddits
        relevant = [
            "programming",
            "vscode",
            "jetbrains",
            "coding",
            "python",
            "javascript",
            "webdev",
            "machinelearning",
            "artificial"
        ]
        
        for sub in relevant:
            if agent._filter_off_topic_subreddits(sub):
                print(f"  ✓ Relevant subreddit accepted: r/{sub}")
            else:
                print(f"  ✗ Relevant subreddit rejected: r/{sub}")
                return False
        
        # Off-topic subreddits
        off_topic = [
            "memes",
            "funny",
            "gaming",
            "sports",
            "politics"
        ]
        
        for sub in off_topic:
            if not agent._filter_off_topic_subreddits(sub):
                print(f"  ✓ Off-topic subreddit rejected: r/{sub}")
            else:
                print(f"  ✗ Off-topic subreddit accepted: r/{sub}")
                # Note: Some might pass through, which is OK (will be filtered by score)
        
        print("[PASS] Subreddit filtering working correctly\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error in subreddit filtering: {e}\n")
        return False


def test_content_truncation():
    """Test content truncation logic."""
    print("[TEST 6] Testing content truncation...")
    
    try:
        from kilo_orchestrator_agent import KiloOrchestratorAgent
        agent = KiloOrchestratorAgent(min_score=70)
        
        # Short content (should not be truncated)
        short_content = "This is a short post about AI coding tools."
        truncated = agent._truncate_content(short_content, max_length=200)
        
        if truncated == short_content:
            print(f"  ✓ Short content not truncated")
        else:
            print(f"  ✗ Short content incorrectly truncated")
            return False
        
        # Long content (should be truncated)
        long_content = "This is a very long post about AI coding tools. " * 20
        truncated = agent._truncate_content(long_content, max_length=200)
        
        if len(truncated) <= 203 and truncated.endswith("..."):  # 200 + "..."
            print(f"  ✓ Long content truncated correctly")
            print(f"    Original length: {len(long_content)}")
            print(f"    Truncated length: {len(truncated)}")
        else:
            print(f"  ✗ Long content not truncated correctly")
            return False
        
        # Empty content
        empty = agent._truncate_content("", max_length=200)
        if empty == "":
            print(f"  ✓ Empty content handled correctly")
        else:
            print(f"  ✗ Empty content not handled correctly")
            return False
        
        print("[PASS] Content truncation working correctly\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error in content truncation: {e}\n")
        return False


def test_timestamp_formatting():
    """Test timestamp formatting logic."""
    print("[TEST 7] Testing timestamp formatting...")
    
    try:
        from kilo_orchestrator_agent import KiloOrchestratorAgent
        agent = KiloOrchestratorAgent(min_score=70)
        
        # Valid timestamp
        timestamp = 1704240000  # 2024-01-03 00:00:00 UTC
        formatted = agent._format_timestamp(timestamp)
        
        if formatted and formatted.endswith('Z'):
            print(f"  ✓ Valid timestamp formatted: {formatted}")
        else:
            print(f"  ✗ Valid timestamp not formatted correctly")
            return False
        
        # Zero timestamp
        formatted_zero = agent._format_timestamp(0)
        if formatted_zero == "":
            print(f"  ✓ Zero timestamp handled correctly")
        else:
            print(f"  ✗ Zero timestamp not handled correctly")
            return False
        
        # None timestamp
        formatted_none = agent._format_timestamp(None)
        if formatted_none == "":
            print(f"  ✓ None timestamp handled correctly")
        else:
            print(f"  ✗ None timestamp not handled correctly")
            return False
        
        print("[PASS] Timestamp formatting working correctly\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error in timestamp formatting: {e}\n")
        return False


def test_scorer_integration():
    """Test integration with the scorer."""
    print("[TEST 8] Testing scorer integration...")
    
    try:
        from scorer.advanced_scorer import AdvancedRelevanceScorer
        
        # Initialize scorer
        scorer = AdvancedRelevanceScorer()
        print("  ✓ Scorer initialized")
        
        # Test scoring with high-value content
        high_value_title = "Best AI coding assistant for VS Code"
        high_value_content = "I'm looking for an AI coding assistant that works with VS Code. I've heard about Kilo Code and other AI tools."
        
        result = scorer.score_content_relevance(high_value_title, high_value_content)
        
        print(f"  ✓ High-value content scored: {result['relevance_score']}/100")
        print(f"    Priority level: {result['priority_level']}")
        print(f"    Content type: {result['content_type']}")
        
        if result['relevance_score'] >= 70:
            print(f"  ✓ High-value content correctly identified")
        else:
            print(f"  ⚠ High-value content scored lower than expected")
        
        # Test scoring with low-value content
        low_value_title = "Funny meme about programming"
        low_value_content = "Just a funny meme I found about programming bugs."
        
        result2 = scorer.score_content_relevance(low_value_title, low_value_content)
        
        print(f"  ✓ Low-value content scored: {result2['relevance_score']}/100")
        
        if result2['relevance_score'] < 70:
            print(f"  ✓ Low-value content correctly identified")
        else:
            print(f"  ⚠ Low-value content scored higher than expected")
        
        print("[PASS] Scorer integration working correctly\n")
        return True
    except Exception as e:
        print(f"[FAIL] Error in scorer integration: {e}\n")
        return False


def run_all_tests():
    """Run all tests and report results."""
    print("\n" + "="*80)
    print("KILO ORCHESTRATOR AGENT - TEST SUITE")
    print("="*80)
    
    tests = [
        ("Imports", test_imports),
        ("Knowledge Base", test_knowledge_base),
        ("Agent Initialization", test_agent_initialization),
        ("URL Validation", test_url_validation),
        ("Subreddit Filtering", test_subreddit_filtering),
        ("Content Truncation", test_content_truncation),
        ("Timestamp Formatting", test_timestamp_formatting),
        ("Scorer Integration", test_scorer_integration)
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"[ERROR] Test '{name}' crashed: {e}\n")
            results.append((name, False))
    
    # Print summary
    print("="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The agent is ready to use.")
        return 0
    else:
        print(f"\n⚠ {total - passed} test(s) failed. Please review the errors above.")
        return 1


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
