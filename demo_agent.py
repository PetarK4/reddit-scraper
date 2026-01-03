#!/usr/bin/env python3
"""
Demo script for the Kilo Code Discovery Agent.
This script demonstrates the agent's functionality with sample data.
"""

import sys
import os
import json

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.agent import KiloCodeDiscoveryAgent


def demo_agent():
    """
    Demonstrate the Kilo Code Discovery Agent with sample queries.
    """
    print("Kilo Code Discovery Agent Demo")
    print("=" * 50)
    
    # Initialize the agent
    agent = KiloCodeDiscoveryAgent()
    
    # Demo queries that would find Kilo Code promotion opportunities
    demo_queries = [
        "best AI coding tools",
        "code refactoring assistance",
        "developer productivity tools",
        "AI for software development"
    ]
    
    for i, query in enumerate(demo_queries, 1):
        print(f"\n{i}. Testing query: '{query}'")
        print("-" * 40)
        
        # Get JSON results
        json_result = agent.search_and_return_json(query, limit=3)
        
        # Parse and display key information
        result_dict = json.loads(json_result)
        
        print(f"Query: {result_dict['query']}")
        print(f"Results found: {result_dict['results_count']}")
        print(f"Status: {result_dict['status']}")
        print(f"Agent: {result_dict['agent_info']['name']} v{result_dict['agent_info']['version']}")
        
        # Show sample JSON structure
        if i == 1:  # Show full JSON for first query only
            print(f"\nFull JSON output:")
            print(json.dumps(result_dict, indent=2))
        
        print()
    
    # Show knowledge base info
    print(f"\nKnowledge Base Information:")
    print("-" * 40)
    kb = agent.kilo_knowledge
    print(f"Product: {kb['product']}")
    print(f"Description: {kb['description']}")
    print(f"Keywords: {', '.join(kb['keywords'])}")
    print(f"Problems solved: {', '.join(kb['problems_it_solves'])}")
    
    print(f"\nSUCCESS: Demo completed successfully!")
    print(f"The agent is ready to find Kilo Code promotion opportunities on Reddit.")


if __name__ == "__main__":
    demo_agent()