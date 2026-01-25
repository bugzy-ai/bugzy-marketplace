---
name: slide-image
description: "AI image generation for presentation slides using Gemini 3 Pro Image. Use when creating slide visuals, presentation backgrounds, icons, illustrations, diagrams, or any visual assets for slides. Trigger phrases include: 'generate slide image', 'create slide visual', 'make presentation graphic', 'slide background', 'slide illustration'."
---

# Slide Image Generation

Generate high-quality images for presentations using Google's Gemini 3 Pro Image API.

## Prerequisites

- `uv` must be installed (the script uses inline dependencies)
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### API Key Configuration

The script accepts the API key in two ways (in order of priority):

1. **`--api-key` parameter**: Pass directly to the script
   ```bash
   ./generate.py "prompt" --api-key YOUR_KEY
   ```

2. **Environment variable**: Set `GEMINI_API_KEY`
   ```bash
   export GEMINI_API_KEY="your-key-here"
   ```

**Recommendation**: Use the environment variable for security. The `--api-key` parameter is available for flexibility when needed.

## Usage

Run the generation script:
```bash
${CLAUDE_PLUGIN_ROOT}/skills/slide-image/scripts/generate.py "your prompt" [options]
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--api-key` | Gemini API key (or use GEMINI_API_KEY env) | - |
| `--output`, `-o` | Output file path | `./generated_TIMESTAMP.png` |
| `--reference`, `-r` | Reference image(s) for style consistency | - |
| `--aspect-ratio` | `1:1`, `16:9`, `9:16`, `4:3`, `3:4` | `16:9` |
| `--require-reference` | Fail if no reference provided (use for non-anchor images) | `false` |
| `--skip-aspect-validation` | Skip post-generation aspect ratio check | `false` |

## Slide-Specific Prompting Guidelines

### Aspect Ratios for Slides

- **16:9** (default): Standard widescreen presentations (PowerPoint, Google Slides)
- **4:3**: Traditional/legacy presentations
- **1:1**: Square images for balanced layouts or social media export

### Prompt Formulas for Common Slide Needs

**Backgrounds:**
```
"Abstract [color] gradient background with subtle geometric patterns, professional, clean, 16:9 aspect ratio"
"Soft blurred [industry] themed background, muted colors, presentation-ready"
```

**Illustrations:**
```
"Flat design illustration of [concept], minimal style, [brand color] accent, white background"
"Isometric 3D illustration of [object/concept], modern, professional"
```

**Icons/Symbols:**
```
"Simple line icon representing [concept], single color, thick strokes, centered"
"Modern minimal icon for [action/concept], solid fill, rounded corners"
```

**Hero Images:**
```
"Professional photograph of [subject], high quality, [mood] lighting, suitable for presentation"
"Stock-style image of [scene], business context, clean composition"
```

**Data Visualization Backgrounds:**
```
"Abstract data visualization background, flowing lines, [color scheme], professional"
"Network/connection pattern background, subtle, dark with [accent color] highlights"
```

### Style Consistency Tips

1. **Use reference images** (`-r` flag) to maintain visual consistency across slides
2. **Specify color schemes** matching your presentation theme
3. **Include mood descriptors**: "professional", "modern", "minimal", "vibrant"
4. **Mention "presentation-ready"** to get clean, uncluttered outputs

---

## Mandatory Style Chain

**All images in a presentation MUST follow the style chain to ensure visual consistency.**

### The Style Anchor

The first generated image becomes the **style anchor**. This image:
- Defines the visual tone for the entire presentation
- Is generated WITHOUT a reference image
- Should have the most detailed, style-defining prompt
- Is typically the title slide background

### The Style Chain Rule

```
┌─────────────────┐
│  Style Anchor   │ ← Generated first, no reference
│  (Slide 1 BG)   │
└────────┬────────┘
         │ -r flag
         ▼
┌─────────────────┐
│  All Other      │ ← MUST use --require-reference
│  Images         │ ← MUST reference style anchor
└─────────────────┘
```

### Generation Order

1. **First: Generate style anchor**
   ```bash
   ./generate.py "Abstract blue gradient with geometric patterns, professional, modern" \
     --aspect-ratio 16:9 \
     -o ./slides-images/slide-01-bg.png
   ```

2. **Then: ALL other images with reference**
   ```bash
   ./generate.py "Team collaboration illustration, maintaining consistent style" \
     --require-reference \
     -r ./slides-images/slide-01-bg.png \
     --aspect-ratio 16:9 \
     -o ./slides-images/slide-03-hero.png
   ```

### Prompt Enhancement for Referenced Images

When generating images that reference the style anchor, enhance prompts with:
- "maintaining consistent style with reference"
- "matching the visual tone of the reference"
- "using similar color palette and aesthetic"

Example:
```
# Instead of:
"Modern team collaboration illustration"

# Use:
"Modern team collaboration illustration, maintaining consistent style with reference, using similar color palette and aesthetic"
```

### Why This Matters

Without the style chain:
- Each image has independent style → jarring visual experience
- Colors may clash across slides
- Inconsistent rendering styles (flat vs 3D, minimal vs detailed)

With the style chain:
- Cohesive visual language throughout
- Harmonious color palette
- Consistent artistic style

### Validation

Before using an image, verify:
- [ ] Style anchor was generated first (no reference)
- [ ] This image used `--require-reference` flag
- [ ] Reference points to style anchor path
- [ ] Aspect ratio matches specification (default 16:9)

### Example Workflow

```bash
# Generate title slide background
./scripts/generate.py "Abstract blue gradient background with subtle wave patterns, professional, modern, presentation-ready" -o slides/bg-title.png

# Generate consistent section backgrounds using reference
./scripts/generate.py "Same style abstract background but with green accent" -r slides/bg-title.png -o slides/bg-section.png

# Generate illustration for a slide
./scripts/generate.py "Flat design illustration of team collaboration, minimal style, blue and orange accents, white background" -o slides/team-illustration.png
```

## Integration with Slide Creation

When creating presentations:
1. First finalize slide outline with image requirements
2. Generate images for each slide that needs visuals
3. Use `--reference` to maintain style consistency
4. Save images with descriptive names (e.g., `slide-03-hero.png`)
5. Reference generated images in the presentation creation step
