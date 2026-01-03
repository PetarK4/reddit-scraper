#!/usr/bin/env python3
"""
Reddit Data Merger - Subtask 4
Comprehensive deduplication and merging system for Reddit content data.

This script merges Reddit data from multiple sources while avoiding duplicates
and keeping the highest-scored versions of content.
"""

import json
import hashlib
import re
from datetime import datetime
from typing import Dict, List, Any, Set, Tuple, Optional
from urllib.parse import urlparse, urljoin
import difflib
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ContentItem:
    """Represents a single piece of Reddit content (post or comment)"""
    content_id: str
    content_type: str  # 'post' or 'comment'
    url: str
    clean_url: str
    title: str
    content: str
    author: str
    subreddit: str
    created_date: str
    score: int
    relevance_score: Optional[float] = None
    priority_level: Optional[str] = None
    engagement_potential: Optional[float] = None
    source_file: str = ""
    original_data: Optional[Dict] = None
    extraction_info: Optional[Dict] = None
    provenance: List[str] = None
    
    def __post_init__(self):
        if self.provenance is None:
            self.provenance = []


class RedditDataMerger:
    """Main class for deduplicating and merging Reddit content data"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.content_items: List[ContentItem] = []
        self.duplicate_groups: List[List[ContentItem]] = []
        self.merge_statistics: Dict[str, Any] = {}
        
        # Deduplication thresholds
        self.content_similarity_threshold = 0.85
        self.title_similarity_threshold = 0.90
        
    def load_all_reddit_data(self) -> Dict[str, Any]:
        """Load all Reddit data files from the data directory"""
        data_files = {
            'scored_content': self.data_dir / 'reddit_scored_content.json',
            'extracted_content': self.data_dir / 'reddit_content_extracted.json',
            'collected_links': self.data_dir / 'reddit_links_collected.json',
            'test_reddit': self.data_dir / 'test_real_reddit.json'
        }
        
        loaded_data = {}
        for name, file_path in data_files.items():
            if file_path.exists():
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        loaded_data[name] = json.load(f)
                    print(f"[OK] Loaded {name}: {file_path}")
                except Exception as e:
                    print(f"[ERROR] Failed to load {name}: {e}")
                    loaded_data[name] = {}
            else:
                print(f"[WARNING] File not found: {file_path}")
                loaded_data[name] = {}
        
        return loaded_data
    
    def extract_content_from_scored_data(self, scored_data: Dict[str, Any]) -> List[ContentItem]:
        """Extract content items from the scored content data"""
        items = []
        
        if 'scored_content' not in scored_data:
            return items
            
        scored_content = scored_data['scored_content']
        
        # Process main scored content
        for item in scored_content.get('scored_content', []):
            content_type = item.get('content_type', 'post')
            original_data = item.get('original_data', {})
            scoring = item.get('relevance_scoring', {})
            
            if content_type == 'post':
                post_data = original_data.get('post', {})
                extraction_info = original_data.get('extraction_info', {})
                
                item_obj = ContentItem(
                    content_id=post_data.get('url', ''),
                    content_type='post',
                    url=post_data.get('url', ''),
                    clean_url=extraction_info.get('clean_url', ''),
                    title=post_data.get('title', ''),
                    content=post_data.get('content', ''),
                    author=post_data.get('author', ''),
                    subreddit=post_data.get('subreddit', ''),
                    created_date=post_data.get('created_date', ''),
                    score=post_data.get('score', 0),
                    relevance_score=scoring.get('relevance_score'),
                    priority_level=scoring.get('priority_level'),
                    engagement_potential=item.get('engagement_potential'),
                    source_file='reddit_scored_content.json',
                    original_data=original_data,
                    extraction_info=extraction_info,
                    provenance=['subtask_3_scored']
                )
                items.append(item_obj)
                
            elif content_type == 'comment':
                comment_data = original_data
                
                item_obj = ContentItem(
                    content_id=comment_data.get('permalink', ''),
                    content_type='comment',
                    url=comment_data.get('permalink', ''),
                    clean_url=comment_data.get('permalink', ''),
                    title=item.get('parent_post_title', ''),
                    content=comment_data.get('body', ''),
                    author=comment_data.get('author', ''),
                    subreddit=comment_data.get('subreddit', ''),
                    created_date=comment_data.get('created_date', ''),
                    score=comment_data.get('score', 0),
                    relevance_score=scoring.get('relevance_score'),
                    priority_level=scoring.get('priority_level'),
                    engagement_potential=item.get('engagement_potential'),
                    source_file='reddit_scored_content.json',
                    original_data=original_data,
                    provenance=['subtask_3_scored']
                )
                items.append(item_obj)
        
        print(f"[EXTRACTION] Extracted {len(items)} items from scored content")
        return items
    
    def extract_content_from_links_data(self, links_data: Dict[str, Any]) -> List[ContentItem]:
        """Extract content items from collected links data"""
        items = []
        
        if 'posts' not in links_data:
            return items
            
        for post in links_data['posts']:
            item_obj = ContentItem(
                content_id=post.get('url', ''),
                content_type='post',
                url=post.get('url', ''),
                clean_url=self._clean_url(post.get('url', '')),
                title=post.get('title', ''),
                content=post.get('content', ''),
                author='unknown',  # Not available in links data
                subreddit=post.get('subreddit', ''),
                created_date=post.get('time_posted', ''),
                score=post.get('score', 0),
                source_file='reddit_links_collected.json',
                provenance=['subtask_2_collected']
            )
            items.append(item_obj)
        
        print(f"[EXTRACTION] Extracted {len(items)} items from links data")
        return items
    
    def extract_content_from_test_data(self, test_data: Dict[str, Any]) -> List[ContentItem]:
        """Extract content items from test Reddit data"""
        items = []
        
        if 'posts' not in test_data:
            return items
            
        for post in test_data['posts']:
            item_obj = ContentItem(
                content_id=post.get('url', ''),
                content_type='post',
                url=post.get('url', ''),
                clean_url=self._clean_url(post.get('url', '')),
                title=post.get('title', ''),
                content=post.get('content', ''),
                author='unknown',  # Not available in test data
                subreddit=post.get('subreddit', ''),
                created_date=post.get('time_posted', ''),
                score=post.get('score', 0),
                source_file='test_real_reddit.json',
                provenance=['test_data']
            )
            items.append(item_obj)
        
        print(f"[EXTRACTION] Extracted {len(items)} items from test data")
        return items
    
    def _clean_url(self, url: str) -> str:
        """Clean and normalize URL for comparison"""
        if not url:
            return ""
        
        # Parse URL and normalize
        parsed = urlparse(url)
        clean_url = f"{parsed.netloc}{parsed.path}"
        clean_url = re.sub(r'/+', '/', clean_url)  # Remove multiple slashes
        clean_url = clean_url.rstrip('/')  # Remove trailing slash
        
        return clean_url
    
    def _generate_content_hash(self, content: str, title: str = "") -> str:
        """Generate a hash for content deduplication"""
        # Combine title and content for hashing
        combined_text = f"{title} {content}".lower().strip()
        # Remove extra whitespace and normalize
        combined_text = re.sub(r'\s+', ' ', combined_text)
        return hashlib.md5(combined_text.encode('utf-8')).hexdigest()
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two text strings"""
        if not text1 or not text2:
            return 0.0
        
        # Use difflib for similarity calculation
        return difflib.SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    def find_exact_duplicates(self) -> List[List[ContentItem]]:
        """Find exact duplicates based on URLs and content hashes"""
        url_groups: Dict[str, List[ContentItem]] = {}
        hash_groups: Dict[str, List[ContentItem]] = {}
        
        for item in self.content_items:
            # Group by clean URL
            clean_url = item.clean_url
            if clean_url:
                if clean_url not in url_groups:
                    url_groups[clean_url] = []
                url_groups[clean_url].append(item)
            
            # Group by content hash
            content_hash = self._generate_content_hash(item.content, item.title)
            if content_hash not in hash_groups:
                hash_groups[content_hash] = []
            hash_groups[content_hash].append(item)
        
        # Find groups with multiple items (duplicates)
        duplicate_groups = []
        
        # URL-based duplicates
        for url, group in url_groups.items():
            if len(group) > 1:
                duplicate_groups.append(group)
        
        # Content hash-based duplicates (that aren't already captured by URL)
        for content_hash, group in hash_groups.items():
            if len(group) > 1:
                # Check if this group is already captured by URL duplicates
                already_grouped = False
                for existing_group in duplicate_groups:
                    if any(item in existing_group for item in group):
                        already_grouped = True
                        break
                
                if not already_grouped:
                    duplicate_groups.append(group)
        
        return duplicate_groups
    
    def find_near_duplicates(self) -> List[List[ContentItem]]:
        """Find near-duplicates based on content similarity"""
        near_duplicate_groups = []
        
        # Compare all pairs of items
        for i, item1 in enumerate(self.content_items):
            similar_items = [item1]  # Start with the item itself
            
            for j, item2 in enumerate(self.content_items[i+1:], i+1):
                # Skip if already in a duplicate group
                if any(item2 in group for group in self.duplicate_groups + near_duplicate_groups):
                    continue
                
                # Calculate content similarity
                content_sim = self._calculate_similarity(item1.content, item2.content)
                title_sim = self._calculate_similarity(item1.title, item2.title)
                
                # Consider as near-duplicate if content or title is similar enough
                if (content_sim >= self.content_similarity_threshold or 
                    title_sim >= self.title_similarity_threshold):
                    similar_items.append(item2)
            
            # If we found near-duplicates, add the group
            if len(similar_items) > 1:
                near_duplicate_groups.append(similar_items)
        
        return near_duplicate_groups
    
    def merge_duplicate_group(self, group: List[ContentItem]) -> ContentItem:
        """Merge a group of duplicate items, keeping the highest-scored version"""
        if not group:
            return None
        
        if len(group) == 1:
            return group[0]
        
        # Sort by relevance score (primary) and then by Reddit score (secondary)
        def sort_key(item):
            relevance = item.relevance_score or 0
            reddit_score = item.score or 0
            return (relevance, reddit_score)
        
        # Get the best item (highest scores)
        best_item = max(group, key=sort_key)
        
        # Merge metadata from all items
        all_provenance = []
        all_source_files = set()
        
        for item in group:
            all_provenance.extend(item.provenance)
            all_source_files.add(item.source_file)
            
            # If this item has better data in some fields, update the best item
            if not best_item.title and item.title:
                best_item.title = item.title
            if not best_item.content and item.content:
                best_item.content = item.content
            if not best_item.author or best_item.author == 'unknown':
                best_item.author = item.author
            if not best_item.created_date and item.created_date:
                best_item.created_date = item.created_date
        
        # Update provenance and source info
        best_item.provenance = list(set(all_provenance))  # Remove duplicates
        best_item.source_file = ', '.join(sorted(all_source_files))
        
        return best_item
    
    def perform_deduplication(self):
        """Perform the complete deduplication process"""
        print("\n[DEDUPLICATION] Starting deduplication process...")
        
        # Find exact duplicates
        print("[DEDUPLICATION] Finding exact duplicates...")
        exact_duplicates = self.find_exact_duplicates()
        print(f"[DEDUPLICATION] Found {len(exact_duplicates)} groups of exact duplicates")
        
        self.duplicate_groups.extend(exact_duplicates)
        
        # Find near duplicates
        print("[DEDUPLICATION] Finding near-duplicates...")
        near_duplicates = self.find_near_duplicates()
        print(f"[DEDUPLICATION] Found {len(near_duplicates)} groups of near-duplicates")
        
        self.duplicate_groups.extend(near_duplicates)
        
        # Merge duplicate groups
        print("[DEDUPLICATION] Merging duplicate groups...")
        merged_items = []
        duplicate_count = 0
        
        processed_items = set()
        
        for group in self.duplicate_groups:
            # Skip if any item in group was already processed
            if any(item in processed_items for item in group):
                continue
            
            merged_item = self.merge_duplicate_group(group)
            if merged_item:
                merged_items.append(merged_item)
                processed_items.update(group)
                duplicate_count += len(group) - 1  # Count duplicates (excluding the kept item)
        
        # Add non-duplicate items
        for item in self.content_items:
            if item not in processed_items:
                merged_items.append(item)
        
        self.content_items = merged_items
        
        # Update statistics
        self.merge_statistics.update({
            'total_items_before': len(self.content_items) + duplicate_count,
            'total_items_after': len(self.content_items),
            'duplicate_groups_found': len(self.duplicate_groups),
            'total_duplicates_removed': duplicate_count,
            'deduplication_date': datetime.utcnow().isoformat() + 'Z'
        })
        
        print(f"[DEDUPLICATION] Deduplication complete: {duplicate_count} duplicates removed")
    
    def generate_merge_report(self) -> Dict[str, Any]:
        """Generate comprehensive merge report"""
        report = {
            'merge_summary': self.merge_statistics,
            'data_sources': {},
            'quality_metrics': {},
            'duplicate_analysis': {},
            'provenance_tracking': {},
            'content_distribution': {}
        }
        
        # Data sources analysis
        source_counts = {}
        for item in self.content_items:
            source = item.source_file
            source_counts[source] = source_counts.get(source, 0) + 1
        
        report['data_sources'] = {
            'items_by_source': source_counts,
            'total_sources': len(source_counts)
        }
        
        # Quality metrics
        relevance_scores = [item.relevance_score for item in self.content_items if item.relevance_score is not None]
        reddit_scores = [item.score for item in self.content_items]
        
        if relevance_scores:
            report['quality_metrics']['relevance_score_stats'] = {
                'min': min(relevance_scores),
                'max': max(relevance_scores),
                'avg': sum(relevance_scores) / len(relevance_scores),
                'high_value_count': len([s for s in relevance_scores if s >= 70])
            }
        
        if reddit_scores:
            report['quality_metrics']['reddit_score_stats'] = {
                'min': min(reddit_scores),
                'max': max(reddit_scores),
                'avg': sum(reddit_scores) / len(reddit_scores)
            }
        
        # Duplicate analysis
        report['duplicate_analysis'] = {
            'total_duplicate_groups': len(self.duplicate_groups),
            'duplicate_group_sizes': [len(group) for group in self.duplicate_groups],
            'largest_duplicate_group': max(len(group) for group in self.duplicate_groups) if self.duplicate_groups else 0
        }
        
        # Provenance tracking
        all_provenance = []
        for item in self.content_items:
            all_provenance.extend(item.provenance)
        
        provenance_counts = {}
        for prov in all_provenance:
            provenance_counts[prov] = provenance_counts.get(prov, 0) + 1
        
        report['provenance_tracking'] = {
            'provenance_sources': provenance_counts,
            'items_with_multiple_provenance': len([item for item in self.content_items if len(item.provenance) > 1])
        }
        
        # Content distribution
        content_types = {}
        subreddits = {}
        priority_levels = {}
        
        for item in self.content_items:
            # Content type distribution
            ct = item.content_type
            content_types[ct] = content_types.get(ct, 0) + 1
            
            # Subreddit distribution
            sr = item.subreddit
            if sr:
                subreddits[sr] = subreddits.get(sr, 0) + 1
            
            # Priority level distribution
            pl = item.priority_level
            if pl:
                priority_levels[pl] = priority_levels.get(pl, 0) + 1
        
        report['content_distribution'] = {
            'content_types': content_types,
            'subreddits': dict(sorted(subreddits.items(), key=lambda x: x[1], reverse=True)[:10]),
            'priority_levels': priority_levels
        }
        
        return report
    
    def save_merged_data(self, output_file: str = 'data/reddit_final_unique_content.json'):
        """Save the merged and deduplicated data"""
        output_path = self.data_dir / output_file
        
        # Prepare output data structure
        output_data = {
            'merge_info': {
                'merge_date': datetime.utcnow().isoformat() + 'Z',
                'merge_version': '1.0.0',
                'deduplication_method': 'Multi-level deduplication with scoring prioritization'
            },
            'merge_statistics': self.merge_statistics,
            'unique_content': [],
            'high_value_content': [],
            'merge_report': self.generate_merge_report()
        }
        
        # Convert ContentItem objects to dictionaries
        for item in self.content_items:
            item_dict = {
                'content_id': item.content_id,
                'content_type': item.content_type,
                'url': item.url,
                'clean_url': item.clean_url,
                'title': item.title,
                'content': item.content,
                'author': item.author,
                'subreddit': item.subreddit,
                'created_date': item.created_date,
                'score': item.score,
                'relevance_score': item.relevance_score,
                'priority_level': item.priority_level,
                'engagement_potential': item.engagement_potential,
                'source_files': item.source_file,
                'provenance': item.provenance,
                'original_data': item.original_data,
                'extraction_info': item.extraction_info
            }
            
            output_data['unique_content'].append(item_dict)
            
            # Add to high-value content if it has a high relevance score
            if item.relevance_score and item.relevance_score >= 70:
                output_data['high_value_content'].append(item_dict)
        
        # Save to file
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        print(f"[OUTPUT] Saved merged data to: {output_path}")
        return output_path
    
    def run_complete_merge(self):
        """Run the complete merge process"""
        print("[MERGE] Starting Reddit Data Merge Process")
        print("=" * 50)
        
        # Load all data
        print("\n[LOADING] Loading data files...")
        all_data = self.load_all_reddit_data()
        
        # Extract content from each source
        print("\n[EXTRACTION] Extracting content from data sources...")
        
        # From scored content (highest priority)
        scored_items = self.extract_content_from_scored_data(all_data)
        self.content_items.extend(scored_items)
        
        # From collected links
        if all_data['collected_links']:
            link_items = self.extract_content_from_links_data(all_data['collected_links'])
            self.content_items.extend(link_items)
        
        # From test data
        if all_data['test_reddit']:
            test_items = self.extract_content_from_test_data(all_data['test_reddit'])
            self.content_items.extend(test_items)
        
        print(f"\n[STATS] Total items loaded: {len(self.content_items)}")
        
        # Perform deduplication
        self.perform_deduplication()
        
        # Save merged data
        output_path = self.save_merged_data()
        
        # Generate and display report
        report = self.generate_merge_report()
        self.print_merge_summary(report)
        
        print(f"\n[COMPLETE] Merge process complete! Final dataset saved to: {output_path}")
        
        return output_path, report
    
    def print_merge_summary(self, report: Dict[str, Any]):
        """Print a summary of the merge results"""
        print("\n[MERGE SUMMARY]")
        print("=" * 30)
        
        stats = report['merge_summary']
        print(f"Items before merge: {stats['total_items_before']}")
        print(f"Items after merge: {stats['total_items_after']}")
        print(f"Duplicates removed: {stats['total_duplicates_removed']}")
        print(f"Duplicate groups found: {stats['duplicate_groups_found']}")
        
        # Data sources
        sources = report['data_sources']['items_by_source']
        print(f"\n📁 Data sources:")
        for source, count in sources.items():
            print(f"  - {source}: {count} items")
        
        # Quality metrics
        if 'relevance_score_stats' in report['quality_metrics']:
            rel_stats = report['quality_metrics']['relevance_score_stats']
            print(f"\n[SCORES] Relevance scores:")
            print(f"  • Average: {rel_stats['avg']:.1f}")
            print(f"  • High-value items (≥70): {rel_stats['high_value_count']}")
        
        # Content distribution
        content_types = report['content_distribution']['content_types']
        print(f"\n📝 Content types:")
        for ct, count in content_types.items():
            print(f"  • {ct}: {count}")
        
        # Top subreddits
        subreddits = report['content_distribution']['subreddits']
        if subreddits:
            print(f"\n[SUBREDDITS] Top subreddits:")
            for sr, count in list(subreddits.items())[:5]:
                print(f"  • r/{sr}: {count}")


def main():
    """Main function to run the Reddit data merger"""
    merger = RedditDataMerger()
    output_path, report = merger.run_complete_merge()
    
    return output_path, report


if __name__ == "__main__":
    main()