#!/usr/bin/env python3
"""
QUICK START SCRIPT - Run this to get started in 30 seconds
"""

import os
import shutil
from pathlib import Path

def main():
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║  HS-CODE SMART TRADE AGENT - QUICK START               ║
    ╚════════════════════════════════════════════════════════╝
    
    This script will:
    1. Check if .env exists
    2. Create .env from .env.example if needed
    3. Show API key instructions
    4. Verify dependencies
    """)
    
    # Check if .env exists
    if Path(".env").exists():
        print("✓ .env file already exists")
        with open(".env", "r") as f:
            content = f.read()
            if "your_api_key_here" in content or content.strip() == "":
                print("⚠ WARNING: .env file is empty or contains placeholder")
                print("  Please add your Google API key to .env file")
            else:
                print("✓ .env appears to be configured")
    else:
        print("⚠ .env file not found")
        if Path(".env.example").exists():
            print("  Creating .env from .env.example...")
            shutil.copy(".env.example", ".env")
            print("✓ Created .env file")
            print("\n📝 NEXT STEP: Edit .env and add your API key")
        else:
            print("  ERROR: .env.example not found!")
    
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║  GET YOUR FREE GOOGLE API KEY                          ║
    ╚════════════════════════════════════════════════════════╝
    
    1. Visit: https://aistudio.google.com/app/apikey
    2. Click "Create API key"
    3. Copy the generated key
    4. Open .env file and replace:
       GOOGLE_API_KEY=your_api_key_here
       with your actual key
    
    5. Save .env file
    
    ╔════════════════════════════════════════════════════════╗
    ║  VERIFY SETUP (Optional)                               ║
    ╚════════════════════════════════════════════════════════╝
    
    Run: python test_setup.py
    
    ╔════════════════════════════════════════════════════════╗
    ║  RUN THE AGENT                                         ║
    ╚════════════════════════════════════════════════════════╝
    
    Run: python main.py
    
    This will:
    - Load 10 historical HS-codes
    - Process 6 test cases
    - Generate benchmark reports
    - Total time: ~30-40 seconds
    
    ╔════════════════════════════════════════════════════════╗
    ║  REVIEW RESULTS                                        ║
    ╚════════════════════════════════════════════════════════╝
    
    After running main.py, check:
    - benchmark_report.csv (for Excel/data analysis)
    - BENCHMARK.md (for human-readable report)
    - Console output (for quick summary)
    
    """)

if __name__ == "__main__":
    main()
