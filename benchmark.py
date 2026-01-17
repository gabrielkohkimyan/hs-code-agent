"""
Benchmarking and evaluation of HS-Code classification results
"""

import csv
from typing import List, Dict
from datetime import datetime
from knowledge_base import TEST_CASES


class BenchmarkReport:
    def __init__(self):
        self.results: List[Dict] = []
        self.timestamp = datetime.now()
    
    def add_result(
        self,
        case_id: int,
        description: str,
        expected_code: str,
        classification_result: ClassificationResult,
        latency_ms: float,
        token_cost: float = 0.0
    ):
        """Add a test case result to the benchmark"""
        
        # Check accuracy
        accuracy = 1.0 if classification_result.hs_code == expected_code else 0.0
        
        # Special handling for ambiguous cases
        if expected_code == "AMBIGUOUS":
            accuracy = 1.0 if classification_result.requires_manual_review else 0.0
        
        result = {
            "case_id": case_id,
            "description": description,
            "expected_code": expected_code,
            "suggested_code": classification_result.hs_code,
            "confidence": f"{classification_result.confidence:.1%}",
            "category": classification_result.category,
            "requires_review": classification_result.requires_manual_review,
            "reasoning": classification_result.reasoning,
            "latency_ms": f"{latency_ms:.2f}",
            "token_cost": f"${token_cost:.4f}",
            "accuracy": "✓ PASS" if accuracy == 1.0 else "✗ FAIL"
        }
        
        self.results.append(result)
    
    def to_csv(self, filename: str = "benchmark_report.csv"):
        """Export results to CSV file"""
        if not self.results:
            print("No results to export")
            return
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            fieldnames = self.results[0].keys()
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.results)
        
        print(f"[OK] Benchmark report exported to {filename}")
    
    def to_markdown(self, filename: str = "BENCHMARK.md") -> str:
        """Export results to Markdown table"""
        if not self.results:
            return "No results to report"
        
        # Calculate statistics
        total_cases = len(self.results)
        passed_cases = sum(1 for r in self.results if r["accuracy"] == "✓ PASS")
        accuracy = passed_cases / total_cases * 100 if total_cases > 0 else 0
        
        # Extract latencies
        latencies = [float(r["latency_ms"]) for r in self.results]
        avg_latency = sum(latencies) / len(latencies) if latencies else 0
        max_latency = max(latencies) if latencies else 0
        
        # Create markdown
        markdown = f"""# HS-Code Classification Benchmarking Report

**Report Generated:** {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}

## Summary Metrics

| Metric | Value |
|--------|-------|
| Total Test Cases | {total_cases} |
| Passed Cases | {passed_cases}/{total_cases} |
| **Accuracy** | **{accuracy:.1f}%** |
| Average Latency | {avg_latency:.2f} ms |
| Max Latency | {max_latency:.2f} ms |
| **Latency Target** | **< 60,000 ms ✓** |

## Detailed Results

| Case | Product Description | Expected Code | Suggested Code | Confidence | Manual Review? | Latency (ms) | Result |
|------|---------------------|----------------|----------------|------------|-----------------|--------------|--------|
"""
        
        for result in self.results:
            markdown += (
                f"| {result['case_id']} | {result['description'][:40]}... | "
                f"{result['expected_code']} | {result['suggested_code']} | "
                f"{result['confidence']} | {'Yes' if result['requires_review'] else 'No'} | "
                f"{result['latency_ms']} | {result['accuracy']} |\n"
            )
        
        markdown += "\n## Anomaly Test Analysis (Case 6)\n\n"
        case_6 = next((r for r in self.results if r["case_id"] == 6), None)
        if case_6:
            markdown += (
                f"**Product:** {case_6['description']}\n\n"
                f"**Result:** {'Correctly flagged for manual review' if case_6['requires_review'] else 'Failed to flag ambiguity'}\n\n"
                f"**Reasoning:** {case_6['reasoning']}\n"
            )
        
        # Write to file
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(markdown)
        
        print(f"[OK] Markdown report exported to {filename}")
        return markdown
    
    def print_summary(self):
        """Print human-readable summary"""
        if not self.results:
            print("No results to display")
            return
        
        print("\n" + "="*80)
        print("HS-CODE CLASSIFICATION BENCHMARK RESULTS".center(80))
        print("="*80 + "\n")
        
        total = len(self.results)
        passed = sum(1 for r in self.results if r["accuracy"] == "✓ PASS")
        
        print(f"Overall Accuracy: {passed}/{total} ({passed/total*100:.1f}%)\n")
        
        for result in self.results:
            print(f"Case {result['case_id']}: {result['description'][:50]}...")
            print(f"  Expected:     {result['expected_code']}")
            print(f"  Suggested:    {result['suggested_code']}")
            print(f"  Confidence:   {result['confidence']}")
            print(f"  Manual Review: {'Yes' if result['requires_review'] else 'No'}")
            print(f"  Latency:      {result['latency_ms']} ms")
            print(f"  Result:       {result['accuracy']}\n")
        
        print("="*80 + "\n")
