"""
Main entry point for HS-Code Classification Agent
"""

import os
import sys
from dotenv import load_dotenv
from vector_store import HSCodeVectorStore
from rag_agent_simple import create_agent
from benchmark import BenchmarkReport
from knowledge_base import TEST_CASES


def main():
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GOOGLE_API_KEY not found in .env file")
        print("Please create a .env file with your Google API key:")
        print("  GOOGLE_API_KEY=your_api_key_here")
        sys.exit(1)
    
    print("="*80)
    print("HS-CODE CLASSIFICATION AGENT - SMART TRADE LOGISTICS".center(80))
    print("="*80 + "\n")
    
    # Initialize vector store
    print("Step 1: Building Vector Store...")
    try:
        vector_store = HSCodeVectorStore()
        vector_store.build_knowledge_base()
        print("[OK] Vector store initialized with knowledge base\n")
    except Exception as e:
        print(f"✗ Error initializing vector store: {e}")
        sys.exit(1)
    
    # Create classification agent
    print("Step 2: Initializing Classification Agent...")
    confidence_threshold = float(os.getenv("CONFIDENCE_THRESHOLD", 0.80))
    agent = create_agent(vector_store, confidence_threshold)
    print("[OK] Agent ready (confidence threshold: {:.0%})\n".format(confidence_threshold))
    
    # Run test cases
    print("Step 3: Running Classification Tests...\n")
    benchmark = BenchmarkReport()
    
    for test_case in TEST_CASES:
        case_id = test_case["case_id"]
        description = test_case["description"]
        expected_code = test_case["expected_code"]
        
        print(f"Processing Case {case_id}...")
        try:
            result, latency = agent.classify(description)
            benchmark.add_result(
                case_id=case_id,
                description=description,
                expected_code=expected_code,
                classification_result=result,
                latency_ms=latency,
                token_cost=0.0  # Would need to calculate based on actual API calls
            )
            print(f"  [OK] Completed in {latency:.2f}ms\n")
        except Exception as e:
            print(f"  ✗ Error: {e}\n")
    
    # Generate reports
    print("Step 4: Generating Benchmark Reports...\n")
    benchmark.print_summary()
    benchmark.to_csv("benchmark_report.csv")
    benchmark.to_markdown("BENCHMARK.md")
    
    print("[OK] Benchmarking complete!")
    print("\nGenerated files:")
    print("  - benchmark_report.csv")
    print("  - BENCHMARK.md")


if __name__ == "__main__":
    main()
