# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a technical blog about using Claude Code with AWS Bedrock. The blog teaches developers how to use Claude Code for AWS development, with posts covering:

- **AWS Bedrock Integration**: Connecting Claude Code to Bedrock APIs for production AI applications
- **MCP Servers**: Building and deploying Model Context Protocol servers on AWS
- **CI/CD Pipelines**: Automating deployments with Claude Code and AWS services
- **Best Practices**: Patterns for secure, scalable AI-powered applications on AWS

The blog itself is a Next.js 14 application with AWS branding, built progressively through workshop exercises to demonstrate Claude Code capabilities.

## Design Requirements

### Color Palette
- **Primary Color**: AWS Orange `#FF9900` - Buttons, links, highlights, CTAs
- **Secondary Color**: AWS Dark `#232F3E` - Headers, primary text, dark backgrounds
- **Accent Color**: AWS Blue `#146EB4` - Secondary links, information elements
- **AWS Light Gray**: `#F2F3F3` - Light backgrounds and borders
- **AWS Dark Gray**: `#545B64` - Secondary text

### Design Aesthetic
- **Professional, technical style** inspired by AWS documentation
- Clean, minimalist layouts with clear information hierarchy
- Focus on readability and accessibility for technical content
- Consistent spacing and typography throughout

### Responsive Design
- **Mobile-first approach**: Design for mobile screens first, then scale up
- **Mobile**: < 768px (single column, larger touch targets)
- **Tablet**: 768px - 1024px (two columns where appropriate)
- **Desktop**: > 1024px (multi-column layouts, wider content)

### Rendering Strategy
- **Server-side rendering only**: No client JavaScript unless absolutely necessary
- All components should be React Server Components by default
- Only add `"use client"` directive for unavoidable interactivity (forms with validation, toggles)
- Prioritize performance and SEO through SSR

### Typography
- **Body Text**: System sans-serif fonts
- **Code**: Fira Code or monospace fallback
- **Line Height**: 1.6 for body text, 1.2 for headings

## Architecture

### Next.js Structure
- **App Router**: Uses Next.js 14 App Router (not Pages Router)
- **React Server Components**: Components are server-side by default; add `"use client"` only when needed for interactivity/hooks
- **Rendering**: Server-side rendering with static generation for blog posts
- **Markdown Processing**: Uses `gray-matter` for frontmatter parsing and `react-markdown` with `remark-gfm` for rendering

## Key Files

### Core Configuration Files

**@package.json**
- Defines all project dependencies (Next.js, React, markdown processors)
- Contains npm scripts for development, build, and deployment
- Specifies dev server binding to `0.0.0.0` for CloudFront proxy access

**@next.config.js**
- Configures CloudFront proxy rewrites (`/proxy/3000/:path*` → `/:path*`)
- Sets security headers (X-Frame-Options, X-Content-Type-Options)
- Critical for proper routing in workshop environment

**@app/layout.tsx**
- Root layout component wrapping all pages
- Contains inline CSS with AWS theme variables (bypasses CloudFront MIME type issues)
- Defines site metadata for SEO

### Application Files
- `app/page.tsx` - Home page with hero section and post list
- `content/posts/` - Blog post markdown files with frontmatter

## Development Commands

```bash
npm install                # Install dependencies
npm run dev                # Start dev server (binds to 0.0.0.0 for CloudFront proxy)
npm run build              # Build for production
npm run start              # Start production server
npm run lint               # Run ESLint
npm run format             # Format with Prettier
```

**Local Access**: `http://localhost:3000`  
**Workshop Access**: `https://{cloudfront-url}/proxy/3000/`

## Styling

### AWS Theme Colors (defined in `app/layout.tsx` inline styles)
Use these Tailwind utility classes for AWS branding:

```tsx
// Backgrounds
<div className="bg-aws-orange">   {/* #FF9900 - Primary accent */}
<div className="bg-aws-dark">     {/* #232F3E - Dark backgrounds */}
<div className="bg-aws-blue">     {/* #146EB4 - Secondary accent */}

// Text
<h1 className="text-white">
<p className="text-aws-dark-gray"> {/* #545B64 - Secondary text */}

// Example button
<button className="bg-aws-orange hover:bg-aws-blue text-white px-6 py-3 rounded-lg">
  Get Started
</button>
```

### Why Inline Styles
AWS theme variables are defined inline in `app/layout.tsx` using `dangerouslySetInnerHTML` to bypass MIME type issues with the CloudFront proxy. Do not move these to external CSS files.

## CloudFront Proxy Architecture

**CRITICAL**: This application runs behind a CloudFront proxy that strips the `/proxy/3000/` prefix before forwarding requests to Next.js. This affects routing and navigation.

### How It Works

**Request Flow:**
1. User visits: `https://{cloudfront-url}/proxy/3000/posts/my-post`
2. CloudFront strips `/proxy/3000/` and forwards to Next.js as: `/posts/my-post`
3. Next.js route handler at `app/posts/[slug]/page.tsx` receives the request
4. Response is returned through CloudFront

**Key Configuration:**

In `next.config.js`:
```javascript
async rewrites() {
  return [{
    source: '/proxy/3000/:path*',
    destination: '/:path*',
  }];
}
```

### Navigation Requirements

**For ALL `Link` components:**
- Must output full paths including `/proxy/3000/` prefix
- Use `withBasePath()` helper from `app/lib/basePath.ts` (create if not exists)
- Example: `<Link href={withBasePath('/posts/my-post')}>`

**Why:** CloudFront strips the prefix server-side, but client-side navigation needs the full URL for browser routing.

**DO:**
- ✅ Use `withBasePath()` helper for all Link hrefs
- ✅ Define routes without prefix: `app/posts/[slug]/page.tsx`
- ✅ Keep rewrites in `next.config.js`

**DON'T:**
- ❌ Use `basePath` in `next.config.js` (incompatible with path stripping)
- ❌ Hardcode `/proxy/3000/` in route files
- ❌ Move inline styles to external CSS (MIME type issues with proxy)

## Blog Post Structure

Blog posts should use frontmatter with the following structure:

```markdown
---
title: "Post Title"
date: "2025-10-22"
author: "Author Name"
excerpt: "Brief description of the post"
category: "Category Name"
tags: ["tag1", "tag2"]
published: false
---

Post content here...
```

## Workshop Context

This project is built progressively through these exercises:
- **004**: Context management (`/init`, memory mode)
- **005**: Visual development (screenshots, Plan Mode)
- **006**: Component building (hero section, post list)
- **007**: Custom commands (blog post generation)
- **008**: MCP servers (Playwright for visual testing)
- **009**: GitHub integration (PRs, code reviews)
- **010-013**: Hooks (auto-formatting, validation, protection)
- **014**: Claude Code SDK (RSS generation, automation)

## Hooks (Workshop Exercises 010-013)

Hooks automate workflows by running scripts before/after Claude Code tool use.

### Configuration
- **Location**: `.claude/settings.json`
- **Scripts**: Place in `hooks/` directory and make executable (`chmod +x`)

### Hook Script Details

**Input (stdin)**: JSON with tool context
```json
{
  "tool_name": "Read",
  "tool_input": { "file_path": "/path/to/file" },
  "hook_event_name": "PreToolUse",
  "cwd": "/project/path"
}
```

**Exit Codes:**
- `0` = Allow operation
- `2` = Block operation (stderr message shown to Claude)
- Other = Show error but continue

**Environment Variables:**
- `$CLAUDE_PROJECT_DIR` - Project root
- `$CLAUDE_EDITED_FILE` - File path (Edit/Write tools)
- `$CLAUDE_TOOL_NAME` - Tool that triggered hook

**Example Configuration:**
```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": "bash hooks/validate_frontmatter.sh"
      }]
    }]
  }
}
```

**Common Use Cases:**
- Auto-format markdown after Write
- Validate blog post frontmatter before Edit
- Protect published posts from accidental changes
- Run type checking before file saves


## Development Guidelines

### Blog Components
- **TypeScript**: Use TypeScript with strict types for all components
- **Styling**: Use Tailwind CSS utility classes exclusively
- **AWS Color Scheme**: Always follow the AWS color palette defined in Design Requirements section
- **React Pattern**: Use Server Components by default; add `"use client"` only for interactivity/hooks

### Blog Posts
- **Format**: Store all blog posts as MDX files in `/content/posts/` directory
- **Frontmatter**: Include title, date, author, excerpt, category, tags, and published status
- **Naming**: Use kebab-case for file names (e.g., `getting-started-with-bedrock.mdx`)

### General
- **Responsive Design**: Test at mobile (<768px), tablet (768-1024px), and desktop (>1024px) breakpoints
- **CloudFront Links**: Use `withBasePath()` helper for ALL internal navigation
- **Inline Styles**: Keep AWS theme variables in `app/layout.tsx` inline styles (CloudFront MIME type compatibility)
