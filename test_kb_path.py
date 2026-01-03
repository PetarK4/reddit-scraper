#!/usr/bin/env python3
import os
import sys

# Add scorer to path
sys.path.append('scorer')

from advanced_scorer import AdvancedRelevanceScorer

# Test the path calculation
scorer = AdvancedRelevanceScorer()
print(f"KB Path: {scorer.kb_path}")
print(f"KB Path exists: {os.path.exists(scorer.kb_path)}")
print(f"Using default: {scorer.using_default}")
print(f"KB data keys: {list(scorer.kb_data.keys()) if scorer.kb_data else 'None'}")