#!/usr/bin/env python3
"""
GUI Module for the Reddit Scraper Application.
This module provides a simple GUI using Streamlit.
"""

import streamlit as st
import pandas as pd
from typing import List, Dict
from scraper.scraper import RedditScraper
from scorer.scorer import RelevanceScorer

class RedditScraperGUI:
    """
    A class to provide a GUI for the Reddit Scraper Application.
    """
    
    def __init__(self, scraper: RedditScraper, scorer: RelevanceScorer):
        """
        Initialize the RedditScraperGUI with the scraper and scorer.
        
        Args:
            scraper (RedditScraper): The scraper module.
            scorer (RelevanceScorer): The relevance scorer module.
        """
        self.scraper = scraper
        self.scorer = scorer
    
    def run(self):
        """
        Run the Streamlit GUI.
        """
        st.title("Reddit Scraper for Kilo Code")
        
        # Show warning if Kilo Knowledge Base is using default values
        kb_info = self.scorer.get_kb_status()
        if kb_info['using_default']:
            st.warning(f"⚠️ {kb_info['message']}")
        else:
            st.info(f"✅ Loaded Kilo Knowledge Base with {len(kb_info.get('keywords', []))} keywords")
        
        # Search bar
        query = st.text_input("Enter your search query:")
        
        if st.button("Search"):
            if query:
                # Scrape Reddit
                results = self.scraper.scrape_reddit(query)
                
                # Score the results
                scored_results = []
                for result in results:
                    score = self.scorer.score_relevance(result['content'])
                    result['relevance_score'] = score
                    scored_results.append(result)
                
                # Sort by relevance score
                scored_results.sort(key=lambda x: x['relevance_score'], reverse=True)
                
                # Display the results in a table format
                st.subheader("Results")
                
                if scored_results:
                    # Create a DataFrame for the results
                    
                    # Prepare data for the table
                    table_data = []
                    for result in scored_results:
                        # Truncate content for table display
                        content_preview = result['content'][:200] + '...' if len(result['content']) > 200 else result['content']
                        table_data.append({
                            "Title": result['title'],
                            "Content": content_preview,
                            "Subreddit": result['subreddit'],
                            "Post Type": result['type'],
                            "Time Posted": result['time_posted'],
                            "Relevance Score": result['relevance_score'],
                            "URL": result['url']
                        })
                    
                    # Create DataFrame and display as table
                    df = pd.DataFrame(table_data)
                    st.table(df)
                    
                    # Add expandable sections for content details
                    st.subheader("Content Details")
                    for i, result in enumerate(scored_results):
                        with st.expander(f"📄 {result['title']} (Score: {result['relevance_score']})"):
                            st.markdown(f"**Subreddit:** {result['subreddit']}")
                            st.markdown(f"**Post Type:** {result['type']}")
                            st.markdown(f"**Time Posted:** {result['time_posted']}")
                            st.markdown(f"**URL:** [Link]({result['url']})")
                            st.markdown("---")
                            st.markdown(f"**Full Content:**\n\n{result['content']}")
                else:
                    st.info("No results found. Try a different search query.")
            else:
                st.warning("Please enter a search query.")
