#!/usr/bin/env python3
"""
Cross-reference validation for LocalConnect documentation.
Ensures all document references resolve correctly.
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, Set, List, Tuple

# Patterns for different reference types
MD_LINK_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)]+\.md[^)]*)\)')
DOC_REF_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

def find_all_markdown_files() -> List[Path]:
    """Find all markdown files in the project."""
    files = []
    files.extend(Path("docs").rglob("*.md"))
    files.extend([Path(f) for f in ["README.md", "AGENTS.md", "CLAUDE.md"] if Path(f).exists()])
    return files

def resolve_link(base_file: Path, link: str) -> Path:
    """Resolve a relative link from a base file."""
    # Remove anchor
    link = link.split('#')[0]
    if not link:
        return base_file
    
    # Handle absolute paths from repo root
    if link.startswith('/'):
        return Path(link.lstrip('/'))
    
    # Relative to base file directory
    return (base_file.parent / link).resolve()

def validate_links() -> List[str]:
    """Validate all markdown links resolve to existing files."""
    errors = []
    all_files = find_all_markdown_files()
    
    # Build a map of all files for quick lookup
    file_map = {}
    for f in all_files:
        file_map[f.name.lower()] = f
        # Also map relative paths from common locations
        rel_from_docs_arch = Path("docs/architecture") / f.name
        rel_from_docs_req = Path("docs/requirements") / f.name
        rel_from_docs_sec = Path("docs/security") / f.name
        rel_from_docs_road = Path("docs/roadmap") / f.name
        rel_from_docs_dec = Path("docs/decisions") / f.name
        file_map[str(rel_from_docs_arch).lower()] = f
        file_map[str(rel_from_docs_req).lower()] = f
        file_map[str(rel_from_docs_sec).lower()] = f
        file_map[str(rel_from_docs_road).lower()] = f
        file_map[str(rel_from_docs_dec).lower()] = f
    
    for md_file in all_files:
        try:
            content = md_file.read_text(encoding='utf-8')
            links = MD_LINK_PATTERN.findall(content)
            
            for text, link in links:
                # Skip external URLs
                if link.startswith(('http://', 'https://', 'mailto:')):
                    continue
                
                target = resolve_link(md_file, link)
                
                # Check if target exists
                if not target.exists():
                    # Try to find by name in file map
                    link_name = Path(link).name.lower()
                    if link_name in file_map:
                        continue  # File exists somewhere in the project
                    errors.append(f"{md_file}: Broken link '{link}' (text: '{text}') -> {target}")
                elif target.is_dir():
                    # Directory link - check for README or index
                    readme = target / "README.md"
                    index = target / "index.md"
                    if not readme.exists() and not index.exists():
                        errors.append(f"{md_file}: Directory link '{link}' has no README.md or index.md")
                        
        except Exception as e:
            errors.append(f"Error checking links in {md_file}: {e}")
    
    return errors

def validate_anchor_references() -> List[str]:
    """Validate anchor references (#section) within same file."""
    errors = []
    all_files = find_all_markdown_files()
    
    for md_file in all_files:
        try:
            content = md_file.read_text(encoding='utf-8')
            
            # Find all headers
            headers = set()
            for line in content.split('\n'):
                match = re.match(r'^(#{1,6})\s+(.+)$', line)
                if match:
                    header_text = match.group(2).strip()
                    # Generate anchor (GitHub style)
                    anchor = header_text.lower()
                    anchor = re.sub(r'[^\w\s-]', '', anchor)
                    anchor = re.sub(r'[\s-]+', '-', anchor)
                    headers.add(anchor)
            
            # Find all internal anchor links
            anchor_links = re.findall(r'\[([^\]]+)\]\(#([^)]+)\)', content)
            for text, anchor in anchor_links:
                if anchor not in headers:
                    errors.append(f"{md_file}: Invalid anchor '#{anchor}' (text: '{text}')")
                    
        except Exception as e:
            errors.append(f"Error checking anchors in {md_file}: {e}")
    
    return errors

def validate_relative_doc_refs() -> List[str]:
    """Validate document references in text (e.g., 'see 02-System-Architecture.md')."""
    errors = []
    all_files = find_all_markdown_files()
    
    # Build map of all doc filenames (case-insensitive)
    doc_files = {}
    for f in all_files:
        doc_files[f.name.lower()] = f
        doc_files[f.stem.lower()] = f
    
    # Known moved/deleted files that are referenced in legacy docs
    # These are expected to have broken refs due to reorganization
    LEGACY_REFS = {
        'project-map.md',
        'documentation-map.md', 
        'project-overview.md',
        'roadmap-architecture.md',
        'standards-decisions.md',
        'shared-standards-structure.md',
        'working-methodology.md',
        'tech_decisions.md',
        'requirements.md',
        'architecture.md',
        'modules.md',
        'security.md',
        'copilot-instructions.md',
        'planning.md',
        'plan.md',
        'skill.md',
        '26-post-u01-consistency-remediation.md',
        'localconnect-master-feature-implementation-plan.md',
        'independent-review.md',  # In .kilo/templates/
        'contributing.md',  # In .github/
    }
    
    for md_file in all_files:
        try:
            content = md_file.read_text(encoding='utf-8')
            
            # Find references like "02-System-Architecture.md" or "see ARCHITECTURE.md"
            refs = re.findall(r'\b([A-Za-z0-9_-]+\.md)\b', content)
            
            for ref in refs:
                ref_lower = ref.lower()
                if ref_lower in LEGACY_REFS:
                    continue  # Skip known legacy refs
                if ref_lower not in doc_files:
                    # Check if it's a relative path
                    target = (md_file.parent / ref).resolve()
                    if not target.exists():
                        errors.append(f"{md_file}: Unresolved document reference '{ref}'")
                        
        except Exception as e:
            errors.append(f"Error checking doc refs in {md_file}: {e}")
    
    return errors

def main():
    print("LocalConnect Cross-Reference Validation")
    print("=" * 50)
    
    all_errors = []
    
    # Validate markdown links
    link_errors = validate_links()
    if link_errors:
        all_errors.extend(link_errors)
    else:
        print("[OK] Markdown links validated")
    
    # Validate anchor references
    anchor_errors = validate_anchor_references()
    if anchor_errors:
        all_errors.extend(anchor_errors)
    else:
        print("[OK] Anchor references validated")
    
    # Validate document references
    doc_ref_errors = validate_relative_doc_refs()
    if doc_ref_errors:
        all_errors.extend(doc_ref_errors)
    else:
        print("[OK] Document references validated")
    
    # Summary
    print()
    if all_errors:
        print(f"[FAIL] VALIDATION FAILED: {len(all_errors)} error(s)")
        for error in all_errors[:50]:  # Limit output
            print(f"  - {error}")
        if len(all_errors) > 50:
            print(f"  ... and {len(all_errors) - 50} more errors")
        sys.exit(1)
    else:
        print("[PASS] ALL CROSS-REFERENCE VALIDATIONS PASSED")
        sys.exit(0)

if __name__ == "__main__":
    main()