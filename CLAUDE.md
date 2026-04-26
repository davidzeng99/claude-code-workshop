# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a **Claude Code workshop repository** containing two independent educational projects:

1. **claude-code-aws-blog**: A Next.js 14 blog application demonstrating AWS integration with Claude Code
2. **performance_detective**: A Python project for learning performance optimization and profiling techniques

Both projects are designed as hands-on learning exercises with incremental complexity and comprehensive documentation.

## Project Structure

```
/claude_code_project/
├── claude-code-aws-blog/          # Next.js 14 blog with AWS branding
│   ├── starter/                   # Active working directory for workshop
│   ├── checkpoints/               # Snapshots at lesson milestones (005, 006, 007, 008, 010, 011)
│   └── content/                   # Blog posts, diagrams, screenshots
├── performance_detective/         # Python performance optimization project
│   ├── src/                       # Core module with intentionally inefficient code
│   ├── data/                      # Sample CSV data for testing
│   └── venv/                      # Python virtual environment
├── QUICK_REFERENCE.md            # Emergency commands and troubleshooting
└── TROUBLESHOOTING.md            # Detailed error resolution guide
```

## Working in This Repository

### Switching Between Projects

**To work on the AWS blog:**
```bash
cd /claude_code_project/claude-code-aws-blog/starter
npm run dev  # Starts dev server on port 3000
```

**To work on Performance Detective:**
```bash
cd /claude_code_project/performance_detective
source venv/bin/activate  # Or: python -m venv venv if not exists
pytest src/test_performance.py
```

### Project-Specific Documentation

Each project has its own CLAUDE.md with detailed guidance:
- **AWS Blog**: `claude-code-aws-blog/starter/CLAUDE.md`
- **Performance Detective**: `performance_detective/CLAUDE.md`

**IMPORTANT**: When working in a specific project directory, refer to that project's CLAUDE.md for architecture details, commands, and constraints. The project-specific files contain critical context like AWS color schemes, CloudFront proxy configuration, and performance optimization patterns.

## AWS Blog Project (`claude-code-aws-blog/`)

### Key Commands
```bash
cd claude-code-aws-blog/starter
npm install --legacy-peer-deps      # Install dependencies (always use this flag)
npm run dev                          # Start dev server (binds to 0.0.0.0)
npm run build                        # Production build
npm run lint                         # ESLint
npm run format                       # Prettier formatting
```

### Access URLs
- **Local**: `http://localhost:3000`
- **Workshop**: `https://{cloudfront-url}/proxy/3000/`

### Tech Stack
- Next.js 14 with App Router
- React 18 Server Components (use `"use client"` sparingly)
- TypeScript 5
- Tailwind CSS 4
- Markdown processing: gray-matter + react-markdown + remark-gfm

### AWS Design System
- **Primary**: AWS Orange `#FF9900` (buttons, CTAs, accents)
- **Secondary**: AWS Dark `#232F3E` (headers, text)
- **Accent**: AWS Blue `#146EB4` (links, info)
- **Gray Scale**: Light `#F2F3F3`, Dark `#545B64`

### Critical Architecture Notes
- **CloudFront Proxy**: Runs behind CloudFront that strips `/proxy/3000/` prefix
- **Inline Styles**: AWS theme variables in `app/layout.tsx` inline styles (MIME type bypass)
- **Server Components**: All components are SSR by default; avoid client-side JavaScript
- **Navigation**: All `<Link>` components must use full paths with `/proxy/3000/` prefix via `withBasePath()` helper

### Workshop Structure
Progressive exercises (004-014) teaching:
- Context management (`/init`, `@mentions`)
- Visual development (Plan Mode, screenshots)
- Custom commands and MCP servers
- Hooks for automation (formatting, validation, protection)
- GitHub integration and Claude Code SDK

### Checkpoints
Recovery snapshots at key milestones:
- **lesson-005**: Hero section
- **lesson-006**: + Navigation
- **lesson-007**: + Custom commands
- **lesson-008**: + MCP + Reading time
- **lesson-010**: + Hooks (formatting)
- **lesson-011**: + Advanced hooks

Use checkpoints only for recovery or reference, not as shortcuts to skip learning.

## Performance Detective Project (`performance_detective/`)

### Key Commands
```bash
cd performance_detective
python -m venv venv && source venv/bin/activate  # Setup virtual environment
pip install -r requirements.txt                   # Install dependencies

# Testing
pytest src/test_performance.py                                    # Run all tests
pytest src/test_performance.py::test_find_duplicates_large -v    # Specific test
pytest src/test_performance.py::TestCorrectness -v               # Correctness only
pytest src/test_performance.py --benchmark-verbose               # Detailed benchmarks

# Data generation
python data/generate_sample_data.py
```

### Tech Stack
- Python 3.x
- pytest + pytest-benchmark (performance measurement)
- memory-profiler (memory analysis)
- pandas (data manipulation)
- matplotlib (benchmark visualization)

### Educational Design
**IMPORTANT**: The code in `src/data_processor.py` contains **intentionally inefficient** implementations designed to demonstrate performance bottlenecks:

- **`find_duplicates()`**: O(n²) nested loops (optimized: O(n) with sets)
- **`calculate_statistics()`**: O(n²) mode calculation with `.count()` in loop
- **`filter_and_transform()`**: String concatenation in loop creating new objects
- **`process_large_dataset()`**: Combines all inefficiencies

Each function includes comments explaining the performance issues. This is a learning exercise about optimization, not production code.

### Expected Workflow
1. Run benchmarks to establish baseline
2. Profile functions to identify bottlenecks
3. Optimize implementations (sets, Counter, join(), etc.)
4. Re-run benchmarks to measure improvements
5. Verify correctness tests still pass

### Test Data Sizes
- Small: 100 items
- Medium: 1,000 items
- Large: 10,000 items

## Workshop Environment (AWS)

This repository is designed to run in an AWS Workshop Studio environment with CloudFront proxy and VS Code web interface.

### Environment Variables
```bash
echo $CLOUDFRONT_DOMAIN  # Get CloudFront URL
env | grep CLOUDFRONT    # View all CloudFront vars
```

### Common Workshop Issues

**Port 3000 blocked:**
```bash
pkill -f next-dev
npm run dev
```

**MCP server not working:**
```bash
claude mcp list
claude mcp add playwright npx @modelcontextprotocol/server-playwright
# RESTART Claude Code after adding
exit && claude
```

**Hooks not executing:**
```bash
chmod +x .claude/hooks/*.sh
# RESTART Claude Code after modifying hooks
exit && claude
```

**npm dependency issues:**
```bash
rm -rf node_modules package-lock.json
npm install --legacy-peer-deps
```

### Workshop Files
- **QUICK_REFERENCE.md**: Emergency commands, checklist, debugging tips
- **TROUBLESHOOTING.md**: Detailed error resolution (12,000+ words)

## Development Guidelines

### When Working on AWS Blog
- Always use AWS color palette from design system
- Keep inline styles in `app/layout.tsx` (don't extract to CSS files)
- Use Server Components by default; add `"use client"` only for interactivity
- Test responsive design at mobile (<768px), tablet (768-1024px), desktop (>1024px)
- Use `withBasePath()` helper for all internal navigation links
- Follow TypeScript strict types

### When Working on Performance Detective
- Do NOT optimize the initial inefficient code (it's intentional for learning)
- Always run correctness tests after optimization to verify behavior
- Use pytest-benchmark for performance measurement
- Profile before optimizing to identify real bottlenecks
- Document optimization techniques used

### General
- Reference project-specific CLAUDE.md files when working in subdirectories
- Use checkpoints for recovery, not as shortcuts
- Always restart Claude Code after: adding hooks, changing settings.json, installing MCP servers
- Workshop uses CloudFront URLs, not localhost

## Context Management

### Starting a Session
```bash
cd /claude_code_project/claude-code-aws-blog/starter  # or /performance_detective
claude
/init  # Creates/updates project-specific CLAUDE.md
```

### Using Context Effectively
- `@filename.tsx` - Reference specific files
- `/clear` - Fresh conversation when switching tasks
- `/compact` - Summarize long sessions
- `Escape` - Stop mid-task to redirect
- `Shift+Tab x2` - Enable Plan Mode for multi-file changes

### Thinking Budgets
- `"think about..."` → 4,000 tokens
- `"think hard about..."` → 10,000 tokens
- `"ultrathink about..."` → 32,000 tokens

## Git Workflow

Workshop uses a single repository with multiple projects. When committing:

```bash
git status                           # Check current state
git add specific-files              # Never use git add . or git add -A
git commit -m "message"             # Include Co-Authored-By: Claude
git log --oneline                   # View history
```

Do not commit:
- `node_modules/` or `venv/`
- `.env` files
- Large binaries or datasets
- Personal credentials

## Additional Resources

- **Claude Code Documentation**: https://docs.claude.com/code
- **Next.js 15 Docs**: https://nextjs.org/docs
- **AWS Design Guidelines**: https://aws.amazon.com/architecture/icons/
- **Python Performance Tips**: Use profiling tools before optimizing

## Getting Help

1. Check `QUICK_REFERENCE.md` for emergency commands
2. Read `TROUBLESHOOTING.md` for detailed error resolution
3. Review project-specific CLAUDE.md in subdirectories
4. Compare with checkpoints (AWS blog only)
5. Ask workshop instructor

---

**Remember**: Each project has its own detailed CLAUDE.md. Always reference the project-specific file when working in `claude-code-aws-blog/starter/` or `performance_detective/` directories.
