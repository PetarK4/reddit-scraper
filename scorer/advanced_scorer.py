#!/usr/bin/env python3
"""
Advanced Relevance Scorer Module for the Reddit Scraper Application.
This module provides enhanced scoring capabilities using the comprehensive Kilo Knowledge Base.
"""

from typing import Dict, List, Optional, Tuple, Any
import json
import os
import re
from datetime import datetime
import math

class AdvancedRelevanceScorer:
    """
    Advanced class to score the relevance of Reddit posts and comments for Kilo Code.
    Implements multi-level scoring with keyword matching, context analysis, and engagement potential.
    """
    
    def __init__(self, kb_path: str = None):
        """
        Initialize the AdvancedRelevanceScorer with the comprehensive Kilo Knowledge Base.
        
        Args:
            kb_path (str): Path to the comprehensive knowledge base JSON file.
                          Defaults to the project root's Kilo_knowledge_full.json
        """
        self.kb_path = kb_path or self._get_default_kb_path()
        self.kb_data = self.load_comprehensive_kb()
        self.scoring_rules = self._initialize_scoring_rules()
        self.keywords_by_priority = self._categorize_keywords()
        
    def _get_default_kb_path(self) -> str:
        """Get the default path to the comprehensive knowledge base."""
        current_file_folder = os.path.dirname(os.path.abspath(__file__))  # scorer/
        project_root = os.path.dirname(os.path.dirname(current_file_folder))  # reddit_scraper/
        return os.path.join(project_root, "Kilo_knowledge_full.json")
    
    def load_comprehensive_kb(self) -> Dict[str, Any]:
        """
        Load the comprehensive Kilo Knowledge Base.
        
        Returns:
            Dict containing all knowledge base data.
        """
        try:
            with open(self.kb_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                print(f"[SUCCESS] Loaded comprehensive Kilo Knowledge Base from {self.kb_path}")
                return data
        except Exception as e:
            print(f"ERROR: Failed to load knowledge base: {e}")
            return self._get_fallback_kb()
    
    def _get_fallback_kb(self) -> Dict[str, Any]:
        """Provide fallback knowledge base if loading fails."""
        return {
            "keywords": ["Kilo Code", "AI coding assistant", "VS Code AI", "JetBrains AI"],
            "context_phrases": ["AI coding", "pair programming", "code assistant"],
            "reddit_scoring_rules": {
                "high_value": ["AI coding assistants", "VS Code extensions"],
                "score_thresholds": {"high": 70, "medium": 40, "low": 0}
            }
        }
    
    def _initialize_scoring_rules(self) -> Dict[str, Any]:
        """Initialize scoring rules and thresholds."""
        rules = self.kb_data.get("reddit_scoring_rules", {})
        return {
            "high_value_keywords": rules.get("high_value", []),
            "low_value_keywords": rules.get("low_value", []),
            "score_thresholds": rules.get("score_thresholds", {"high": 70, "medium": 40, "low": 0}),
            "priority_levels": {
                "direct_kilo_mentions": {"min": 90, "max": 100},
                "ai_coding_assistants": {"min": 70, "max": 89},
                "vscode_jetbrains_ai": {"min": 70, "max": 89},
                "general_coding_assistants": {"min": 50, "max": 69},
                "programming_tools": {"min": 30, "max": 49},
                "irrelevant": {"min": 0, "max": 29}
            }
        }
    
    def _categorize_keywords(self) -> Dict[str, List[str]]:
        """Categorize keywords by priority level for scoring."""
        kb_keywords = self.kb_data.get("keywords", [])
        kb_context = self.kb_data.get("context_phrases", [])
        
        return {
            "direct_kilo_mentions": [
                "kilo code", "kilocode", "kilo code ai", "kilo ai"
            ],
            "ai_coding_assistants": [
                "ai code assistant", "ai coding tool", "ai pair programming",
                "ai code generation", "ai debugging", "coding productivity",
                "ai coding workflow"
            ],
            "vscode_jetbrains_ai": [
                "vs code ai", "vscode ai", "jetbrains ai", "jetbrains ai assistant",
                "vs code extension ai", "jetbrains plugin ai"
            ],
            "general_coding_assistants": [
                "code assistant", "coding assistant", "ai for coding",
                "programming assistant", "code helper", "programming helper"
            ],
            "programming_tools": [
                "vs code", "jetbrains", "ide", "text editor", "code editor",
                "programming tools", "development tools", "code completion"
            ]
        }
    
    def analyze_content_type(self, title: str, content: str) -> str:
        """
        Analyze the content type of a post/comment.
        
        Args:
            title (str): Post title
            content (str): Post/comment content
            
        Returns:
            str: Content type (tutorial, question, discussion, etc.)
        """
        combined_text = f"{title} {content}".lower()
        
        if any(word in combined_text for word in ["how to", "tutorial", "guide", "step by step"]):
            return "tutorial"
        elif any(word in combined_text for word in ["?", "how do i", "what is", "which", "should i"]):
            return "question"
        elif any(word in combined_text for word in ["thoughts", "opinions", "discuss", "opinion"]):
            return "discussion"
        elif any(word in combined_text for word in ["compare", "vs", "versus", "better", "best"]):
            return "comparison"
        elif any(word in combined_text for word in ["announcement", "news", "update", "release"]):
            return "announcement"
        else:
            return "general"
    
    def calculate_engagement_potential(self, post_data: Dict[str, Any]) -> float:
        """
        Calculate engagement potential based on various metrics.
        
        Args:
            post_data (Dict): Post/comment data
            
        Returns:
            float: Engagement potential score (0.0-1.0)
        """
        score = post_data.get("score", 0)
        num_comments = post_data.get("num_comments", 0)
        upvote_ratio = post_data.get("upvote_ratio", 0.5)
        
        # Normalize engagement metrics
        score_factor = min(score / 100, 1.0)  # Cap at 100 points
        comments_factor = min(num_comments / 50, 1.0)  # Cap at 50 comments
        quality_factor = max(upvote_ratio - 0.5, 0) * 2  # Reward high upvote ratios
        
        # Weighted combination
        engagement_score = (score_factor * 0.4 + comments_factor * 0.4 + quality_factor * 0.2)
        
        return min(engagement_score, 1.0)
    
    def score_content_relevance(self, title: str, content: str, content_type: str = None) -> Dict[str, Any]:
        """
        Score the relevance of content using advanced algorithm.
        
        Args:
            title (str): Content title
            content (str): Content body
            content_type (str): Optional content type hint
            
        Returns:
            Dict containing score, rationale, and categorization
        """
        combined_text = f"{title} {content}".lower()
        
        # Initialize scoring components
        keyword_score = 0
        context_score = 0
        matched_keywords = []
        matched_phrases = []
        
        # Score direct Kilo Code mentions (highest priority)
        for keyword in self.keywords_by_priority["direct_kilo_mentions"]:
            if keyword in combined_text:
                keyword_score += 30
                matched_keywords.append(f"Direct Kilo: {keyword}")
        
        # Score AI coding assistant discussions
        for keyword in self.keywords_by_priority["ai_coding_assistants"]:
            if keyword in combined_text:
                keyword_score += 25
                matched_keywords.append(f"AI Assistant: {keyword}")
        
        # Score VS Code/JetBrains AI workflows
        for keyword in self.keywords_by_priority["vscode_jetbrains_ai"]:
            if keyword in combined_text:
                keyword_score += 20
                matched_keywords.append(f"VS/JetBrains AI: {keyword}")
        
        # Score general coding assistant topics
        for keyword in self.keywords_by_priority["general_coding_assistants"]:
            if keyword in combined_text:
                keyword_score += 15
                matched_keywords.append(f"General Assistant: {keyword}")
        
        # Score programming tools
        for keyword in self.keywords_by_priority["programming_tools"]:
            if keyword in combined_text:
                keyword_score += 10
                matched_keywords.append(f"Programming Tool: {keyword}")
        
        # Score context phrases
        kb_context_phrases = self.kb_data.get("context_phrases", [])
        for phrase in kb_context_phrases:
            phrase_lower = phrase.lower()
            if phrase_lower in combined_text:
                context_score += 15
                matched_phrases.append(phrase)
        
        # Content type bonus
        if not content_type:
            content_type = self.analyze_content_type(title, content)
        
        type_bonus = self._get_content_type_bonus(content_type)
        
        # Calculate total score
        total_score = min(keyword_score + context_score + type_bonus, 100)
        
        # Determine priority level
        priority_level = self._determine_priority_level(total_score)
        
        # Generate scoring rationale
        rationale = self._generate_rationale(
            total_score, matched_keywords, matched_phrases, content_type, priority_level
        )
        
        return {
            "relevance_score": total_score,
            "keyword_score": keyword_score,
            "context_score": context_score,
            "content_type_bonus": type_bonus,
            "priority_level": priority_level,
            "matched_keywords": matched_keywords,
            "matched_phrases": matched_phrases,
            "content_type": content_type,
            "scoring_rationale": rationale,
            "is_high_value": total_score >= 70
        }
    
    def _get_content_type_bonus(self, content_type: str) -> int:
        """Get bonus points for specific content types."""
        bonuses = {
            "tutorial": 10,
            "question": 15,
            "comparison": 20,
            "discussion": 10,
            "announcement": 5,
            "general": 0
        }
        return bonuses.get(content_type, 0)
    
    def _determine_priority_level(self, score: int) -> str:
        """Determine priority level based on score."""
        if score >= 90:
            return "direct_kilo_mentions"
        elif score >= 70:
            return "ai_coding_assistants"  # Includes VS/JetBrains AI
        elif score >= 50:
            return "general_coding_assistants"
        elif score >= 30:
            return "programming_tools"
        else:
            return "irrelevant"
    
    def _generate_rationale(self, score: int, keywords: List[str], phrases: List[str], 
                          content_type: str, priority_level: str) -> str:
        """Generate human-readable scoring rationale."""
        rationale_parts = []
        
        if score >= 90:
            rationale_parts.append("High-priority: Direct Kilo Code relevance detected")
        elif score >= 70:
            rationale_parts.append("High-priority: Strong AI coding assistant content")
        elif score >= 50:
            rationale_parts.append("Medium-priority: Relevant coding assistant topic")
        elif score >= 30:
            rationale_parts.append("Low-priority: General programming tool mention")
        else:
            rationale_parts.append("Irrelevant: No meaningful coding assistant context")
        
        if keywords:
            rationale_parts.append(f"Keywords matched: {', '.join(keywords[:3])}")
        
        if phrases:
            rationale_parts.append(f"Context phrases: {', '.join(phrases[:2])}")
        
        if content_type != "general":
            rationale_parts.append(f"Content type bonus: {content_type}")
        
        return "; ".join(rationale_parts)
    
    def score_reddit_content(self, reddit_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Score all content from Reddit extraction data.
        
        Args:
            reddit_data (Dict): Reddit content extraction data
            
        Returns:
            Dict containing scored content with enhanced metadata
        """
        scored_content = []
        high_value_content = []
        statistics = {
            "total_scored": 0,
            "high_value_count": 0,
            "medium_value_count": 0,
            "low_value_count": 0,
            "irrelevant_count": 0,
            "score_distribution": {},
            "content_type_distribution": {},
            "priority_level_distribution": {}
        }
        
        extracted_content = reddit_data.get("extracted_content", [])
        
        for content_item in extracted_content:
            if not content_item:  # Skip empty items
                continue
                
            post_data = content_item.get("post", {})
            comments_data = content_item.get("comments", [])
            
            # Score the main post
            post_title = post_data.get("title", "")
            post_content = post_data.get("content", "")
            
            post_score_result = self.score_content_relevance(post_title, post_content)
            engagement_potential = self.calculate_engagement_potential(post_data)
            
            scored_post = {
                "content_type": "post",
                "original_data": content_item,
                "relevance_scoring": post_score_result,
                "engagement_potential": engagement_potential,
                "scoring_timestamp": datetime.utcnow().isoformat() + "Z"
            }
            
            scored_content.append(scored_post)
            statistics["total_scored"] += 1
            
            # Update statistics
            self._update_statistics(statistics, post_score_result)
            
            if post_score_result["is_high_value"]:
                high_value_content.append(scored_post)
                statistics["high_value_count"] += 1
            
            # Score comments
            for comment in comments_data:
                if isinstance(comment, dict):
                    comment_title = ""  # Comments don't have titles
                    comment_content = comment.get("body", "")
                    
                    comment_score_result = self.score_content_relevance(comment_title, comment_content)
                    comment_engagement = self.calculate_engagement_potential(comment)
                    
                    scored_comment = {
                        "content_type": "comment",
                        "original_data": comment,
                        "relevance_scoring": comment_score_result,
                        "engagement_potential": comment_engagement,
                        "scoring_timestamp": datetime.utcnow().isoformat() + "Z",
                        "parent_post_title": post_title
                    }
                    
                    scored_content.append(scored_comment)
                    statistics["total_scored"] += 1
                    self._update_statistics(statistics, comment_score_result)
                    
                    if comment_score_result["is_high_value"]:
                        high_value_content.append(scored_comment)
                        statistics["high_value_count"] += 1
        
        # Compile final results
        results = {
            "scoring_summary": {
                "scoring_date": datetime.utcnow().isoformat() + "Z",
                "knowledge_base_used": self.kb_path,
                "total_content_items_scored": statistics["total_scored"],
                "high_value_items": statistics["high_value_count"],
                "scoring_algorithm": "Advanced multi-level relevance scoring",
                "high_value_threshold": 70
            },
            "statistics": statistics,
            "scored_content": scored_content,
            "high_value_content": high_value_content,
            "scoring_metadata": {
                "kb_keywords_count": len(self.kb_data.get("keywords", [])),
                "kb_context_phrases_count": len(self.kb_data.get("context_phrases", [])),
                "priority_levels_configured": len(self.scoring_rules["priority_levels"]),
                "content_types_analyzed": list(statistics["content_type_distribution"].keys())
            }
        }
        
        return results
    
    def _update_statistics(self, stats: Dict[str, Any], score_result: Dict[str, Any]):
        """Update statistics counters."""
        score = score_result["relevance_score"]
        content_type = score_result["content_type"]
        priority_level = score_result["priority_level"]
        
        # Score distribution
        score_range = f"{score//10*10}-{(score//10+1)*10-1}"
        stats["score_distribution"][score_range] = stats["score_distribution"].get(score_range, 0) + 1
        
        # Content type distribution
        stats["content_type_distribution"][content_type] = \
            stats["content_type_distribution"].get(content_type, 0) + 1
        
        # Priority level distribution
        stats["priority_level_distribution"][priority_level] = \
            stats["priority_level_distribution"].get(priority_level, 0) + 1
        
        # Value level counts
        if score >= 70:
            stats["high_value_count"] += 1
        elif score >= 40:
            stats["medium_value_count"] += 1
        elif score >= 30:
            stats["low_value_count"] += 1
        else:
            stats["irrelevant_count"] += 1