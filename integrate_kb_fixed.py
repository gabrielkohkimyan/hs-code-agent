#!/usr/bin/env python3
"""
Properly integrate extracted Singapore Trade entries into knowledge base.
This script reads extracted_kb.py and merges SINGAPORE_TRADE_ENTRIES into knowledge_base.py
"""

import os
import re

def integrate_knowledge_base():
    """Integrate extracted KB into main knowledge base"""
    
    # Read extracted KB
    with open("extracted_kb.py", "r") as f:
        extracted_content = f.read()
    
    # Extract SINGAPORE_TRADE_ENTRIES from extracted_kb.py
    # Find the variable definition
    match = re.search(r'SINGAPORE_TRADE_ENTRIES = \[(.*?)\n\]', extracted_content, re.DOTALL)
    if not match:
        print("[ERROR] Could not find SINGAPORE_TRADE_ENTRIES in extracted_kb.py")
        return False
    
    entries_content = match.group(0)  # Get the full "SINGAPORE_TRADE_ENTRIES = [...]" block
    
    # Read original knowledge base
    with open("knowledge_base.py", "r") as f:
        kb_content = f.read()
    
    # Check if already integrated
    if "SINGAPORE_TRADE_ENTRIES" in kb_content:
        print("[INFO] knowledge_base.py already contains SINGAPORE_TRADE_ENTRIES")
        return True
    
    # Find the pattern for combining HISTORICAL_KNOWLEDGE_BASE
    # Look for the closing ] of HISTORICAL_KNOWLEDGE_BASE and what comes after
    pattern = r'(HISTORICAL_KNOWLEDGE_BASE = \[.*?\])'
    
    match = re.search(pattern, kb_content, re.DOTALL)
    if not match:
        print("[ERROR] Could not find HISTORICAL_KNOWLEDGE_BASE pattern")
        return False
    
    # Change the closing ] to ] + SINGAPORE_TRADE_ENTRIES
    old_pattern = r'(HISTORICAL_KNOWLEDGE_BASE = \[.*?)\]\s*(?=\n\n# === TEST CASES|TEST_CASES)'
    new_content = re.sub(
        old_pattern, 
        r'\1] + SINGAPORE_TRADE_ENTRIES',
        kb_content,
        flags=re.DOTALL
    )
    
    # Now insert SINGAPORE_TRADE_ENTRIES definition right before TEST_CASES
    # Find the TEST_CASES line
    test_cases_pattern = r'(# === TEST CASES.*?\nTEST_CASES)'
    new_content = re.sub(
        test_cases_pattern,
        f'{entries_content}\n\n# === TEST CASES ===\nTEST_CASES',
        new_content,
        flags=re.DOTALL
    )
    
    # Write back
    with open("knowledge_base.py", "w") as f:
        f.write(new_content)
    
    print("[OK] Successfully merged SINGAPORE_TRADE_ENTRIES into knowledge_base.py")
    
    # Verify
    try:
        from importlib import reload
        import knowledge_base as kb_module
        reload(kb_module)
        from knowledge_base import HISTORICAL_KNOWLEDGE_BASE, SINGAPORE_TRADE_ENTRIES, TEST_CASES
        
        orig = len(HISTORICAL_KNOWLEDGE_BASE)
        sg = len(SINGAPORE_TRADE_ENTRIES)
        total = orig + sg
        
        print(f"[OK] Verification successful:")
        print(f"     Original KB: {orig} entries")
        print(f"     Singapore KB: {sg} entries")
        print(f"     Total: {total} entries")
        return True
    except Exception as e:
        print(f"[ERROR] Verification failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("KNOWLEDGE BASE INTEGRATION TOOL (Fixed)")
    print("=" * 60)
    
    success = integrate_knowledge_base()
    
    if success:
        print("[SUCCESS] Knowledge base integration complete!")
    else:
        print("[FAILED] Integration encountered errors")
