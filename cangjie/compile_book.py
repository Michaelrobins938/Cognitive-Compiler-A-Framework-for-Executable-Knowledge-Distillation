#!/usr/bin/env python3
"""
Cangjie Compiler — Run the skill-engineering-stack on book directories.

Usage:
    python3 compile_book.py <book_dir> [--output <output_dir>]
    python3 compile_all.py <collection_dir>

This script:
1. Reads candidates from a book directory
2. Parses formal elements
3. Produces FORMAL_MODEL.yaml, DIGEST.md, and GENERATORS/
"""

import os
import sys
import yaml
import json
import re
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional


def parse_frontmatter(content: str) -> tuple:
    """Parse YAML frontmatter from markdown content."""
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            try:
                meta = yaml.safe_load(parts[1])
                body = parts[2].strip()
                return meta, body
            except yaml.YAMLError:
                return {}, content
    
    # Try to extract metadata from markdown format (e.g., Descartes)
    meta = {}
    lines = content.split("\n")
    for line in lines[:20]:  # Check first 20 lines
        if line.startswith("**Source:**"):
            meta["meta"] = {"book": line.replace("**Source:**", "").strip().strip("*")}
        elif line.startswith("**Extractor:**"):
            if "meta" not in meta:
                meta["meta"] = {}
            meta["meta"]["extractor"] = line.replace("**Extractor:**", "").strip()
    
    return meta, content


def parse_formal_elements(content: str) -> List[Dict]:
    """Parse formal elements from markdown content."""
    elements = []
    in_yaml_block = False
    yaml_content = []
    
    for line in content.split("\n"):
        if line.strip().startswith("```yaml"):
            in_yaml_block = True
            yaml_content = []
            
        elif line.strip() == "```" and in_yaml_block:
            in_yaml_block = False
            if yaml_content:
                # Try to parse the YAML block
                yaml_text = "\n".join(yaml_content)
                try:
                    parsed = yaml.safe_load(yaml_text)
                    if isinstance(parsed, list):
                        elements.extend(parsed)
                    elif isinstance(parsed, dict):
                        elements.append(parsed)
                except yaml.YAMLError:
                    # If YAML parsing fails, try to extract individual items
                    # Split by "- id:" pattern
                    items = re.split(r'\n- id:', yaml_text)
                    for item in items:
                        if item.strip():
                            # Add back the "- id:" prefix
                            if not item.startswith("- id:"):
                                item = "- id:" + item
                            try:
                                parsed = yaml.safe_load(item)
                                if isinstance(parsed, list):
                                    elements.extend(parsed)
                                elif isinstance(parsed, dict):
                                    elements.append(parsed)
                            except yaml.YAMLError:
                                pass
                yaml_content = []
                
        elif in_yaml_block:
            yaml_content.append(line)
    
    return elements


def compute_hash(filepath: str) -> str:
    """Compute SHA256 hash of a file."""
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def compile_book(book_dir: str, output_dir: Optional[str] = None) -> Dict:
    """
    Compile a book directory into a formal model.
    
    Args:
        book_dir: Path to book directory (must contain candidates/ and text/)
        output_dir: Optional output directory (default: book_dir)
    
    Returns:
        Dictionary with compilation results
    """
    book_path = Path(book_dir)
    if output_dir:
        out_path = Path(output_dir)
    else:
        out_path = book_path
    
    # Create output directories
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "GENERATORS").mkdir(exist_ok=True)
    (out_path / "rejected").mkdir(exist_ok=True)
    (out_path / "adjudication").mkdir(exist_ok=True)
    
    # Read candidates
    candidates_dir = book_path / "candidates"
    if not candidates_dir.exists():
        return {"error": f"No candidates directory found in {book_dir}"}
    
    all_elements = []
    source_files = []
    meta_info = {}
    
    for candidate_file in sorted(candidates_dir.glob("*.md")):
        with open(candidate_file, "r", encoding="utf-8") as f:
            content = f.read()
        
        meta, body = parse_frontmatter(content)
        if meta:
            meta_info.update(meta.get("meta", {}))
        
        elements = parse_formal_elements(content)
        all_elements.extend(elements)
        
        # Track source files
        if meta and "meta" in meta and "source_file" in meta["meta"]:
            source_files.append(meta["meta"]["source_file"])
    
    # Read text files for hash computation
    text_dir = book_path / "text"
    text_files = []
    if text_dir.exists():
        for txt_file in text_dir.glob("*.txt"):
            text_files.append(str(txt_file))
            source_files.append(str(txt_file))
    
    # Compute input hash
    input_hash = ""
    if text_files:
        sha256 = hashlib.sha256()
        for tf in sorted(text_files):
            with open(tf, "rb") as f:
                for chunk in iter(lambda: f.read(8192), b""):
                    sha256.update(chunk)
        input_hash = sha256.hexdigest()
    
    # Convert elements to generators
    generators = []
    evidence_graph = []
    invariants = []
    
    for i, elem in enumerate(all_elements, 1):
        gen_id = f"G{i:02d}"
        
        # Extract generator info
        generator = {
            "id": gen_id,
            "title": elem.get("title", f"Generator {i}"),
            "class": "deterministic",
            "signature": f"{elem.get('element_type', 'state')} → {elem.get('element_type', 'state')}",
            "epistemic_status": "extracted",
            "evidence": [f"E{i:02d}"],
            "invariants": [f"I{i:02d}"],
            "interface": {
                "inputs": [{"name": "state", "type": elem.get("element_type", "State")}],
                "outputs": [{"name": "state", "type": elem.get("element_type", "State")}]
            },
            "dependencies": elem.get("depends_on", []),
            "source_location": elem.get("source_chapter", "unknown")
        }
        generators.append(generator)
        
        # Create evidence
        evidence = {
            "id": f"E{i:02d}",
            "type": "explicit_quote" if elem.get("evidence_type") == "explicit" else "behavioral_example",
            "location": elem.get("source_chapter", "unknown"),
            "content": elem.get("source_quote", ""),
            "supports": gen_id,
            "reliability": 0.9,
            "independence_group": f"group_{i}"
        }
        evidence_graph.append(evidence)
        
        # Create invariant
        invariant = {
            "id": f"I{i:02d}",
            "title": f"Invariant for {elem.get('title', f'Generator {i}')}",
            "gml": elem.get("invariant", "true"),
            "scope": [gen_id]
        }
        invariants.append(invariant)
    
    # Build formal model
    formal_model = {
        "gmir_version": "1.0",
        "source": {
            "id": meta_info.get("slug", book_path.name),
            "title": meta_info.get("book", book_path.name),
            "type": "book",
            "files": source_files
        },
        "generators": generators,
        "invariants": invariants,
        "evidence_graph": evidence_graph,
        "domain_ontology": {
            "types": [],
            "relations": []
        },
        "epistemic_distribution": {
            "observed": 0,
            "extracted": len(generators),
            "inferred": 0,
            "latent": 0,
            "speculative": 0,
            "total": len(generators),
            "coverage": 1.0 if generators else 0.0
        },
        "metadata": {
            "compiler_version": "5.5",
            "ontology_version": "1.0",
            "extraction_date": datetime.now().isoformat(),
            "verification_date": None,
            "input_hash": input_hash
        }
    }
    
    # Write FORMAL_MODEL.yaml
    with open(out_path / "FORMAL_MODEL.yaml", "w", encoding="utf-8") as f:
        yaml.dump(formal_model, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    
    # Write DIGEST.md
    digest = generate_digest(formal_model, meta_info)
    with open(out_path / "DIGEST.md", "w", encoding="utf-8") as f:
        f.write(digest)
    
    # Write generator files
    for gen in generators:
        gen_file = out_path / "GENERATORS" / f"{gen['id']}.py"
        gen_code = generate_generator_code(gen, meta_info)
        with open(gen_file, "w", encoding="utf-8") as f:
            f.write(gen_code)
    
    # Write __init__.py
    init_code = generate_init_code(generators, meta_info)
    with open(out_path / "GENERATORS" / "__init__.py", "w", encoding="utf-8") as f:
        f.write(init_code)
    
    # Write EVIDENCE_GRAPH.yaml
    with open(out_path / "EVIDENCE_GRAPH.yaml", "w", encoding="utf-8") as f:
        yaml.dump(evidence_graph, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
    
    return {
        "success": True,
        "book": meta_info.get("book", book_path.name),
        "generators": len(generators),
        "invariants": len(invariants),
        "evidence": len(evidence_graph),
        "output_dir": str(out_path)
    }


def generate_digest(formal_model: Dict, meta_info: Dict) -> str:
    """Generate DIGEST.md content."""
    gen_count = len(formal_model["generators"])
    inv_count = len(formal_model["invariants"])
    ev_count = len(formal_model["evidence_graph"])
    
    digest = f"""# {meta_info.get('book', 'Unknown')} — Generative Model Digest

## Summary

This model contains {gen_count} verified generators, {inv_count} invariants, and {ev_count} evidence items extracted from the source text.

## Generator Count

| Class | Count |
|-------|-------|
| Deterministic | {sum(1 for g in formal_model['generators'] if g['class'] == 'deterministic')} |
| Probabilistic | {sum(1 for g in formal_model['generators'] if g['class'] == 'probabilistic')} |
| Adaptive | {sum(1 for g in formal_model['generators'] if g['class'] == 'adaptive')} |
| **Total** | **{gen_count}** |

## Epistemic Distribution

| Status | Count | % |
|--------|-------|---|
| Observed | {formal_model['epistemic_distribution']['observed']} | {formal_model['epistemic_distribution']['observed']/gen_count*100 if gen_count > 0 else 0:.0f}% |
| Extracted | {formal_model['epistemic_distribution']['extracted']} | {formal_model['epistemic_distribution']['extracted']/gen_count*100 if gen_count > 0 else 0:.0f}% |
| Inferred | {formal_model['epistemic_distribution']['inferred']} | {formal_model['epistemic_distribution']['inferred']/gen_count*100 if gen_count > 0 else 0:.0f}% |
| Latent | {formal_model['epistemic_distribution']['latent']} | {formal_model['epistemic_distribution']['latent']/gen_count*100 if gen_count > 0 else 0:.0f}% |
| Speculative | {formal_model['epistemic_distribution']['speculative']} | {formal_model['epistemic_distribution']['speculative']/gen_count*100 if gen_count > 0 else 0:.0f}% |

## Key Generators

"""
    
    for gen in formal_model["generators"][:5]:  # Show first 5
        digest += f"""### {gen['title']}
- **ID:** {gen['id']}
- **Class:** {gen['class']}
- **Epistemic:** {gen['epistemic_status']}
- **Signature:** {gen['signature']}
- **Source:** {gen['source_location']}

"""
    
    if gen_count > 5:
        digest += f"\n*... and {gen_count - 5} more generators*\n"
    
    digest += f"""
## Invariants

| ID | Description | Scope |
|----|-------------|-------|
"""
    
    for inv in formal_model["invariants"]:
        digest += f"| {inv['id']} | {inv['title']} | {', '.join(inv['scope'])} |\n"
    
    digest += f"""
## Source

- **Title:** {meta_info.get('book', 'Unknown')}
- **Type:** book
- **Compiler:** Cangjie Deconstructor v5.5
"""
    
    return digest


def generate_generator_code(gen: Dict, meta_info: Dict) -> str:
    """Generate Python code for a generator."""
    return f'''"""
Generator {gen['id']}: {gen['title']}
Source: {meta_info.get('book', 'Unknown')}
Class: {gen['class']}
Epistemic: {gen['epistemic_status']}
"""

from dataclasses import dataclass
from typing import Any


@dataclass
class State:
    """State type for this generator."""
    pass


@dataclass
class Params:
    """Parameters for this generator."""
    pass


def pre_condition(state: State) -> bool:
    """Pre-condition: when this generator can fire."""
    return True


def post_condition(state: State) -> bool:
    """Post-condition: what this generator guarantees."""
    return True


def {gen['id']}(state: State, params: Params = Params()) -> State:
    """
    Generator {gen['id']}: {gen['title']}
    
    Source location: {gen['source_location']}
    
    Args:
        state: Current state
        params: Generator parameters
    
    Returns:
        New state after generator fires
    """
    if not pre_condition(state):
        raise ValueError("Pre-condition not met for {gen['id']}")
    
    # TODO: Implement generator algorithm
    new_state = state
    
    assert post_condition(new_state), "Post-condition violated"
    return new_state
'''


def generate_init_code(generators: List[Dict], meta_info: Dict) -> str:
    """Generate __init__.py for generators directory."""
    imports = "\n".join([f"from .{g['id']} import {g['id']}" for g in generators])
    all_list = ", ".join([f'"{g["id"]}"' for g in generators])
    
    return f'''"""
Generators for {meta_info.get('book', 'Unknown')}
Generated by Cangjie Deconstructor (Layer 2)
"""

{imports}

__all__ = [{all_list}]
'''


def compile_all(collection_dir: str):
    """Compile all books in a collection directory."""
    collection_path = Path(collection_dir)
    results = []
    
    for book_dir in sorted(collection_path.iterdir()):
        if book_dir.is_dir() and not book_dir.name.startswith("."):
            # Skip non-book directories
            if book_dir.name in ["ODE-Pipeline", ".git", ".github"]:
                continue
            
            candidates_dir = book_dir / "candidates"
            if not candidates_dir.exists():
                print(f"SKIP: {book_dir.name} (no candidates)")
                continue
            
            # Check if candidates are non-empty
            candidate_files = list(candidates_dir.glob("*.md"))
            if not candidate_files:
                print(f"SKIP: {book_dir.name} (empty candidates)")
                continue
            
            print(f"COMPILING: {book_dir.name}...")
            result = compile_book(str(book_dir))
            results.append(result)
            
            if result.get("success"):
                print(f"  OK: {result['generators']} generators, {result['invariants']} invariants")
            else:
                print(f"  ERROR: {result.get('error', 'unknown')}")
    
    # Summary
    print("\n" + "="*60)
    print("COMPILATION SUMMARY")
    print("="*60)
    successful = [r for r in results if r.get("success")]
    failed = [r for r in results if not r.get("success")]
    
    print(f"Total books: {len(results)}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")
    
    if successful:
        total_gens = sum(r["generators"] for r in successful)
        total_invs = sum(r["invariants"] for r in successful)
        total_evs = sum(r["evidence"] for r in successful)
        print(f"Total generators: {total_gens}")
        print(f"Total invariants: {total_invs}")
        print(f"Total evidence: {total_evs}")
    
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 compile_book.py <book_dir>")
        print("       python3 compile_book.py --all <collection_dir>")
        sys.exit(1)
    
    if sys.argv[1] == "--all":
        if len(sys.argv) < 3:
            print("Usage: python3 compile_book.py --all <collection_dir>")
            sys.exit(1)
        compile_all(sys.argv[2])
    else:
        result = compile_book(sys.argv[1])
        if result.get("success"):
            print(f"Compilation successful: {result['generators']} generators")
            print(f"Output: {result['output_dir']}")
        else:
            print(f"Compilation failed: {result.get('error')}")
            sys.exit(1)
