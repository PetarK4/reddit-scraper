#!/usr/bin/env python3
"""
Final Dataset Validation Script for Subtask 4
Validates the quality and uniqueness of the merged Reddit content dataset.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Set


class DatasetValidator:
    """Validates the final merged Reddit dataset"""
    
    def __init__(self, dataset_path: str = "data/reddit_final_unique_content.json"):
        self.dataset_path = Path(dataset_path)
        self.dataset = None
        self.validation_results = {}
        
    def load_dataset(self) -> bool:
        """Load the final dataset"""
        try:
            with open(self.dataset_path, 'r', encoding='utf-8') as f:
                self.dataset = json.load(f)
            print(f"[OK] Loaded dataset: {self.dataset_path}")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to load dataset: {e}")
            return False
    
    def validate_uniqueness(self) -> Dict[str, Any]:
        """Validate that all items in the dataset are unique"""
        results = {
            'total_items': 0,
            'unique_urls': 0,
            'unique_content_ids': 0,
            'url_duplicates': [],
            'content_id_duplicates': [],
            'passed': False
        }
        
        if not self.dataset or 'unique_content' not in self.dataset:
            return results
        
        items = self.dataset['unique_content']
        results['total_items'] = len(items)
        
        # Check URL uniqueness
        urls = [item.get('url', '') for item in items]
        unique_urls = set(urls)
        results['unique_urls'] = len(unique_urls)
        
        if len(urls) != len(unique_urls):
            # Find duplicate URLs
            url_counts = {}
            for url in urls:
                url_counts[url] = url_counts.get(url, 0) + 1
            
            results['url_duplicates'] = [(url, count) for url, count in url_counts.items() if count > 1]
        
        # Check content ID uniqueness
        content_ids = [item.get('content_id', '') for item in items]
        unique_content_ids = set(content_ids)
        results['unique_content_ids'] = len(unique_content_ids)
        
        if len(content_ids) != len(unique_content_ids):
            # Find duplicate content IDs
            id_counts = {}
            for cid in content_ids:
                id_counts[cid] = id_counts.get(cid, 0) + 1
            
            results['content_id_duplicates'] = [(cid, count) for cid, count in id_counts.items() if count > 1]
        
        # Validation passes if no duplicates found
        results['passed'] = (
            len(urls) == len(unique_urls) and 
            len(content_ids) == len(unique_content_ids)
        )
        
        return results
    
    def validate_data_quality(self) -> Dict[str, Any]:
        """Validate the quality of data in the dataset"""
        results = {
            'items_with_required_fields': 0,
            'items_with_scoring': 0,
            'items_with_provenance': 0,
            'missing_fields': [],
            'quality_score': 0.0,
            'passed': False
        }
        
        if not self.dataset or 'unique_content' not in self.dataset:
            return results
        
        items = self.dataset['unique_content']
        required_fields = ['content_id', 'url', 'title', 'content', 'subreddit', 'score']
        
        for item in items:
            # Check required fields
            missing = [field for field in required_fields if not item.get(field)]
            if not missing:
                results['items_with_required_fields'] += 1
            
            # Check for scoring data
            if item.get('relevance_score') is not None:
                results['items_with_scoring'] += 1
            
            # Check for provenance
            if item.get('provenance'):
                results['items_with_provenance'] += 1
        
        # Calculate quality score
        total_items = len(items)
        if total_items > 0:
            field_score = results['items_with_required_fields'] / total_items
            scoring_score = results['items_with_scoring'] / total_items
            provenance_score = results['items_with_provenance'] / total_items
            
            results['quality_score'] = (field_score * 0.4 + scoring_score * 0.3 + provenance_score * 0.3) * 100
        
        # Validation passes if quality score >= 80%
        results['passed'] = results['quality_score'] >= 80.0
        
        return results
    
    def validate_merge_statistics(self) -> Dict[str, Any]:
        """Validate the merge statistics"""
        results = {
            'statistics_present': False,
            'reasonable_deduplication': False,
            'source_coverage': False,
            'passed': False
        }
        
        if not self.dataset or 'merge_statistics' not in self.dataset:
            return results
        
        stats = self.dataset['merge_statistics']
        results['statistics_present'] = True
        
        # Check if deduplication results are reasonable
        before = stats.get('total_items_before', 0)
        after = stats.get('total_items_after', 0)
        removed = stats.get('total_duplicates_removed', 0)
        
        if before > 0 and after > 0 and removed >= 0:
            deduplication_rate = removed / before
            # Reasonable if deduplication rate is between 10% and 90%
            results['reasonable_deduplication'] = 0.1 <= deduplication_rate <= 0.9
        
        # Check source coverage
        if 'data_sources' in self.dataset:
            sources = self.dataset['data_sources']['items_by_source']
            results['source_coverage'] = len(sources) >= 2
        
        # Validation passes if all checks pass
        results['passed'] = (
            results['statistics_present'] and 
            results['reasonable_deduplication'] and 
            results['source_coverage']
        )
        
        return results
    
    def validate_high_value_content(self) -> Dict[str, Any]:
        """Validate high-value content selection"""
        results = {
            'high_value_items_present': False,
            'high_value_threshold_correct': False,
            'all_high_value_above_threshold': False,
            'passed': False
        }
        
        if not self.dataset or 'high_value_content' not in self.dataset:
            return results
        
        high_value_items = self.dataset['high_value_content']
        results['high_value_items_present'] = len(high_value_items) > 0
        
        if high_value_items:
            # Check if all high-value items have score >= 70
            all_above_threshold = all(
                item.get('relevance_score', 0) >= 70 
                for item in high_value_items
            )
            results['all_high_value_above_threshold'] = all_above_threshold
            
            # Check threshold consistency (should be 70)
            threshold_correct = all(
                item.get('relevance_score', 0) >= 70 
                for item in high_value_items
            )
            results['high_value_threshold_correct'] = threshold_correct
        
        results['passed'] = (
            results['high_value_items_present'] and 
            results['high_value_threshold_correct'] and 
            results['all_high_value_above_threshold']
        )
        
        return results
    
    def run_full_validation(self) -> Dict[str, Any]:
        """Run all validation checks"""
        print("[VALIDATION] Starting dataset validation...")
        print("=" * 50)
        
        if not self.load_dataset():
            return {'overall_passed': False, 'error': 'Failed to load dataset'}
        
        # Run all validations
        uniqueness_results = self.validate_uniqueness()
        quality_results = self.validate_data_quality()
        statistics_results = self.validate_merge_statistics()
        high_value_results = self.validate_high_value_content()
        
        # Compile results
        validation_results = {
            'validation_timestamp': datetime.utcnow().isoformat() + 'Z',
            'dataset_file': str(self.dataset_path),
            'uniqueness_validation': uniqueness_results,
            'quality_validation': quality_results,
            'statistics_validation': statistics_results,
            'high_value_validation': high_value_results,
            'overall_passed': all([
                uniqueness_results['passed'],
                quality_results['passed'],
                statistics_results['passed'],
                high_value_results['passed']
            ])
        }
        
        self.validation_results = validation_results
        return validation_results
    
    def print_validation_report(self):
        """Print a detailed validation report"""
        if not self.validation_results:
            print("[ERROR] No validation results available. Run validation first.")
            return
        
        results = self.validation_results
        
        print("\n[VALIDATION REPORT]")
        print("=" * 40)
        print(f"Overall Validation: {'PASSED' if results['overall_passed'] else 'FAILED'}")
        print(f"Dataset File: {results['dataset_file']}")
        print(f"Validation Time: {results['validation_timestamp']}")
        
        # Uniqueness validation
        uniq = results['uniqueness_validation']
        print(f"\n[UNIQUENESS] {'PASSED' if uniq['passed'] else 'FAILED'}")
        print(f"  - Total items: {uniq['total_items']}")
        print(f"  - Unique URLs: {uniq['unique_urls']}")
        print(f"  - Unique content IDs: {uniq['unique_content_ids']}")
        if uniq['url_duplicates']:
            print(f"  - URL duplicates found: {len(uniq['url_duplicates'])}")
        if uniq['content_id_duplicates']:
            print(f"  - Content ID duplicates found: {len(uniq['content_id_duplicates'])}")
        
        # Quality validation
        qual = results['quality_validation']
        print(f"\n[QUALITY] {'PASSED' if qual['passed'] else 'FAILED'}")
        print(f"  - Quality score: {qual['quality_score']:.1f}%")
        print(f"  - Items with required fields: {qual['items_with_required_fields']}")
        print(f"  - Items with scoring: {qual['items_with_scoring']}")
        print(f"  - Items with provenance: {qual['items_with_provenance']}")
        
        # Statistics validation
        stats = results['statistics_validation']
        print(f"\n[STATISTICS] {'PASSED' if stats['passed'] else 'FAILED'}")
        print(f"  - Statistics present: {stats['statistics_present']}")
        print(f"  - Reasonable deduplication: {stats['reasonable_deduplication']}")
        print(f"  - Source coverage: {stats['source_coverage']}")
        
        # High-value validation
        hv = results['high_value_validation']
        print(f"\n[HIGH VALUE] {'PASSED' if hv['passed'] else 'FAILED'}")
        print(f"  - High-value items present: {hv['high_value_items_present']}")
        print(f"  - Threshold correct: {hv['high_value_threshold_correct']}")
        print(f"  - All above threshold: {hv['all_high_value_above_threshold']}")
        
        print(f"\n[SUMMARY] Dataset validation completed.")
        print(f"Status: {'READY FOR ACTIONABLE INSIGHTS' if results['overall_passed'] else 'NEEDS ATTENTION'}")


def main():
    """Main validation function"""
    validator = DatasetValidator()
    results = validator.run_full_validation()
    validator.print_validation_report()
    
    return results


if __name__ == "__main__":
    main()