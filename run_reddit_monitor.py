#!/usr/bin/env python3
"""
Unified Reddit Monitor Launcher
Executes the complete Reddit monitoring workflow in sequence.
"""

import sys
import os
import json
import time
import argparse
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional

# ANSI color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class RedditMonitorLauncher:
    """
    Unified launcher for the complete Reddit monitoring workflow.
    """
    
    def __init__(self, silent: bool = False, config_file: Optional[str] = None, 
                 output_dir: str = "results", skip_scrape: bool = False):
        """
        Initialize the launcher.
        
        Args:
            silent: Run in silent mode (no console output, only logs)
            config_file: Path to custom configuration file
            output_dir: Directory for output files
            skip_scrape: Skip scraping and use existing data
        """
        self.silent = silent
        self.config_file = config_file
        self.output_dir = output_dir
        self.skip_scrape = skip_scrape
        
        # Create necessary directories
        self.setup_directories()
        
        # Initialize logging
        self.log_file = self.setup_logging()
        
        # Load configuration
        self.config = self.load_configuration()
        
        # Track execution state
        self.state = {
            'start_time': datetime.now(),
            'stages_completed': [],
            'stages_failed': [],
            'total_posts_scraped': 0,
            'opportunities_identified': 0,
            'average_relevance_score': 0,
            'top_subreddits': {},
            'execution_times': {}
        }
    
    def setup_directories(self):
        """Create necessary directories."""
        dirs = ['data', 'logs', self.output_dir, 'results']
        for dir_name in dirs:
            Path(dir_name).mkdir(exist_ok=True)
    
    def setup_logging(self) -> str:
        """Setup logging to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        log_file = f"logs/reddit_monitor_{timestamp}.log"
        return log_file
    
    def log(self, message: str, level: str = "INFO", color: str = Colors.OKBLUE):
        """
        Log message to console and file.
        
        Args:
            message: Message to log
            level: Log level (INFO, SUCCESS, WARNING, ERROR)
            color: ANSI color code for console output
        """
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}"
        
        # Write to log file
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(log_entry + '\n')
        
        # Print to console if not silent
        if not self.silent:
            print(f"{color}{log_entry}{Colors.ENDC}")
    
    def load_configuration(self) -> Dict[str, Any]:
        """Load configuration from file or use defaults."""
        default_config = {
            'search_queries': [
                "AI coding assistant",
                "VS Code AI extensions",
                "JetBrains AI assistant",
                "best AI coding tools",
                "AI pair programming"
            ],
            'min_relevance_score': 70,
            'max_posts_per_query': 10,
            'target_subreddits': [
                'programming', 'vscode', 'Python', 'webdev',
                'learnprogramming', 'coding', 'javascript'
            ]
        }
        
        if self.config_file and os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    custom_config = json.load(f)
                    default_config.update(custom_config)
                    self.log(f"Loaded configuration from {self.config_file}", "INFO", Colors.OKGREEN)
            except Exception as e:
                self.log(f"Failed to load config file: {e}. Using defaults.", "WARNING", Colors.WARNING)
        
        return default_config
    
    def check_dependencies(self) -> bool:
        """
        Check for required Python packages and offer to install missing ones.
        
        Returns:
            True if all dependencies are available, False otherwise
        """
        self.log("Checking dependencies...", "INFO", Colors.OKCYAN)
        
        required_packages = {
            'requests': 'requests',
            'json': None,  # Built-in
            'datetime': None,  # Built-in
        }
        
        missing_packages = []
        
        for package, pip_name in required_packages.items():
            try:
                __import__(package)
                self.log(f"✓ {package}", "INFO", Colors.OKGREEN)
            except ImportError:
                if pip_name:
                    missing_packages.append(pip_name)
                    self.log(f"✗ {package} (missing)", "WARNING", Colors.WARNING)
        
        if missing_packages:
            self.log(f"Missing packages: {', '.join(missing_packages)}", "WARNING", Colors.WARNING)
            
            if not self.silent:
                response = input("Install missing packages? (y/n): ").strip().lower()
                if response == 'y':
                    for package in missing_packages:
                        self.log(f"Installing {package}...", "INFO", Colors.OKCYAN)
                        try:
                            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
                            self.log(f"✓ Installed {package}", "SUCCESS", Colors.OKGREEN)
                        except Exception as e:
                            self.log(f"✗ Failed to install {package}: {e}", "ERROR", Colors.FAIL)
                            return False
                else:
                    self.log("Cannot proceed without required packages", "ERROR", Colors.FAIL)
                    return False
        
        self.log("All dependencies satisfied", "SUCCESS", Colors.OKGREEN)
        return True
    
    def stage_1_scrape_reddit(self) -> bool:
        """
        Stage 1: Scrape Reddit for posts and comments.
        
        Returns:
            True if successful, False otherwise
        """
        stage_name = "Reddit Scraping"
        self.log(f"\n{'='*80}", "INFO", Colors.HEADER)
        self.log(f"STAGE 1: {stage_name}", "INFO", Colors.HEADER)
        self.log(f"{'='*80}", "INFO", Colors.HEADER)
        
        if self.skip_scrape:
            self.log("Skipping scrape stage (using existing data)", "INFO", Colors.WARNING)
            self.state['stages_completed'].append(stage_name)
            return True
        
        start_time = time.time()
        
        try:
            # Import and run diagnostic scraper
            self.log("Running Reddit scraper with diagnostic mode...", "INFO", Colors.OKCYAN)
            
            from diagnose_scraper import RedditScraperDiagnostic
            
            diagnostic = RedditScraperDiagnostic(verbose=not self.silent)
            
            all_posts = []
            for i, query in enumerate(self.config['search_queries'], 1):
                self.log(f"Query {i}/{len(self.config['search_queries'])}: {query}", "INFO", Colors.OKCYAN)
                results = diagnostic.run_diagnostic(query)
                posts = results.get('posts_found', [])
                all_posts.extend(posts)
                self.log(f"Found {len(posts)} posts for query: {query}", "SUCCESS", Colors.OKGREEN)
                
                # Update subreddit stats
                for post in posts:
                    subreddit = post.get('subreddit', 'unknown')
                    self.state['top_subreddits'][subreddit] = self.state['top_subreddits'].get(subreddit, 0) + 1
            
            # Save scraped data
            scraped_file = f"data/scraped_posts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(scraped_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'timestamp': datetime.now().isoformat(),
                    'total_posts': len(all_posts),
                    'posts': all_posts
                }, f, indent=2, ensure_ascii=False)
            
            self.state['total_posts_scraped'] = len(all_posts)
            self.state['scraped_data_file'] = scraped_file
            
            elapsed = time.time() - start_time
            self.state['execution_times'][stage_name] = elapsed
            
            self.log(f"✓ Stage 1 complete: {len(all_posts)} posts scraped in {elapsed:.1f}s", "SUCCESS", Colors.OKGREEN)
            self.state['stages_completed'].append(stage_name)
            return True
        
        except Exception as e:
            self.log(f"✗ Stage 1 failed: {e}", "ERROR", Colors.FAIL)
            self.state['stages_failed'].append(stage_name)
            return False
    
    def stage_2_analyze_relevance(self) -> bool:
        """
        Stage 2: Analyze relevance and generate engagement strategies.
        
        Returns:
            True if successful, False otherwise
        """
        stage_name = "Relevance Analysis"
        self.log(f"\n{'='*80}", "INFO", Colors.HEADER)
        self.log(f"STAGE 2: {stage_name}", "INFO", Colors.HEADER)
        self.log(f"{'='*80}", "INFO", Colors.HEADER)
        
        start_time = time.time()
        
        try:
            # Load scraped data
            scraped_file = self.state.get('scraped_data_file')
            if not scraped_file or not os.path.exists(scraped_file):
                # Try to find latest scraped file
                data_files = [f for f in os.listdir('data') if f.startswith('scraped_posts_')]
                if not data_files:
                    raise FileNotFoundError("No scraped data found. Run scraping stage first.")
                scraped_file = f"data/{max(data_files)}"
            
            self.log(f"Loading scraped data from {scraped_file}", "INFO", Colors.OKCYAN)
            
            with open(scraped_file, 'r', encoding='utf-8') as f:
                scraped_data = json.load(f)
            
            posts = scraped_data.get('posts', [])
            self.log(f"Analyzing {len(posts)} posts...", "INFO", Colors.OKCYAN)
            
            # Import scorer
            from scorer.advanced_scorer import AdvancedRelevanceScorer
            
            scorer = AdvancedRelevanceScorer()
            
            opportunities = []
            scores = []
            
            for i, post in enumerate(posts, 1):
                if not self.silent and i % 5 == 0:
                    progress = (i / len(posts)) * 100
                    self.log(f"Progress: {progress:.1f}% ({i}/{len(posts)})", "INFO", Colors.OKCYAN)
                
                title = post.get('title', '')
                content = post.get('selftext', post.get('content', ''))
                
                # Score relevance
                score_result = scorer.score_content_relevance(title, content)
                relevance_score = score_result.get('relevance_score', 0)
                scores.append(relevance_score)
                
                # Filter by minimum score
                if relevance_score >= self.config['min_relevance_score']:
                    opportunity = {
                        'title': title,
                        'url': post.get('url', ''),
                        'subreddit': post.get('subreddit', ''),
                        'author': post.get('author', ''),
                        'upvotes': post.get('score', 0),
                        'comments': post.get('num_comments', 0),
                        'created_utc': post.get('created_utc', 0),
                        'relevance_score': relevance_score,
                        'priority_level': score_result.get('priority_level', ''),
                        'matched_keywords': score_result.get('matched_keywords', []),
                        'engagement_strategy': self._generate_engagement_strategy(score_result),
                        'talking_points': self._generate_talking_points(score_result),
                        'risk_assessment': self._assess_risk(post, score_result)
                    }
                    opportunities.append(opportunity)
            
            # Sort by relevance score
            opportunities.sort(key=lambda x: x['relevance_score'], reverse=True)
            
            # Calculate statistics
            self.state['opportunities_identified'] = len(opportunities)
            self.state['average_relevance_score'] = sum(scores) / len(scores) if scores else 0
            
            # Save opportunities
            opportunities_file = f"{self.output_dir}/opportunities_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(opportunities_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'timestamp': datetime.now().isoformat(),
                    'total_opportunities': len(opportunities),
                    'min_score_threshold': self.config['min_relevance_score'],
                    'average_score': self.state['average_relevance_score'],
                    'opportunities': opportunities
                }, f, indent=2, ensure_ascii=False)
            
            self.state['opportunities_file'] = opportunities_file
            
            elapsed = time.time() - start_time
            self.state['execution_times'][stage_name] = elapsed
            
            self.log(f"✓ Stage 2 complete: {len(opportunities)} opportunities identified in {elapsed:.1f}s", "SUCCESS", Colors.OKGREEN)
            self.state['stages_completed'].append(stage_name)
            return True
        
        except Exception as e:
            self.log(f"✗ Stage 2 failed: {e}", "ERROR", Colors.FAIL)
            self.state['stages_failed'].append(stage_name)
            return False
    
    def stage_3_display_results(self) -> bool:
        """
        Stage 3: Display results through opportunity viewer.
        
        Returns:
            True if successful, False otherwise
        """
        stage_name = "Results Display"
        self.log(f"\n{'='*80}", "INFO", Colors.HEADER)
        self.log(f"STAGE 3: {stage_name}", "INFO", Colors.HEADER)
        self.log(f"{'='*80}", "INFO", Colors.HEADER)
        
        start_time = time.time()
        
        try:
            # Load opportunities
            opportunities_file = self.state.get('opportunities_file')
            if not opportunities_file or not os.path.exists(opportunities_file):
                # Try to find latest opportunities file
                result_files = [f for f in os.listdir(self.output_dir) if f.startswith('opportunities_')]
                if not result_files:
                    raise FileNotFoundError("No opportunities found. Run analysis stage first.")
                opportunities_file = f"{self.output_dir}/{max(result_files)}"
            
            self.log(f"Loading opportunities from {opportunities_file}", "INFO", Colors.OKCYAN)
            
            with open(opportunities_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            opportunities = data.get('opportunities', [])
            
            if not self.silent:
                self._display_opportunities_console(opportunities)
            
            # Generate summary report
            summary_file = f"{self.output_dir}/summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            self._generate_summary_report(summary_file, opportunities)
            
            elapsed = time.time() - start_time
            self.state['execution_times'][stage_name] = elapsed
            
            self.log(f"✓ Stage 3 complete: Results displayed in {elapsed:.1f}s", "SUCCESS", Colors.OKGREEN)
            self.state['stages_completed'].append(stage_name)
            return True
        
        except Exception as e:
            self.log(f"✗ Stage 3 failed: {e}", "ERROR", Colors.FAIL)
            self.state['stages_failed'].append(stage_name)
            return False
    
    def _generate_engagement_strategy(self, score_result: Dict) -> str:
        """Generate engagement strategy based on score result."""
        priority = score_result.get('priority_level', '')
        content_type = score_result.get('content_type', '')
        
        if priority == 'direct_kilo_mentions':
            return "IMMEDIATE: Direct Kilo Code mention - respond with appreciation and additional insights"
        elif content_type == 'question':
            return "HIGH: Answer question comprehensively and naturally mention Kilo Code as solution"
        elif content_type == 'comparison':
            return "HIGH: Add Kilo Code to comparison with specific benefits and use cases"
        elif content_type == 'tutorial':
            return "MEDIUM: Suggest Kilo Code as complementary tool with relevant features"
        else:
            return "MEDIUM: Share relevant Kilo Code feature that addresses the discussion topic"
    
    def _generate_talking_points(self, score_result: Dict) -> List[str]:
        """Generate talking points for engagement."""
        points = []
        
        matched_keywords = score_result.get('matched_keywords', [])
        if 'AI' in str(matched_keywords):
            points.append("Highlight Kilo Code's AI-powered features")
        if 'VS Code' in str(matched_keywords) or 'vscode' in str(matched_keywords).lower():
            points.append("Mention seamless VS Code integration")
        if 'JetBrains' in str(matched_keywords):
            points.append("Discuss JetBrains compatibility")
        
        points.append("Share specific use case or success story")
        points.append("Offer to answer questions about Kilo Code")
        
        return points
    
    def _assess_risk(self, post: Dict, score_result: Dict) -> str:
        """Assess risk level for engagement."""
        score = score_result.get('relevance_score', 0)
        
        if score >= 90:
            return "LOW: Highly relevant, direct engagement recommended"
        elif score >= 70:
            return "LOW-MEDIUM: Relevant topic, natural mention appropriate"
        elif score >= 50:
            return "MEDIUM: Moderately relevant, be subtle and value-focused"
        else:
            return "HIGH: Low relevance, avoid promotional content"
    
    def _display_opportunities_console(self, opportunities: List[Dict]):
        """Display opportunities in console."""
        print(f"\n{Colors.HEADER}{'='*80}{Colors.ENDC}")
        print(f"{Colors.HEADER}REDDIT ENGAGEMENT OPPORTUNITIES{Colors.ENDC}")
        print(f"{Colors.HEADER}{'='*80}{Colors.ENDC}\n")
        
        for i, opp in enumerate(opportunities[:10], 1):  # Show top 10
            print(f"{Colors.BOLD}#{i} | Score: {opp['relevance_score']}/100 | {opp['priority_level'].upper()}{Colors.ENDC}")
            print(f"{Colors.OKCYAN}Title:{Colors.ENDC} {opp['title']}")
            print(f"{Colors.OKCYAN}Subreddit:{Colors.ENDC} r/{opp['subreddit']} | {Colors.OKCYAN}Upvotes:{Colors.ENDC} {opp['upvotes']} | {Colors.OKCYAN}Comments:{Colors.ENDC} {opp['comments']}")
            print(f"{Colors.OKCYAN}Strategy:{Colors.ENDC} {opp['engagement_strategy']}")
            print(f"{Colors.OKCYAN}URL:{Colors.ENDC} {opp['url']}")
            print()
    
    def _generate_summary_report(self, filename: str, opportunities: List[Dict]):
        """Generate summary report file."""
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write("REDDIT MONITOR EXECUTION SUMMARY\n")
            f.write("="*80 + "\n\n")
            
            f.write(f"Execution Date: {self.state['start_time'].strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Execution Time: {sum(self.state['execution_times'].values()):.1f}s\n\n")
            
            f.write("STAGE EXECUTION TIMES:\n")
            for stage, duration in self.state['execution_times'].items():
                f.write(f"  {stage}: {duration:.1f}s\n")
            f.write("\n")
            
            f.write("STATISTICS:\n")
            f.write(f"  Total Posts Scraped: {self.state['total_posts_scraped']}\n")
            f.write(f"  Opportunities Identified: {self.state['opportunities_identified']}\n")
            f.write(f"  Average Relevance Score: {self.state['average_relevance_score']:.1f}\n\n")
            
            f.write("TOP SUBREDDITS:\n")
            sorted_subs = sorted(self.state['top_subreddits'].items(), key=lambda x: x[1], reverse=True)
            for sub, count in sorted_subs[:5]:
                f.write(f"  r/{sub}: {count} posts\n")
            f.write("\n")
            
            f.write("TOP OPPORTUNITIES:\n")
            for i, opp in enumerate(opportunities[:5], 1):
                f.write(f"\n{i}. [{opp['relevance_score']}/100] {opp['title']}\n")
                f.write(f"   Subreddit: r/{opp['subreddit']}\n")
                f.write(f"   URL: {opp['url']}\n")
                f.write(f"   Strategy: {opp['engagement_strategy']}\n")
        
        self.log(f"Summary report saved to {filename}", "SUCCESS", Colors.OKGREEN)
    
    def run(self) -> bool:
        """
        Run the complete workflow.
        
        Returns:
            True if all stages completed successfully, False otherwise
        """
        self.log(f"\n{Colors.BOLD}{'='*80}{Colors.ENDC}", "INFO", Colors.HEADER)
        self.log(f"{Colors.BOLD}REDDIT MONITOR LAUNCHER{Colors.ENDC}", "INFO", Colors.HEADER)
        self.log(f"{Colors.BOLD}{'='*80}{Colors.ENDC}", "INFO", Colors.HEADER)
        
        # Check dependencies
        if not self.check_dependencies():
            return False
        
        # Run stages
        stages = [
            self.stage_1_scrape_reddit,
            self.stage_2_analyze_relevance,
            self.stage_3_display_results
        ]
        
        for stage_func in stages:
            if not stage_func():
                self.log(f"\nWorkflow failed at stage: {stage_func.__name__}", "ERROR", Colors.FAIL)
                return False
        
        # Final summary
        self.log(f"\n{Colors.BOLD}{'='*80}{Colors.ENDC}", "INFO", Colors.HEADER)
        self.log(f"{Colors.BOLD}WORKFLOW COMPLETE{Colors.ENDC}", "INFO", Colors.HEADER)
        self.log(f"{Colors.BOLD}{'='*80}{Colors.ENDC}", "INFO", Colors.HEADER)
        
        total_time = sum(self.state['execution_times'].values())
        self.log(f"Total execution time: {total_time:.1f}s", "INFO", Colors.OKGREEN)
        self.log(f"Posts scraped: {self.state['total_posts_scraped']}", "INFO", Colors.OKGREEN)
        self.log(f"Opportunities identified: {self.state['opportunities_identified']}", "INFO", Colors.OKGREEN)
        self.log(f"Average relevance score: {self.state['average_relevance_score']:.1f}", "INFO", Colors.OKGREEN)
        self.log(f"\nResults saved to: {self.output_dir}/", "INFO", Colors.OKGREEN)
        self.log(f"Log file: {self.log_file}", "INFO", Colors.OKGREEN)
        
        return True


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Unified Reddit Monitor Launcher",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run complete workflow (interactive)
  python run_reddit_monitor.py
  
  # Run in silent mode (background)
  python run_reddit_monitor.py --silent
  
  # Use custom configuration
  python run_reddit_monitor.py --config my_config.json
  
  # Custom output directory
  python run_reddit_monitor.py --output my_results
  
  # Skip scraping (use existing data)
  python run_reddit_monitor.py --skip-scrape
        """
    )
    
    parser.add_argument('--silent', '-s', action='store_true', help='Run in silent mode (no console output)')
    parser.add_argument('--config', '-c', type=str, default=None, help='Path to custom configuration file')
    parser.add_argument('--output', '-o', type=str, default='results', help='Output directory for results')
    parser.add_argument('--skip-scrape', action='store_true', help='Skip scraping and use existing data')
    
    args = parser.parse_args()
    
    # Create and run launcher
    launcher = RedditMonitorLauncher(
        silent=args.silent,
        config_file=args.config,
        output_dir=args.output,
        skip_scrape=args.skip_scrape
    )
    
    success = launcher.run()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
