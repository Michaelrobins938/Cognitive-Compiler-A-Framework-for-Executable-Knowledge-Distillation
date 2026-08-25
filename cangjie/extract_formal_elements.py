#!/usr/bin/env python3
"""
Basic formal element extractor for text files.

This script reads a text file and produces a basic formal-elements.md
file with YAML blocks that can be compiled by the Cangjie compiler.

Usage:
    python3 extract_formal_elements.py <text_file> <output_file>
    python3 extract_formal_elements.py --all <collection_dir>
"""

import os
import sys
import yaml
import re
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any


def extract_basic_elements(text: str, source_title: str) -> List[Dict]:
    """
    Extract basic formal elements from text.
    
    This is a simplified extractor that looks for:
    - Paragraphs with key patterns (IF-THEN, BECAUSE, etc.)
    - Structured descriptions
    - Repeated patterns
    """
    elements = []
    
    # Split into paragraphs
    paragraphs = re.split(r'\n\s*\n', text)
    
    for i, para in enumerate(paragraphs):
        para = para.strip()
        if len(para) < 50:  # Skip very short paragraphs
            continue
        
        # Look for patterns that suggest formal elements
        patterns = [
            (r'(?i)\b(therefore|thus|hence|consequently)\b', 'conclusion'),
            (r'(?i)\b(because|since|as|given that)\b', 'mechanism'),
            (r'(?i)\b(if|when|whenever)\b.*\b(then|will|would)\b', 'rule'),
            (r'(?i)\b(system|process|structure|pattern|framework)\b', 'structure'),
            (r'(?i)\b feedback\b', 'feedback'),
            (r'(?i)\b(cycle|loop|iteration)\b', 'cycle'),
        ]
        
        found_patterns = []
        for pattern, ptype in patterns:
            if re.search(pattern, para):
                found_patterns.append(ptype)
        
        if found_patterns:
            # Extract first sentence as title
            title_match = re.match(r'^([^.!?]+[.!?])', para)
            title = title_match.group(1).strip() if title_match else f"Element {i+1}"
            if len(title) > 100:
                title = title[:97] + "..."
            
            # Determine element type
            if 'rule' in found_patterns:
                element_type = 'rule'
            elif 'structure' in found_patterns:
                element_type = 'system'
            elif 'mechanism' in found_patterns:
                element_type = 'mechanism'
            else:
                element_type = 'concept'
            
            element = {
                'id': f's{i+1:02d}',
                'element_type': element_type,
                'title': title,
                'source_chapter': f'Paragraph {i+1}',
                'evidence_type': 'explicit',
                'source_quote': para[:500] + ('...' if len(para) > 500 else ''),
                'extracted_structure': para,
                'formal_family': {
                    'name': f'Extracted {element_type}',
                    'relationship_type': 'structural_isomorphism',
                    'confidence': 'low'
                },
                'invariant': f'Property holds for {title}',
                'tags': found_patterns
            }
            elements.append(element)
    
    return elements


def create_candidates_file(elements: List[Dict], source_title: str, source_slug: str) -> str:
    """Create a candidates markdown file from elements."""
    lines = []
    lines.append("---")
    lines.append("meta:")
    lines.append(f'  book: "{source_title}"')
    lines.append(f'  slug: {source_slug}')
    lines.append("  extractor: formal_elements")
    lines.append("  altitude: A4")
    lines.append("---")
    lines.append("")
    lines.append(f"# Formal Generative Architecture — {source_title}")
    lines.append("")
    lines.append(f"Extracted {len(elements)} basic formal elements from the source text.")
    lines.append("")
    
    for element in elements:
        lines.append(f"## {element['id']}  {element['title']}")
        lines.append("")
        lines.append("```yaml")
        lines.append(yaml.dump([element], default_flow_style=False, allow_unicode=True, sort_keys=False))
        lines.append("```")
        lines.append("")
    
    return "\n".join(lines)


def process_book(book_dir: str) -> Dict:
    """Process a single book directory."""
    book_path = Path(book_dir)
    name = book_path.name
    
    # Find text files
    text_files = []
    for subdir in ['text', 'extracted']:
        subdir_path = book_path / subdir
        if subdir_path.exists():
            text_files.extend(subdir_path.glob('*.txt'))
    
    if not text_files:
        return {"error": f"No text files found in {name}"}
    
    # Read all text
    all_text = []
    for tf in text_files:
        with open(tf, 'r', encoding='utf-8', errors='ignore') as f:
            all_text.append(f.read())
    
    full_text = "\n\n".join(all_text)
    
    # Extract elements
    elements = extract_basic_elements(full_text, name)
    
    if not elements:
        return {"error": f"No elements extracted from {name}"}
    
    # Create candidates directory and file
    candidates_dir = book_path / "candidates"
    candidates_dir.mkdir(exist_ok=True)
    
    slug = name.lower().replace(' ', '_').replace('-', '_')
    candidates_file = candidates_dir / "formal-elements.md"
    
    content = create_candidates_file(elements, name, slug)
    with open(candidates_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return {
        "success": True,
        "book": name,
        "text_files": len(text_files),
        "elements": len(elements),
        "output": str(candidates_file)
    }


def process_all(collection_dir: str):
    """Process all books in collection."""
    collection_path = Path(collection_dir)
    results = []
    
    for book_dir in sorted(collection_path.iterdir()):
        if not book_dir.is_dir() or book_dir.name.startswith('.'):
            continue
        if book_dir.name in ['ODE-Pipeline', '.git', '.github']:
            continue
        
        # Skip books that already have candidates
        candidates_dir = book_dir / "candidates"
        if candidates_dir.exists():
            existing = list(candidates_dir.glob('*.md'))
            if existing:
                print(f"SKIP: {book_dir.name} (already has candidates)")
                continue
        
        print(f"EXTRACTING: {book_dir.name}...")
        result = process_book(str(book_dir))
        results.append(result)
        
        if result.get("success"):
            print(f"  OK: {result['elements']} elements extracted")
        else:
            print(f"  ERROR: {result.get('error')}")
    
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 extract_formal_elements.py <text_file> <output_file>")
        print("       python3 extract_formal_elements.py --all <collection_dir>")
        sys.exit(1)
    
    if sys.argv[1] == "--all":
        if len(sys.argv) < 3:
            print("Usage: python3 extract_formal_elements.py --all <collection_dir>")
            sys.exit(1)
        process_all(sys.argv[2])
    else:
        # Single file mode
        with open(sys.argv[1], 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
        
        elements = extract_basic_elements(text, "Unknown Source")
        output_file = sys.argv[2] if len(sys.argv) > 2 else "formal-elements.md"
        
        content = create_candidates_file(elements, "Unknown Source", "unknown")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Extracted {len(elements)} elements to {output_file}")
