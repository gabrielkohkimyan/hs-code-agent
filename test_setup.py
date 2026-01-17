"""
Quick test script to validate the setup without requiring Google API key
"""

import sys
from knowledge_base import HISTORICAL_KNOWLEDGE_BASE, TEST_CASES

def test_knowledge_base():
    """Test that knowledge base loads correctly"""
    print("Testing Knowledge Base...")
    assert len(HISTORICAL_KNOWLEDGE_BASE) == 10, "Should have 10 historical entries"
    print(f"  ✓ Loaded {len(HISTORICAL_KNOWLEDGE_BASE)} historical HS-codes")
    
    # Verify structure
    for entry in HISTORICAL_KNOWLEDGE_BASE:
        assert "description" in entry
        assert "hs_code" in entry
        assert "category" in entry
        assert "details" in entry
    print("  ✓ All entries have required fields")
    
    # Show sample
    print(f"\n  Sample entry:")
    entry = HISTORICAL_KNOWLEDGE_BASE[0]
    print(f"    Description: {entry['description']}")
    print(f"    HS Code: {entry['hs_code']}")
    print(f"    Category: {entry['category']}")


def test_test_cases():
    """Test that test cases load correctly"""
    print("\nTesting Test Cases...")
    assert len(TEST_CASES) == 6, "Should have 6 test cases"
    print(f"  ✓ Loaded {len(TEST_CASES)} test cases")
    
    # Verify structure
    for case in TEST_CASES:
        assert "case_id" in case
        assert "description" in case
        assert "expected_code" in case
        assert "category" in case
    print("  ✓ All test cases have required fields")
    
    # Show anomaly test
    anomaly = next(c for c in TEST_CASES if c["case_id"] == 6)
    print(f"\n  Anomaly Test (Case 6):")
    print(f"    Description: {anomaly['description']}")
    print(f"    Expected: {anomaly['expected_code']}")
    print(f"    Note: {anomaly.get('note', 'N/A')}")


def test_imports():
    """Test that all required packages are installed"""
    print("\nTesting Package Imports...")
    
    packages = {
        "chromadb": "ChromaDB",
        "langchain": "LangChain",
        "pydantic": "Pydantic",
        "dotenv": "python-dotenv"
    }
    
    for package, name in packages.items():
        try:
            __import__(package)
            print(f"  ✓ {name}")
        except ImportError as e:
            print(f"  ✗ {name}: {e}")
            return False
    
    return True


if __name__ == "__main__":
    print("="*60)
    print("HS-CODE AGENT - SETUP VALIDATION")
    print("="*60 + "\n")
    
    try:
        test_knowledge_base()
        test_test_cases()
        all_imported = test_imports()
        
        if all_imported:
            print("\n" + "="*60)
            print("✓ Setup validation PASSED".center(60))
            print("="*60)
            print("\nNext steps:")
            print("1. Copy .env.example to .env")
            print("2. Add your Google API key to .env")
            print("3. Run: python main.py")
            sys.exit(0)
        else:
            print("\n✗ Some packages are missing")
            sys.exit(1)
    
    except Exception as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)
