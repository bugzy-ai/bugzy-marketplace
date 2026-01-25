# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Bugzy Marketplace is an official Claude Code plugin marketplace containing reusable tools and workflows. Currently includes the **slides** plugin for creating professional presentations with AI-generated images.

## Architecture

This is a Claude Code plugin marketplace, not a traditional application. No build process, TypeScript compilation, or database needed.

```
bugzy-marketplace/
├── plugins/
│   └── slides/                    # Slides plugin
│       ├── .claude-plugin/
│       │   └── plugin.json        # Plugin manifest
│       ├── commands/
│       │   └── slides.md          # /slides command workflow
│       ├── skills/                # Auto-triggered guidance skills
│       │   ├── slide-content/     # Writing best practices
│       │   ├── slide-image/       # AI image generation (contains generate.py)
│       │   ├── slide-layout/      # Visual hierarchy
│       │   └── slide-style/       # Colors, typography
│       └── README.md
└── README.md
```

## Key Technologies

- **Python 3.10+** with `uv` package manager for scripts
- **Google Gemini 3 Pro Image API** for image generation (requires `GEMINI_API_KEY`)
- **Markdown** for all documentation and command/skill definitions
- **document-skills plugin** (Anthropic's pptx skill) for PowerPoint output

## Testing Plugins Locally

```bash
# Run with plugin directory flag
claude --plugin-dir ./plugins/slides

# Or symlink to user plugins
ln -s $(pwd)/plugins/slides ~/.claude/plugins/slides

# Verify: /help should show /slides command
```

## Image Generation Script

```bash
# Set API key
export GEMINI_API_KEY="your-key"

# Generate image
./plugins/slides/skills/slide-image/scripts/generate.py \
  "Abstract blue gradient background, professional" \
  -o ./slides/bg-title.png

# Use reference for style consistency
./plugins/slides/skills/slide-image/scripts/generate.py \
  "Same style but green accent" \
  -r ./slides/bg-title.png \
  -o ./slides/bg-section.png
```

## Adding New Plugins

1. Create `plugins/<plugin-name>/` directory
2. Add `.claude-plugin/plugin.json` manifest:
   ```json
   {
     "name": "plugin-name",
     "version": "0.1.0",
     "description": "What this plugin does",
     "author": { "name": "Name", "email": "email@example.com" }
   }
   ```
3. Add `commands/` for user-facing commands (YAML frontmatter + markdown)
4. Add `skills/` for auto-triggered guidance (SKILL.md files)
5. Include README.md with installation and usage

## Command Format

Commands are markdown files in `commands/` with YAML frontmatter:

```yaml
---
name: command-name
description: "Short description"
allowed-tools:
  - Read
  - Write
  - Bash
  - Skill
  - AskUserQuestion
---

# Implementation workflow...
```

## Skill Format

Skills are SKILL.md files in `skills/<skill-name>/`:

```yaml
---
name: skill-name
description: "Trigger phrases: 'phrase1', 'phrase2'. Context when to use."
---

# Guidance content...
```

Skills auto-trigger based on user input context - no manual invocation needed.

## Git Configuration

- Author email: milko.slavov@gmail.com (for Vercel/GitHub author matching)
- Repository: github.com/bugzy-ai/bugzy-marketplace

## Version Management

After making changes to any plugin, always bump its version:
- Update `plugins/<plugin-name>/.claude-plugin/plugin.json` version field
- Update `.claude-plugin/marketplace.json` metadata.version field
- Use semantic versioning: patch (0.1.1) for fixes, minor (0.2.0) for features, major (1.0.0) for breaking changes
