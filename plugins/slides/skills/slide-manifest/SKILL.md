---
name: slide-manifest
description: "Image tracking manifest for slide presentations. Use when planning, generating, or verifying images for slides. Trigger phrases include: 'image manifest', 'track slide images', 'image-manifest.yaml', 'verify images embedded'."
---

# Slide Image Manifest

A mandatory tracking system to ensure all generated images are properly embedded in the final presentation.

## Why Use a Manifest

Without tracking:
- Images get generated but never embedded
- Style consistency is lost across slides
- No verification that final PPTX contains all images

The manifest solves this by providing a single source of truth for all slide images.

## Manifest Format

Create `image-manifest.yaml` in your presentation working directory:

```yaml
# image-manifest.yaml
presentation:
  title: "Presentation Title"
  output_dir: "./slides-images"
  aspect_ratio: "16:9"  # Default for all images

# The first image in the list is the STYLE ANCHOR
# All subsequent images MUST reference it for consistency
style_anchor: "slide-01-bg.png"

images:
  - id: slide-01-bg
    slide: 1
    type: background          # background | hero | illustration | icon
    prompt: "Abstract blue gradient background with subtle geometric patterns, professional, modern"
    output: "slide-01-bg.png"
    aspect_ratio: "16:9"
    reference: null           # Style anchor has no reference
    status: pending           # pending | generated | embedded

  - id: slide-02-bg
    slide: 2
    type: background
    prompt: "Same style abstract background, maintaining consistent colors and patterns"
    output: "slide-02-bg.png"
    aspect_ratio: "16:9"
    reference: "slide-01-bg.png"  # MUST reference style anchor
    status: pending

  - id: slide-03-hero
    slide: 3
    type: hero
    prompt: "Professional team collaboration illustration, matching presentation style"
    output: "slide-03-hero.png"
    aspect_ratio: "16:9"
    reference: "slide-01-bg.png"  # MUST reference style anchor
    status: pending
```

## Image Types

| Type | Description | Typical Use |
|------|-------------|-------------|
| `background` | Full-slide backdrop | Title slides, section headers |
| `hero` | Main visual, prominent placement | Feature slides, case studies |
| `illustration` | Explanatory graphic | Process flows, concepts |
| `icon` | Small symbolic image | Lists, features, steps |

## Status Lifecycle

```
pending  →  generated  →  embedded
   │            │            │
   │            │            └── Verified in final PPTX
   │            └── Image file exists, aspect ratio validated
   └── Defined in manifest, not yet generated
```

### Status Transitions

1. **pending → generated**: After successful image generation
   - File exists at output path
   - Aspect ratio matches specification
   - Update manifest with `status: generated`

2. **generated → embedded**: After PPTX creation and verification
   - PPTX file size > sum of all image file sizes
   - Visual inspection confirms image appears on correct slide
   - Update manifest with `status: embedded`

## Manifest Workflow

### 1. Create Manifest (After Outline Approval)

```bash
# Create manifest from outline
# Each slide with an image gets an entry
```

Example creation from outline:
```markdown
## Slide 1: Title
**Image Prompt:** Abstract blue gradient background...

## Slide 3: Key Features
**Image Prompt:** Modern illustration of platform features...
```

Becomes:
```yaml
images:
  - id: slide-01-bg
    slide: 1
    type: background
    prompt: "Abstract blue gradient background..."
    # ...
  - id: slide-03-hero
    slide: 3
    type: hero
    prompt: "Modern illustration of platform features..."
    # ...
```

### 2. Generate with Validation

For each image in manifest:

```bash
# Style anchor (first image)
./generate.py "[prompt]" --aspect-ratio 16:9 -o ./slides-images/slide-01-bg.png

# All other images (MUST use reference)
./generate.py "[prompt]" --aspect-ratio 16:9 -r ./slides-images/slide-01-bg.png -o ./slides-images/slide-02-bg.png
```

After each generation:
1. Verify file exists
2. Check aspect ratio matches
3. Update status to `generated`

### 3. Verify Embedding

After PPTX creation:

```bash
# Check file sizes
ls -la presentation.pptx
ls -la slides-images/

# PPTX size should be > sum of image sizes
# (images are compressed in PPTX, but if PPTX is tiny, images weren't embedded)
```

Update all statuses to `embedded` after verification.

## Validation Checklist

Before declaring presentation complete:

```yaml
# All images must be 'embedded'
images:
  - id: slide-01-bg
    status: embedded  ✓
  - id: slide-02-bg
    status: embedded  ✓
  - id: slide-03-hero
    status: embedded  ✓
```

### Common Issues

| Issue | Manifest Symptom | Fix |
|-------|------------------|-----|
| Image not in PPTX | status stuck at `generated` | Re-run PPTX creation with explicit image paths |
| Style inconsistent | `reference: null` on non-anchor | Regenerate with proper reference |
| Wrong dimensions | Aspect ratio mismatch | Regenerate with correct --aspect-ratio |
| Missing image | status stuck at `pending` | Generate the image |

## Quick Reference

### Minimal Manifest Template

```yaml
presentation:
  title: "My Presentation"
  output_dir: "./slides-images"
  aspect_ratio: "16:9"

style_anchor: "slide-01-bg.png"

images:
  - id: slide-01-bg
    slide: 1
    type: background
    prompt: "Your style-defining prompt here"
    output: "slide-01-bg.png"
    aspect_ratio: "16:9"
    reference: null
    status: pending
```

### Required Fields Per Image

| Field | Required | Description |
|-------|----------|-------------|
| `id` | Yes | Unique identifier |
| `slide` | Yes | Slide number |
| `type` | Yes | background/hero/illustration/icon |
| `prompt` | Yes | Generation prompt |
| `output` | Yes | Output filename |
| `aspect_ratio` | Yes | 16:9, 4:3, 1:1, etc. |
| `reference` | Yes* | Style anchor path (*null only for anchor) |
| `status` | Yes | pending/generated/embedded |
