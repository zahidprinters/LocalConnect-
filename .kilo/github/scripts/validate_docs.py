from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[2]
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]+)?\)")


def main() -> int:
    errors = []

    for markdown in sorted(ROOT.rglob("*.md")):
        if ".git" in markdown.parts:
            continue

        try:
            text = markdown.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{markdown.relative_to(ROOT)}: unreadable UTF-8 ({exc})")
            continue

        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith("/") or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue

            target_path = (markdown.parent / target).resolve()
            if not target_path.exists():
                errors.append(
                    f"{markdown.relative_to(ROOT)}: missing link target '{target}'"
                )

    closure_status = (ROOT / "M-0-CLOSURE-PLAN.md").read_text(encoding="utf-8")
    if "M-0 status:** OPEN" not in closure_status:
        errors.append("M-0-CLOSURE-PLAN.md: M-0 status text is missing")

    if errors:
        print("Documentation validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Documentation validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
