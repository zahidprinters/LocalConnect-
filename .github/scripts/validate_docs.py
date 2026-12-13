#!/usr/bin/env python3
"""
Documentation validation script for LocalConnect.
Validates cross-references, required documents, and consistency.
"""

import os
import re
import sys
from pathlib import Path
from typing import List, Set, Tuple

REQUIRED_DOCS = [
    "docs/architecture/00-Project-Charter-and-Decisions.md",
    "docs/requirements/01-Requirements-and-Product-Specification.md",
    "docs/architecture/02-System-Architecture.md",
    "docs/roadmap/11-Development-Roadmap.md",
    "docs/decisions/decision-register.md",
    "docs/decisions/dependency-register.md",
    "docs/decisions/FEATURE-REGISTER.md",
    "docs/roadmap/M-0-CLOSURE-PLAN.md",
    "docs/security/12-Threat-Model-and-Security-Review.md",
]

DECISION_PATTERN = re.compile(r'D-\d{3}')
FINDING_PATTERN = re.compile(r'F-\d{3}')
FEATURE_PATTERN = re.compile(r'FEAT-\d{3}')
APP_PATTERN = re.compile(r'APP-\d{3}')
ROADMAP_PATTERN = re.compile(r'M-\d{2}')

def check_required_docs() -> List[str]:
    """Verify all required documents exist."""
    missing = []
    for doc in REQUIRED_DOCS:
        if not Path(doc).exists():
            missing.append(doc)
    return missing

def extract_references(content: str) -> Tuple[Set[str], Set[str], Set[str], Set[str], Set[str]]:
    """Extract all cross-reference IDs from content."""
    decisions = set(DECISION_PATTERN.findall(content))
    findings = set(FINDING_PATTERN.findall(content))
    features = set(FEATURE_PATTERN.findall(content))
    apps = set(APP_PATTERN.findall(content))
    roadmap = set(ROADMAP_PATTERN.findall(content))
    return decisions, findings, features, apps, roadmap

def validate_crossrefs() -> List[str]:
    """Validate cross-references across documents."""
    errors = []
    all_decisions = set()
    all_findings = set()
    all_features = set()
    all_apps = set()
    all_roadmap = set()

    # Collect all references from all markdown files
    for md_file in Path("docs").rglob("*.md"):
        try:
            content = md_file.read_text(encoding='utf-8')
            decisions, findings, features, apps, roadmap = extract_references(content)
            all_decisions.update(decisions)
            all_findings.update(findings)
            all_features.update(features)
            all_apps.update(apps)
            all_roadmap.update(roadmap)
        except Exception as e:
            errors.append(f"Error reading {md_file}: {e}")

    # Also check root docs
    for root_doc in ["README.md", "AGENTS.md", "CLAUDE.md"]:
        if Path(root_doc).exists():
            try:
                content = Path(root_doc).read_text(encoding='utf-8')
                decisions, findings, features, apps, roadmap = extract_references(content)
                all_decisions.update(decisions)
                all_findings.update(findings)
                all_features.update(features)
                all_apps.update(apps)
                all_roadmap.update(roadmap)
            except Exception as e:
                errors.append(f"Error reading {root_doc}: {e}")

    # Check decision register for defined decisions
    defined_decisions = set()
    if Path("docs/decisions/decision-register.md").exists():
        content = Path("docs/decisions/decision-register.md").read_text(encoding='utf-8')
        defined_decisions = set(DECISION_PATTERN.findall(content))

    # Check closure plan for defined findings
    defined_findings = set()
    if Path("docs/roadmap/M-0-CLOSURE-PLAN.md").exists():
        content = Path("docs/roadmap/M-0-CLOSURE-PLAN.md").read_text(encoding='utf-8')
        defined_findings = set(FINDING_PATTERN.findall(content))

    # Check feature register for defined features
    defined_features = set()
    if Path("docs/decisions/FEATURE-REGISTER.md").exists():
        content = Path("docs/decisions/FEATURE-REGISTER.md").read_text(encoding='utf-8')
        defined_features = set(FEATURE_PATTERN.findall(content))

    # Validate: all referenced decisions should be defined
    for decision in sorted(all_decisions):
        if decision not in defined_decisions:
            errors.append(f"Referenced decision {decision} not found in decision-register.md")

    # Validate: all referenced findings should be defined
    for finding in sorted(all_findings):
        if finding not in defined_findings:
            errors.append(f"Referenced finding {finding} not found in M-0-CLOSURE-PLAN.md")

    # Validate: all referenced features should be defined
    for feature in sorted(all_features):
        if feature not in defined_features:
            errors.append(f"Referenced feature {feature} not found in FEATURE-REGISTER.md")

    return errors

def validate_markdown_structure() -> List[str]:
    """Basic markdown structure validation."""
    errors = []
    for md_file in Path("docs").rglob("*.md"):
        try:
            content = md_file.read_text(encoding='utf-8')
            lines = content.split('\n')
            
            # Check for H1 header
            has_h1 = any(line.startswith('# ') for line in lines)
            if not has_h1:
                errors.append(f"{md_file}: Missing H1 header (# Title)")
            
            # Check for empty file
            if not content.strip():
                errors.append(f"{md_file}: File is empty")
                
        except Exception as e:
            errors.append(f"Error validating {md_file}: {e}")
    return errors

def main():
    print("LocalConnect Documentation Validation")
    print("=" * 50)
    
    all_errors = []
    
    # Check required documents
    missing = check_required_docs()
    if missing:
        all_errors.extend([f"Missing required document: {doc}" for doc in missing])
    else:
            print("[OK] All required documents present")
    
    # Validate cross-references
    ref_errors = validate_crossrefs()
    if ref_errors:
        all_errors.extend(ref_errors)
    else:
        print("[OK] Cross-references validated")
    
    # Validate markdown structure
    struct_errors = validate_markdown_structure()
    if struct_errors:
        all_errors.extend(struct_errors)
    else:
        print("[OK] Markdown structure validated")
    
    # Summary
    print()
    if all_errors:
        print(f"[FAIL] VALIDATION FAILED: {len(all_errors)} error(s)")
        for error in all_errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("[PASS] ALL VALIDATIONS PASSED")
        sys.exit(0)

if __name__ == "__main__":
    main()