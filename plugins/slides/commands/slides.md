---
name: slides
description: "Create professional presentations with AI-generated images. Interactive workflow guides you through outline creation, image generation, and final output."
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Task
  - AskUserQuestion
  - TodoWrite
  - Skill
---

# Slide Creation Workflow

Guide the user through creating a professional presentation from concept to final output.

## Workflow Overview

1. **Gather Requirements** - Topic, audience, style preferences
2. **Create Outline** - Structured slide-by-slide plan
3. **Create Image Manifest** - Track all images with statuses
4. **Generate Images** - AI visuals with style consistency
5. **Validate Generation** - Verify all images exist and match specs
6. **Create Presentation** - Final PDF/PPTX using pptx skill
7. **Verify Embedding** - Confirm all images are in final output
8. **Review & Deliver** - Iterate as needed

---

## Step 1: Gather Requirements

Ask the user for presentation details using AskUserQuestion:

### Questions to Ask

**Topic & Purpose:**
- "What is your presentation about?"
- "What is the main goal? (inform, persuade, teach, pitch)"

**Audience:**
- "Who is your target audience?"
- Options: Executives, Technical team, General audience, Customers, Investors

**Slide Count:**
- "How many slides do you need?"
- Options: 5-7 (short), 8-12 (standard), 13-20 (detailed), Custom

**Style Preference:**
- "What visual style fits your presentation?"
- Options: Professional/Corporate, Modern/Minimal, Creative/Bold, Technical/Data-focused

**Color Theme:**
- "Any color preferences?"
- Offer palette suggestions from slide-style skill or let user specify

---

## Step 2: Create Slide Outline

For each slide, define:

```markdown
## Slide [N]: [Title]

**Purpose:** [What this slide should achieve]

**Content:**
- [Key point 1]
- [Key point 2]
- [Key point 3]

**Layout:** [Layout type from slide-layout skill]
- Prefer image-first layouts: Hero Image Left (60/40), Hero Image Right (40/60), Full-Width Strip, Full-Bleed Background
- Other options: Title Only, Title + Content, Two Column, Three Column, Quote

**Image Prompt:** [If slide needs an image]
- Detailed prompt for slide-image skill
- Include: subject, style, colors, aspect ratio (usually 16:9)
- Example: "Abstract blue gradient background with subtle geometric patterns, professional, modern, 16:9"

**Notes:** [Any speaker notes or additional context]
```

### Outline Best Practices

Reference the slide-content skill for:
- Effective headlines (action verbs, specific outcomes)
- Bullet point structure (parallel construction, rule of 3)
- Storytelling frameworks (Problem-Agitate-Solve, Before-After-Bridge)

Reference the slide-layout skill for:
- **Image-first layouts** (prefer these for visual impact)
- Appropriate layout selection
- Visual hierarchy principles
- Spacing and alignment

Reference the slide-style skill for:
- Color palette selection
- Typography recommendations
- Consistency guidelines

### Standard Slide Structure

Suggest this structure unless user specifies otherwise:

1. **Title Slide** - Presentation title, subtitle, author
2. **Agenda/Overview** - What will be covered
3. **Context/Problem** - Set the stage
4. **Content Slides** - Main points (3-5 slides)
5. **Summary** - Key takeaways
6. **Call to Action/Closing** - Next steps, contact info

---

## Step 3: Review Outline with User

Present the complete outline and ask:
- "Does this outline capture what you need?"
- "Would you like to modify any slides?"
- "Should I add or remove any slides?"

Iterate until user approves the outline.

---

## Step 4: Create Image Manifest (MANDATORY)

**After outline approval, create `image-manifest.yaml` BEFORE generating any images.**

Reference the slide-manifest skill for the complete format.

### Manifest Creation Steps

1. Create a `slides-images/` directory for generated images
2. Identify the **style anchor** (usually slide 1 background)
3. Create manifest with all planned images:

```yaml
# image-manifest.yaml
presentation:
  title: "[Presentation Title]"
  output_dir: "./slides-images"
  aspect_ratio: "16:9"

style_anchor: "slide-01-bg.png"

images:
  - id: slide-01-bg
    slide: 1
    type: background
    prompt: "[Style-defining prompt]"
    output: "slide-01-bg.png"
    aspect_ratio: "16:9"
    reference: null  # Style anchor has no reference
    status: pending

  - id: slide-02-bg
    slide: 2
    type: background
    prompt: "[Prompt mentioning 'maintaining consistent style']"
    output: "slide-02-bg.png"
    aspect_ratio: "16:9"
    reference: "slide-01-bg.png"  # References style anchor
    status: pending

  # ... continue for all slides with images
```

### Manifest Rules

- **Every slide with an image MUST have a manifest entry**
- First image is the **style anchor** (reference: null)
- **ALL subsequent images MUST have reference pointing to style anchor**
- Default aspect ratio is 16:9 (matching standard presentations)
- Save manifest to working directory

---

## Step 5: Generate Images

For each image in the manifest, in order:

### Style Anchor (First Image)

```bash
${CLAUDE_PLUGIN_ROOT}/skills/slide-image/scripts/generate.py \
  "[style anchor prompt]" \
  --aspect-ratio 16:9 \
  -o ./slides-images/slide-01-bg.png
```

### All Subsequent Images (MUST use reference)

```bash
${CLAUDE_PLUGIN_ROOT}/skills/slide-image/scripts/generate.py \
  "[prompt] - maintaining consistent style with reference" \
  --aspect-ratio 16:9 \
  --require-reference \
  -r ./slides-images/slide-01-bg.png \
  -o ./slides-images/slide-02-bg.png
```

### After EACH Image Generation

1. **Verify file exists:**
   ```bash
   ls -la ./slides-images/slide-XX-*.png
   ```

2. **Update manifest status to `generated`**

3. **Ask user to confirm image quality before continuing**

### Image Generation Tips

- Generate style anchor first - this sets the visual tone
- Use `--require-reference` for all non-anchor images
- Add "maintaining consistent style with reference" to prompts
- Save images with descriptive names matching manifest IDs

---

## Step 6: Validate All Images Generated

Before proceeding to PPTX creation, verify:

```bash
# List all generated images with sizes
ls -la ./slides-images/

# Count images vs manifest entries
```

### Validation Checklist

- [ ] All manifest entries have status: `generated`
- [ ] All image files exist at specified paths
- [ ] File sizes are reasonable (not 0 bytes)
- [ ] Style anchor was used as reference for all other images

**DO NOT proceed to PPTX creation until all images are validated.**

---

## Step 7: Create Presentation

Ask the user about output format:
- Default: PDF
- Alternative: PowerPoint (.pptx)
- Or both

### Using the PPTX Skill

Load the document-skills pptx skill for presentation generation.

**CRITICAL: Ensure all images are explicitly embedded**

For new presentations without a template, use the html2pptx workflow:
1. Create HTML files for each slide (720pt x 405pt for 16:9)
2. **Reference generated images with ABSOLUTE paths or proper relative paths**
3. Apply colors and typography from style decisions
4. Convert to PowerPoint using html2pptx.js
5. Optionally convert to PDF

### Presentation Creation Checklist

When creating HTML slides:
- [ ] Each slide references the correct image from manifest
- [ ] Image paths are correct (verify they exist)
- [ ] Images are sized appropriately for layout
- [ ] Use image-first layouts where specified

---

## Step 8: Verify Embedding (MANDATORY)

**After PPTX creation, verify all images are actually embedded.**

### File Size Check

```bash
# Get PPTX size
ls -la presentation.pptx

# Get total size of all images
du -ch ./slides-images/*.png | grep total

# PPTX size MUST be greater than sum of image sizes
# (PPTX compresses images, but if it's tiny, images weren't embedded)
```

### Verification Rules

| PPTX Size vs Images | Status | Action |
|---------------------|--------|--------|
| PPTX > 80% of images | Likely OK | Proceed to visual check |
| PPTX < 50% of images | Suspicious | Check embedding |
| PPTX < 10% of images | Images missing | Re-create PPTX |

### Visual Inspection

Open PPTX and verify:
- [ ] Each slide shows its assigned image
- [ ] Images are positioned correctly
- [ ] No broken image placeholders

### Update Manifest

After verification passes:
```yaml
images:
  - id: slide-01-bg
    status: embedded  # Updated from 'generated'
```

**DO NOT mark presentation complete until all images are `embedded`.**

---

## Step 9: Review & Deliver

1. Generate thumbnail preview of all slides
2. Show user the result
3. Ask if any changes are needed
4. Make iterations as requested
5. Provide final file(s) to user

---

## Output Artifacts

By the end of the workflow, provide:
- `outline.md` - The slide outline document
- `image-manifest.yaml` - Image tracking manifest (all statuses: embedded)
- `slides-images/` - Generated images
- `presentation.pdf` or `presentation.pptx` - Final presentation
- `thumbnails/` - Preview images of slides (optional)

---

## Error Handling

- If image generation fails, inform user and offer to retry with modified prompt
- If GEMINI_API_KEY is not set, guide user to set it
- If dependencies are missing, provide installation instructions
- Save progress frequently so work isn't lost
- **If embedding verification fails, re-create PPTX with explicit image paths**

---

## Quick Start Example

For a user who just types `/slides`:

1. Ask: "What presentation would you like to create today?"
2. Based on response, ask follow-up questions
3. Create outline with 5-7 slides
4. **Create image manifest**
5. Generate style anchor image first
6. Generate remaining images with reference flag
7. **Validate all images generated**
8. Produce PPTX output
9. **Verify images embedded (file size check)**
10. Review with user

Keep the process conversational and collaborative.

---

## Workflow Diagram

```
┌─────────────────┐
│ Gather Reqs     │
└────────┬────────┘
         ▼
┌─────────────────┐
│ Create Outline  │
└────────┬────────┘
         ▼
┌─────────────────┐
│ Review w/ User  │◄────────────────┐
└────────┬────────┘                 │
         ▼                          │
┌─────────────────┐                 │
│ CREATE MANIFEST │ ← MANDATORY     │
└────────┬────────┘                 │
         ▼                          │
┌─────────────────┐                 │
│ Generate Images │                 │
│ (anchor first)  │                 │
└────────┬────────┘                 │
         ▼                          │
┌─────────────────┐                 │
│ VALIDATE ALL    │ ← MANDATORY     │
│ IMAGES EXIST    │                 │
└────────┬────────┘                 │
         ▼                          │
┌─────────────────┐                 │
│ Create PPTX     │                 │
└────────┬────────┘                 │
         ▼                          │
┌─────────────────┐                 │
│ VERIFY EMBEDDED │ ← MANDATORY     │
└────────┬────────┘                 │
         │ FAIL?───────────────────►│
         │                          │
         ▼ PASS                     │
┌─────────────────┐                 │
│ Review/Deliver  │─── Changes? ────┘
└─────────────────┘
```
