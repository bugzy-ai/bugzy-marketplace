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
3. **Generate Images** - AI visuals using slide-image skill
4. **Create Presentation** - Final PDF/PPTX using pptx skill
5. **Review & Refine** - Iterate as needed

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
- Options: Title Only, Title + Content, Two Column, Image + Text, Full-Bleed Image, Quote, Three Column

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

## Step 4: Generate Images

For each slide with an image prompt:

1. Use the slide-image skill to generate images
2. Run the generation script:
   ```bash
   ${CLAUDE_PLUGIN_ROOT}/skills/slide-image/scripts/generate.py "[prompt]" --aspect-ratio 16:9 -o [output_path]
   ```
3. Create a `slides-images/` directory for generated images
4. Use reference images (`-r` flag) to maintain style consistency

### Image Generation Tips

- Generate title slide background first as style reference
- Use `--reference` for subsequent backgrounds to maintain consistency
- Save images with descriptive names: `slide-01-bg.png`, `slide-03-hero.png`
- Ask user to confirm image quality before proceeding

---

## Step 5: Create Presentation

Ask the user about output format:
- Default: PDF
- Alternative: PowerPoint (.pptx)
- Or both

### Using the PPTX Skill

Load the document-skills pptx skill for presentation generation.

For new presentations without a template, use the html2pptx workflow:
1. Create HTML files for each slide (720pt × 405pt for 16:9)
2. Reference generated images
3. Apply colors and typography from style decisions
4. Convert to PowerPoint using html2pptx.js
5. Optionally convert to PDF

### Presentation Creation Steps

1. Create a `presentation/` working directory
2. Generate HTML slides based on outline
3. Include generated images
4. Apply consistent styling
5. Convert to final format
6. Generate thumbnails for review

---

## Step 6: Review & Deliver

1. Generate thumbnail preview of all slides
2. Show user the result
3. Ask if any changes are needed
4. Make iterations as requested
5. Provide final file(s) to user

---

## Output Artifacts

By the end of the workflow, provide:
- `outline.md` - The slide outline document
- `slides-images/` - Generated images
- `presentation.pdf` or `presentation.pptx` - Final presentation
- `thumbnails/` - Preview images of slides

---

## Error Handling

- If image generation fails, inform user and offer to retry with modified prompt
- If GEMINI_API_KEY is not set, guide user to set it
- If dependencies are missing, provide installation instructions
- Save progress frequently so work isn't lost

---

## Quick Start Example

For a user who just types `/slides`:

1. Ask: "What presentation would you like to create today?"
2. Based on response, ask follow-up questions
3. Create outline with 5-7 slides
4. Generate 2-3 key images
5. Produce PDF output
6. Review with user

Keep the process conversational and collaborative.
