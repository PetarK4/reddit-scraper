#!/usr/bin/env python3
"""
Test script for the Kilo Code Discovery Agent.
This script tests the functionality of the autonomous discovery agent.
"""

import sys
import os
import json

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.agent import KiloCodeDiscoveryAgent


def test_discovery_agent():
    """
    Test the KiloCodeDiscoveryAgent class.
    """
    print("Testing Kilo Code Discovery Agent...")
    
    # Initialize the agent
    agent = KiloCodeDiscoveryAgent()
    
    # Test 1: Basic functionality test
    print("\n1. Testing basic discovery functionality...")
    try:
        # Test with a sample query
        query = "AI coding assistant"
        results = agent.discover_opportunities(query, limit=3)
        
        print(f"SUCCESS: Found {len(results)} opportunities for query: '{query}'")
        
        # Display first result if available
        if results:
            first_result = results[0]
            print(f"Sample result:")
            print(f"   Title: {first_result.get('title', 'N/A')}")
            print(f"   URL: {first_result.get('url', 'N/A')}")
            print(f"   Relevance Score: {first_result.get('relevance_score', 0)}")
            print(f"   Promotion Suggestion: {first_result.get('promotion_suggestion', 'N/A')}")
        
    except Exception as e:
        print(f"ERROR: Error during basic test: {e}")
    
    # Test 2: JSON output test
    print("\n2. Testing JSON output functionality...")
    try:
        json_output = agent.search_and_return_json("code optimization", limit=2)
        
        # Parse JSON to verify it's valid
        parsed_json = json.loads(json_output)
        
        print(f"SUCCESS: JSON output is valid")
        print(f"   Query: {parsed_json.get('query', 'N/A')}")
        print(f"   Results count: {parsed_json.get('results_count', 0)}")
        print(f"   Status: {parsed_json.get('status', 'N/A')}")
        
        # Show a sample of the JSON
        print(f"\nSample JSON output:")
        print(json.dumps(json.loads(json_output), indent=2)[:500] + "...")
        
    except Exception as e:
        print(f"ERROR: Error during JSON test: {e}")
    
    # Test 3: Error handling test
    print("\n3. Testing error handling...")
    try:
        # This should trigger error handling
        error_results = agent.discover_opportunities("")
        print(f"SUCCESS: Error handling works. Got {len(error_results)} error result(s)")
        
    except Exception as e:
        print(f"ERROR: Error during error handling test: {e}")
    
    # Test 4: Knowledge base loading test
    print("\n4. Testing knowledge base loading...")
    try:
        kb = agent.kilo_knowledge
        print(f"SUCCESS: Knowledge base loaded successfully")
        print(f"   Product: {kb.get('product', 'N/A')}")
        print(f"   Keywords count: {len(kb.get('keywords', []))}")
        print(f"   Problems solved count: {len(kb.get('problems_it_solves', []))}")
        
    except Exception as e:
        print(f"ERROR: Error loading knowledge base: {e}")
    
    print("\nAll tests completed!")


def test_json_format():
    """
    Test the JSON format specifically.
    """
    print("\nTesting JSON format compliance...")
    
    agent = KiloCodeDiscoveryAgent()
    
    # Test with a programming-related query
    test_queries = [
        "best coding tools",
        "AI for developers", 
        "code refactoring tips"
    ]
    
    for query in test_queries:
        print(f"\nTesting query: '{query}'")
        
        try:
            json_result = agent.search_and_return_json(query, limit=2)
            result_dict = json.loads(json_result)
            
            # Verify required fields
            required_fields = ['query', 'timestamp', 'results_count', 'results', 'status']
            missing_fields = [field for field in required_fields if field not in result_dict]
            
            if missing_fields:
                print(f"ERROR: Missing fields: {missing_fields}")
            else:
                print(f"SUCCESS: All required fields present")
                print(f"   Results count: {result_dict['results_count']}")
                
                # Check if results are sorted by relevance
                if result_dict['results']:
                    scores = [result.get('relevance_score', 0) for result in result_dict['results']]
                    is_sorted = all(scores[i] >= scores[i+1] for i in range(len(scores)-1))
                    print(f"   Results sorted by relevance: {'SUCCESS' if is_sorted else 'ERROR'}")
                
        except Exception as e:
            print(f"ERROR: Error with query '{query}': {e}")


if __name__ == "__main__":
    test_discovery_agent()
    test_json_format()