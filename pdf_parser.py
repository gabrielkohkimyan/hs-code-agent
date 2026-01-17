"""
Singapore Trade Classification PDF Parser
Extracts HS codes and product descriptions from Singapore customs document
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import List, Dict, Tuple, Optional


class PDFParser:
    """Parse Singapore Trade Classification PDF"""
    
    def __init__(self, pdf_path: str):
        """Initialize parser with PDF path"""
        self.pdf_path = pdf_path
        self.raw_text = None
        self.extracted_entries = []
        
    def extract_text(self) -> bool:
        """Extract text from PDF using available library"""
        try:
            import pdfplumber
            print(f"[INFO] Using pdfplumber to extract text...")
            
            with pdfplumber.open(self.pdf_path) as pdf:
                full_text = ""
                for i, page in enumerate(pdf.pages, 1):
                    text = page.extract_text()
                    if text:
                        full_text += f"\n--- PAGE {i} ---\n{text}"
                    if i % 50 == 0:
                        print(f"  Processed {i}/{len(pdf.pages)} pages...")
                
                self.raw_text = full_text
                print(f"[OK] Extracted text from {len(pdf.pages)} pages")
                return True
                
        except ImportError:
            print("[ERROR] pdfplumber not installed. Try alternative method...")
            return self._extract_with_pypdf()
    
    def _extract_with_pypdf(self) -> bool:
        """Fallback: Use PyPDF2 if pdfplumber unavailable"""
        try:
            from PyPDF2 import PdfReader
            print("[INFO] Using PyPDF2 to extract text...")
            
            reader = PdfReader(self.pdf_path)
            full_text = ""
            for i, page in enumerate(reader.pages, 1):
                text = page.extract_text()
                if text:
                    full_text += f"\n--- PAGE {i} ---\n{text}"
                if i % 50 == 0:
                    print(f"  Processed {i}/{len(reader.pages)} pages...")
            
            self.raw_text = full_text
            print(f"[OK] Extracted text from {len(reader.pages)} pages")
            return True
            
        except ImportError:
            print("[ERROR] Neither pdfplumber nor PyPDF2 available")
            print("[HELP] Install with: pip install pdfplumber PyPDF2")
            return False
    
    def parse_hs_codes(self) -> List[Dict]:
        """
        Parse HS codes from extracted text
        Looks for patterns: XXXX.XX.XX (standard HS format)
        """
        if not self.raw_text:
            raise ValueError("Text not extracted yet. Call extract_text() first.")
        
        print("\n[INFO] Parsing HS codes from extracted text...")
        
        # Pattern for HS code: XXXX.XX.XX or 8-digit number
        hs_pattern = r'\d{4}\.\d{2}\.\d{2}|\d{8}'
        matches = re.findall(hs_pattern, self.raw_text)
        
        unique_codes = set(matches)
        print(f"[OK] Found {len(unique_codes)} unique HS codes")
        
        return sorted(list(unique_codes))
    
    def extract_hs_entries(self) -> List[Dict]:
        """
        Extract HS code entries with descriptions
        Parses text structure: HS Code | Description | Details
        """
        if not self.raw_text:
            raise ValueError("Text not extracted yet. Call extract_text() first.")
        
        print("\n[INFO] Extracting HS entries with descriptions...")
        
        entries = []
        
        # Split by page to maintain structure
        pages = self.raw_text.split("--- PAGE")
        
        for page_num, page_text in enumerate(pages, 1):
            # Look for HS code patterns with following description
            # Pattern: XXXX.XX.XX followed by text until next code
            pattern = r'(\d{4}\.\d{2}\.\d{2})\s+([^\d]*?)(?=\d{4}\.\d{2}\.\d{2}|$)'
            
            matches = re.finditer(pattern, page_text, re.DOTALL)
            
            for match in matches:
                hs_code = match.group(1)
                description = match.group(2).strip()
                
                # Clean description: remove extra whitespace, newlines
                description = ' '.join(description.split())
                
                # Skip very short descriptions (likely noise)
                if len(description) > 10:
                    entries.append({
                        'hs_code': hs_code,
                        'description': description[:200],  # Limit length
                        'page': page_num,
                        'source': 'Singapore Trade Classification 2022'
                    })
        
        self.extracted_entries = entries
        print(f"[OK] Extracted {len(entries)} HS code entries with descriptions")
        return entries
    
    def categorize_entries(self, entries: List[Dict]) -> List[Dict]:
        """
        Categorize HS codes by their first 2 digits (chapter)
        """
        print("\n[INFO] Categorizing entries by HS chapter...")
        
        categories = {
            '01-05': 'Animal Products',
            '06-15': 'Vegetable Products',
            '16-24': 'Foodstuffs',
            '25-27': 'Mineral Products',
            '28-38': 'Chemicals & Plastics',
            '39-40': 'Plastics & Rubber',
            '41-43': 'Hides & Skins',
            '44-49': 'Wood & Paper',
            '50-63': 'Textiles',
            '64-67': 'Footwear & Headwear',
            '68-71': 'Stone, Glass, Ceramics',
            '72-83': 'Metals',
            '84-85': 'Machinery & Electrical',
            '86-89': 'Transportation',
            '90-97': 'Precision & Miscellaneous'
        }
        
        categorized = []
        for entry in entries:
            code_prefix = int(entry['hs_code'][:2])
            
            # Find category
            category = 'Other'
            for range_str, cat_name in categories.items():
                start, end = map(int, range_str.split('-'))
                if start <= code_prefix <= end:
                    category = cat_name
                    break
            
            entry['category'] = category
            categorized.append(entry)
        
        # Count by category
        by_cat = {}
        for entry in categorized:
            cat = entry['category']
            by_cat[cat] = by_cat.get(cat, 0) + 1
        
        print("\n  Entries by category:")
        for cat, count in sorted(by_cat.items(), key=lambda x: x[1], reverse=True):
            print(f"    {cat}: {count}")
        
        return categorized
    
    def save_to_json(self, entries: List[Dict], output_file: str = "extracted_hs_codes.json"):
        """Save extracted entries to JSON"""
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(entries, f, indent=2, ensure_ascii=False)
        print(f"\n[OK] Saved {len(entries)} entries to {output_file}")
    
    def generate_knowledge_base_code(self, entries: List[Dict], output_file: str = "extracted_kb.py"):
        """
        Generate Python code that can be added to knowledge_base.py
        """
        print(f"\n[INFO] Generating Python code for knowledge base...")
        
        # Select diverse, high-quality entries
        # Prioritize entries with longer descriptions and different categories
        selected = self._select_best_entries(entries, count=50)
        
        code = "# Extracted from Singapore Trade Classification 2022 (655 pages)\n"
        code += "# Generated by pdf_parser.py\n"
        code += "# Add these entries to HISTORICAL_KNOWLEDGE_BASE in knowledge_base.py\n\n"
        code += "SINGAPORE_TRADE_ENTRIES = [\n"
        
        for entry in selected:
            code += f"""    {{
        "description": "{entry['description'].replace('"', '\\"')}",
        "hs_code": "{entry['hs_code']}",
        "category": "{entry['category']}",
        "details": "Singapore Trade Classification 2022 (Page {entry['page']})"
    }},
"""
        
        code += "]\n"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(code)
        
        print(f"[OK] Generated Python code with {len(selected)} entries in {output_file}")
        print(f"[INFO] Add this code to knowledge_base.py to expand your knowledge base")
        
        return selected
    
    def _select_best_entries(self, entries: List[Dict], count: int = 50) -> List[Dict]:
        """
        Select diverse, high-quality entries
        Prefer: different categories, longer descriptions, realistic content
        """
        # Filter out entries with very short descriptions
        filtered = [e for e in entries if len(e.get('description', '')) > 30]
        
        # Sort by description length (longer = more detailed)
        sorted_entries = sorted(filtered, key=lambda x: len(x.get('description', '')), reverse=True)
        
        # Select top entries ensuring diversity across categories
        selected = []
        by_category = {}
        
        for entry in sorted_entries:
            cat = entry['category']
            cat_count = by_category.get(cat, 0)
            
            # Limit entries per category to ensure diversity
            if cat_count < (count // 8 + 2):  # Rough distribution across categories
                selected.append(entry)
                by_category[cat] = cat_count + 1
            
            if len(selected) >= count:
                break
        
        return selected


def main():
    """Main execution"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Parse Singapore Trade Classification PDF for HS codes"
    )
    parser.add_argument('pdf_file', help='Path to PDF file')
    parser.add_argument('--json', action='store_true', help='Save to JSON')
    parser.add_argument('--code', action='store_true', help='Generate Python code')
    parser.add_argument('--all', action='store_true', help='Do everything (JSON + code)')
    
    args = parser.parse_args()
    
    # Check if file exists
    if not os.path.exists(args.pdf_file):
        print(f"[ERROR] File not found: {args.pdf_file}")
        sys.exit(1)
    
    print("="*70)
    print("SINGAPORE TRADE CLASSIFICATION PDF PARSER")
    print("="*70)
    
    # Initialize parser
    pdf = PDFParser(args.pdf_file)
    
    # Step 1: Extract text
    if not pdf.extract_text():
        sys.exit(1)
    
    # Step 2: Extract entries
    entries = pdf.extract_hs_entries()
    
    # Step 3: Categorize
    entries = pdf.categorize_entries(entries)
    
    # Step 4: Output
    if args.json or args.all:
        pdf.save_to_json(entries)
    
    if args.code or args.all:
        pdf.generate_knowledge_base_code(entries)
    
    if not args.json and not args.code:
        # Default: just show summary
        print("\n" + "="*70)
        print("EXTRACTION COMPLETE")
        print("="*70)
        print(f"\nTotal entries extracted: {len(entries)}")
        print("\nUsage:")
        print("  python pdf_parser.py <pdf_file> --json     # Save to JSON")
        print("  python pdf_parser.py <pdf_file> --code     # Generate Python code")
        print("  python pdf_parser.py <pdf_file> --all      # Do both")
    
    print("\n[OK] Done!")


if __name__ == "__main__":
    main()
