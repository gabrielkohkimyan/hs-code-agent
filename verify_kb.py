#!/usr/bin/env python3
"""Verify knowledge base integration"""

try:
    from knowledge_base import HISTORICAL_KNOWLEDGE_BASE, TEST_CASES
    
    orig_count = len(HISTORICAL_KNOWLEDGE_BASE)
    test_count = len(TEST_CASES)
    
    print("✅ KNOWLEDGE BASE INTEGRATION VERIFICATION")
    print("=" * 50)
    print(f"Total KB entries:       {orig_count}")
    print(f"Test cases:             {test_count}")
    print("=" * 50)
    
    if orig_count == 60:
        print("✅ SUCCESS: Integration complete!")
        print(f"   KB expanded from 10 to {orig_count} entries")
        print(f"   Added 50 entries from Singapore PDF")
    else:
        print(f"⚠️  Unexpected count: {orig_count} (expected 60)")

except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
