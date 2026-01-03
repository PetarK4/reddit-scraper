#!/usr/bin/env python3
"""
Simple script to update GUI with fresh Reddit data.
Run this whenever you want to refresh the data in the GUI.
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from integrate_with_gui import GUIIntegration


def main():
    """Update GUI with fresh Reddit data."""
    print("=" * 80)
    print("UPDATING GUI WITH FRESH REDDIT DATA")
    print("=" * 80)
    print()
    
    try:
        # Run integration
        integration = GUIIntegration()
        result = integration.run_scraper_and_integrate()
        
        if result['success']:
            print("\n" + "=" * 80)
            print("SUCCESS!")
            print("=" * 80)
            print(f"\nUpdated GUI with {result['gui_posts']} relevant Reddit posts")
            print(f"Data file: {result['gui_file']}")
            print("\nNext steps:")
            print("  1. If GUI is not running, start it with:")
            print("     cd kilo-code-compass-main")
            print("     npm run dev")
            print("  2. Open http://localhost:5173 in your browser")
            print("  3. The GUI will automatically show the new data!")
            print()
            return 0
        else:
            print("\n[ERROR] Integration failed")
            return 1
            
    except Exception as e:
        print(f"\n[ERROR] Failed to update GUI: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
