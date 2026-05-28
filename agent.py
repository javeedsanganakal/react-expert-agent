"""
React Expert Agent
Automatically reviews React/Next.js components, catches bugs,
suggests performance fixes, and generates missing tests.
"""
import anthropic
import os
import glob
import json
from pathlib import Path

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

SYSTEM = """You are a senior React/Next.js engineer with 10 years of experience.
You review code for: bugs, performance issues, accessibility violations,
TypeScript errors, missing error boundaries, and Next.js App Router anti-patterns.
Be concise. Prioritize by impact. Give exact line-level fixes."""

def review_file(path: str) -> dict:
    code = Path(path).read_text()
    if len(code) > 8000:
        code = code[:8000] + "\n\n[truncated]"

    resp = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=1024,
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": f"Review this file: {path}\n\n```tsx\n{code}\n```\n\nReturn JSON: {{\"critical\": [], \"warnings\": [], \"quick_wins\": []}}"
        }]
    )
    try:
        text = resp.content[0].text
        start = text.find("{")
        end = text.rfind("}") + 1
        return json.loads(text[start:end])
    except Exception:
        return {"raw": resp.content[0].text}

def main():
    pattern = os.environ.get("FILE_PATTERN", "src/**/*.tsx")
    max_files = int(os.environ.get("MAX_FILES", "10"))
    output_file = os.environ.get("OUTPUT_FILE", "review-report.md")

    files = glob.glob(pattern, recursive=True)[:max_files]
    if not files:
        print(f"No files found matching: {pattern}")
        return

    report_lines = ["# React Expert Agent — Code Review\n"]
    total_critical = 0

    for f in files:
        print(f"Reviewing {f}...")
        result = review_file(f)
        report_lines.append(f"## `{f}`\n")

        if "raw" in result:
            report_lines.append(result["raw"] + "\n")
            continue

        critical = result.get("critical", [])
        warnings = result.get("warnings", [])
        quick_wins = result.get("quick_wins", [])
        total_critical += len(critical)

        if critical:
            report_lines.append("### 🔴 Critical\n")
            for item in critical:
                report_lines.append(f"- {item}\n")

        if warnings:
            report_lines.append("### 🟡 Warnings\n")
            for item in warnings:
                report_lines.append(f"- {item}\n")

        if quick_wins:
            report_lines.append("### ✅ Quick Wins\n")
            for item in quick_wins:
                report_lines.append(f"- {item}\n")

        report_lines.append("\n")

    report_lines.append(f"\n---\n**{len(files)} files reviewed · {total_critical} critical issues found**\n")

    Path(output_file).write_text("".join(report_lines))
    print(f"\nReport saved to {output_file}")
    print(f"Files reviewed: {len(files)} | Critical issues: {total_critical}")

if __name__ == "__main__":
    main()
