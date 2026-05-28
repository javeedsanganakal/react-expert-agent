# React Expert Agent

> Automatically reviews your React/Next.js codebase. Catches bugs, flags performance issues, and suggests fixes — before your users find them.

**Inspired by:** [REV1](https://www.ycombinator.com/companies/rev1) (YC W26) — "Claude Code for engineers"

## What it does

- Scans your `src/**/*.tsx` files automatically
- Flags critical bugs, TypeScript errors, and App Router anti-patterns
- Identifies performance issues (missing `useMemo`, unnecessary re-renders, large bundles)
- Catches accessibility violations
- Outputs a structured Markdown report

## Quick start

```bash
git clone https://github.com/javeedsanganakal/react-expert-agent
cd react-expert-agent
cp .env.example .env   # add your Anthropic API key
pip install -r requirements.txt
python agent.py
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `ANTHROPIC_API_KEY` | required | Your Anthropic API key |
| `FILE_PATTERN` | `src/**/*.tsx` | Glob pattern for files to review |
| `MAX_FILES` | `10` | Max files per run |
| `OUTPUT_FILE` | `review-report.md` | Where to write the report |

## Deploy on Agentera (hosted, 24/7)

Run this agent on a schedule — every commit, every day, or on-demand — with zero setup.

[→ Hire this agent on Agentera](https://agentera.ai/marketplace/react-expert-agent)

## Example output

```markdown
## `src/components/ui/agent-card.tsx`

### 🔴 Critical
- Missing `key` prop in `.map()` on line 42
- `useEffect` with missing dependency array causes infinite re-render on line 67

### 🟡 Warnings  
- `any` type on line 23 — use `Agent` from lib/agents instead
- Large component (380 lines) — consider splitting into smaller units

### ✅ Quick Wins
- Add `loading="lazy"` to image on line 88
- Replace `div` with semantic `article` for card wrapper
```

## License

MIT
