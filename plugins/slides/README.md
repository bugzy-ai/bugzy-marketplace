# Slides Plugin for Claude Code

Create professional presentations with AI-generated images and best practices guidance.

## Features

- **Interactive Workflow**: Step-by-step slide creation process
- **AI Image Generation**: Generate visuals using Gemini 3 Pro Image API
- **Best Practices**: Built-in guidance for content, layout, and style
- **Multiple Outputs**: PDF and PowerPoint (PPTX) support

## Prerequisites

- **uv**: Python package manager ([install](https://astral.sh/uv/install))
- **GEMINI_API_KEY**: API key from [Google AI Studio](https://aistudio.google.com/)
- **document-skills plugin**: Anthropic's official documents plugin (for PPTX generation)

### Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Set Gemini API Key

The API key can be provided in two ways:

**Option 1: Environment variable (recommended)**
```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Option 2: Pass as parameter**
```bash
./generate.py "prompt" --api-key "your-api-key-here"
```

## Local Testing

### Method 1: Plugin Directory Flag

Run Claude Code with the plugin directory:

```bash
claude --plugin-dir /path/to/ccslides
```

### Method 2: Symlink to Plugins Directory

Create a symlink in your Claude plugins directory:

```bash
ln -s /path/to/ccslides ~/.claude/plugins/slides
```

Then restart Claude Code.

### Method 3: Project-Local Plugin

Copy or symlink to your project's `.claude-plugin` directory:

```bash
# In your project directory
ln -s /path/to/ccslides .claude-plugin/slides
```

### Verify Installation

After installing, verify the plugin is loaded:
1. Run `/help` - the `/slides` command should appear
2. Ask "What are slide content best practices?" - should trigger the skill

## Publishing

### Option 1: GitHub Repository

1. Initialize git and push to GitHub:
   ```bash
   cd /path/to/ccslides
   git init
   git add .
   git commit -m "Initial commit: slides plugin"
   git remote add origin https://github.com/YOUR_USERNAME/claude-slides-plugin.git
   git push -u origin main
   ```

2. Others can install via:
   ```bash
   git clone https://github.com/YOUR_USERNAME/claude-slides-plugin.git ~/.claude/plugins/slides
   ```

### Option 2: Claude Code Marketplace

To submit to the official Claude Code plugin marketplace:

1. Ensure your plugin follows all conventions (validated ✓)
2. Create a pull request to add your plugin to a marketplace repository
3. Include in your PR:
   - Plugin description
   - Screenshots or demo
   - Installation instructions

### Option 3: npm Package

1. Add a `package.json`:
   ```json
   {
     "name": "claude-code-slides",
     "version": "0.1.0",
     "description": "Slides plugin for Claude Code",
     "files": [".claude-plugin", "commands", "skills", "README.md"]
   }
   ```

2. Publish:
   ```bash
   npm publish
   ```

3. Others install via:
   ```bash
   npm install -g claude-code-slides
   ```

## Usage

### Create a Presentation

```
/slides
```

This starts an interactive workflow that guides you through:
1. Topic and audience definition
2. Slide outline creation
3. Image generation
4. Final presentation output

## Skills Included

### slide-content
Best practices for writing effective slide content:
- Headline techniques
- Bullet point structure
- Storytelling frameworks
- Data presentation

### slide-layout
Visual hierarchy and spatial organization:
- Layout patterns
- Spacing guidelines
- Image placement
- Alignment principles

### slide-style
Visual styling and design consistency:
- Color palettes
- Typography pairings
- Brand integration
- Accessibility guidelines

### slide-image
AI image generation for slides:
- Prompt templates for common needs
- Aspect ratio guidance (16:9 default)
- Style consistency tips

## Output

The workflow produces:
- `outline.md` - Slide outline document
- `slides-images/` - Generated images
- `presentation.pdf` or `.pptx` - Final presentation

## Dependencies

This plugin works with:
- **document-skills/pptx**: For PowerPoint file generation
- **Gemini 3 Pro Image API**: For AI image generation

## License

MIT
