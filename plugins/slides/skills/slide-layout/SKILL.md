---
name: slide-layout
description: "Best practices for slide layout, visual hierarchy, and spatial organization. Use when designing slide structures, placing content, or arranging visual elements. Trigger phrases include: 'slide layout', 'visual hierarchy', 'slide design', 'content placement', 'slide structure'."
---

# Slide Layout Best Practices

Create clear, balanced, and visually effective slide layouts.

## Layout Fundamentals

### The Rule of Thirds
Divide slides into a 3x3 grid:
- Place key elements at intersection points
- Align content along grid lines
- Create visual balance through asymmetry

### Visual Hierarchy
Guide the eye through content in order of importance:
1. **Primary**: Headline/Title (largest, boldest)
2. **Secondary**: Key visual or main point
3. **Tertiary**: Supporting details
4. **Quaternary**: Source, page numbers

### White Space (Negative Space)
- **Margins**: Minimum 0.5" from all edges
- **Breathing room**: Space between elements = readability
- **Don't fill every corner**: Empty space is a design choice

## Image-First Layouts (Recommended)

**Prefer these layouts for visual impact and engagement.** They prioritize imagery over text-heavy slides.

### Hero Image Left (60/40)
```
┌─────────────────────────────────┐
│ Headline                        │
├───────────────────┬─────────────┤
│                   │             │
│                   │  • Point 1  │
│   HERO IMAGE      │  • Point 2  │
│   (60% width)     │  • Point 3  │
│                   │             │
└───────────────────┴─────────────┘
```
**Use for**: Feature showcases, product demos, case studies
**Image type**: `hero`
**Ratio**: 60% image / 40% text

### Hero Image Right (40/60)
```
┌─────────────────────────────────┐
│ Headline                        │
├─────────────┬───────────────────┤
│             │                   │
│  • Point 1  │                   │
│  • Point 2  │   HERO IMAGE      │
│  • Point 3  │   (60% width)     │
│             │                   │
└─────────────┴───────────────────┘
```
**Use for**: Explaining concepts, problem/solution, testimonials with photos
**Image type**: `hero`
**Ratio**: 40% text / 60% image

### Full-Width Image Strip
```
┌─────────────────────────────────┐
│ Headline                        │
├─────────────────────────────────┤
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░ FULL-WIDTH IMAGE ░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
├─────────────────────────────────┤
│ Supporting text or bullets      │
└─────────────────────────────────┘
```
**Use for**: Panoramic visuals, team photos, process flows
**Image type**: `hero` or `illustration`
**Ratio**: Image spans full width, ~40% of content height

### Full-Bleed Background with Overlay
```
┌─────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░ HEADLINE ON IMAGE ░░░░░░░░░░│
│░░░░ Subtitle or key point ░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└─────────────────────────────────┘
```
**Use for**: Title slides, section dividers, emotional impact, quotes
**Image type**: `background`
**Text**: Use dark overlay or light text shadow for readability

### Split Screen (50/50 with Full-Height Image)
```
┌────────────────┬────────────────┐
│                │                │
│                │   HEADLINE     │
│   FULL-HEIGHT  │                │
│   IMAGE        │   • Point 1    │
│                │   • Point 2    │
│                │   • Point 3    │
│                │                │
└────────────────┴────────────────┘
```
**Use for**: Before/after, contrast, problem/solution
**Image type**: `hero`
**Ratio**: True 50/50 split, no header

### Three-Image Row
```
┌─────────────────────────────────┐
│ Headline                        │
├──────────┬──────────┬───────────┤
│          │          │           │
│  IMAGE 1 │  IMAGE 2 │  IMAGE 3  │
│          │          │           │
├──────────┼──────────┼───────────┤
│ Caption  │ Caption  │  Caption  │
└──────────┴──────────┴───────────┘
```
**Use for**: Process steps, team members, feature comparison
**Image type**: `illustration` or `icon`
**Ratio**: Equal width columns

---

## Layout-to-Image-Type Mapping

Select the appropriate image type based on your chosen layout:

| Layout | Primary Image Type | Secondary Type | Aspect Ratio |
|--------|-------------------|----------------|--------------|
| Hero Image Left (60/40) | `hero` | - | 16:9 or 4:3 |
| Hero Image Right (40/60) | `hero` | - | 16:9 or 4:3 |
| Full-Width Strip | `hero` | `illustration` | 16:9 (wide) |
| Full-Bleed Background | `background` | - | 16:9 |
| Split Screen (50/50) | `hero` | - | 9:16 or 1:1 |
| Three-Image Row | `illustration` | `icon` | 1:1 or 4:3 |
| Title Only | `background` | - | 16:9 |
| Image + Text | `hero` | `illustration` | 16:9 or 4:3 |

### Image Type Definitions

| Type | Size | Purpose | Typical Content |
|------|------|---------|-----------------|
| `background` | Full slide | Ambient/decorative | Gradients, patterns, abstract |
| `hero` | 50-70% of slide | Main visual focus | Photos, illustrations, diagrams |
| `illustration` | 30-50% of slide | Explanatory | Concepts, processes, icons |
| `icon` | 10-15% of slide | Symbolic | Simple shapes, logos |

---

## Common Layout Patterns

### Title Only
```
┌─────────────────────────────────┐
│                                 │
│         TITLE HERE              │
│                                 │
│         Subtitle                │
│                                 │
└─────────────────────────────────┘
```
**Use for**: Opening slides, section dividers, emphasis

### Title + Content
```
┌─────────────────────────────────┐
│ Headline                        │
├─────────────────────────────────┤
│ • Bullet point one              │
│ • Bullet point two              │
│ • Bullet point three            │
│                                 │
└─────────────────────────────────┘
```
**Use for**: Standard content delivery

### Two Column (50/50)
```
┌─────────────────────────────────┐
│ Headline                        │
├───────────────┬─────────────────┤
│               │                 │
│  Left Column  │  Right Column   │
│               │                 │
└───────────────┴─────────────────┘
```
**Use for**: Comparisons, before/after, two concepts

### Two Column (30/70 or 70/30)
```
┌─────────────────────────────────┐
│ Headline                        │
├─────────┬───────────────────────┤
│         │                       │
│  Icon   │  Content/Bullets      │
│         │                       │
└─────────┴───────────────────────┘
```
**Use for**: Icon + explanation, sidebar info

### Image + Text
```
┌─────────────────────────────────┐
│ Headline                        │
├───────────────┬─────────────────┤
│               │                 │
│    IMAGE      │  • Point one    │
│               │  • Point two    │
│               │  • Point three  │
└───────────────┴─────────────────┘
```
**Use for**: Product features, case studies

### Full-Bleed Image + Overlay
```
┌─────────────────────────────────┐
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░ HEADLINE ON IMAGE ░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
│░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░│
└─────────────────────────────────┘
```
**Use for**: Emotional impact, hero shots, quotes

### Three Column
```
┌─────────────────────────────────┐
│ Headline                        │
├──────────┬──────────┬───────────┤
│          │          │           │
│  Col 1   │  Col 2   │  Col 3    │
│          │          │           │
└──────────┴──────────┴───────────┘
```
**Use for**: Three items, process steps, comparisons

### Quote Layout
```
┌─────────────────────────────────┐
│                                 │
│    "Quote text goes here,       │
│     centered and prominent."    │
│                                 │
│              — Attribution      │
│                                 │
└─────────────────────────────────┘
```
**Use for**: Testimonials, key statements

## Alignment Principles

### Consistency is Key
- Choose one alignment style and stick to it
- Left-align body text (easier to read)
- Center-align titles if using centered layouts
- Never mix left and center alignment on same slide

### Edge Alignment
- Align elements to invisible grid lines
- Text left edges should align vertically
- Images should share alignment with text

### Optical Alignment
Sometimes mathematical alignment looks "off":
- Large shapes may need slight adjustment
- Text in shapes should have extra padding
- Pointed objects (triangles) need optical correction

## Image Placement

### Size Matters
- **Hero images**: 50-70% of slide area
- **Supporting images**: 30-40% of slide area
- **Icons**: 10-15% of slide area

### Placement Guidelines
- Images on left = text on right (or vice versa)
- Never center small images alone
- Full-bleed images work best for impact
- Maintain consistent image sizes across slides

### Image Don'ts
- ❌ Stretch or distort aspect ratios
- ❌ Use low-resolution/pixelated images
- ❌ Place text over busy image areas
- ❌ Crowd multiple images together

## Charts and Tables

### Chart Placement
- Give charts room to breathe (50%+ of content area)
- Use title + chart layout (headline above)
- Or two-column with bullets explaining chart

### Table Guidelines
- Simplify: show only essential data
- Header row: distinct styling
- Alternate row colors for readability
- Right-align numbers, left-align text

## Spacing Standards

### Recommended Measurements (16:9 slides)
| Element | Spacing |
|---------|---------|
| Outer margins | 0.5" - 0.75" |
| Between headline and content | 0.3" - 0.5" |
| Between bullet points | 0.15" - 0.25" |
| Between columns | 0.4" - 0.6" |
| Icon to text | 0.2" - 0.3" |

### Consistent Spacing
- Use the same spacing throughout your deck
- Create a mental grid and stick to it
- Uneven spacing = amateur look

## Responsive Considerations

### Different Viewing Contexts
- **Projected**: Larger text, high contrast
- **Laptop screen**: More detail possible
- **Printed handouts**: Ensure readability in B&W
- **Shared virtually**: Consider screen sharing quality

### Safe Zones
- Keep critical content away from edges
- Bottom 10%: Often cut off in presentations
- Top area: May be obscured by room lighting

## Layout Selection Guide

| Content Type | Recommended Layout |
|--------------|-------------------|
| Opening/Title | Title Only |
| Section header | Title Only or Quote |
| List of points | Title + Content |
| Comparison | Two Column 50/50 |
| Feature + visual | Image + Text |
| Three concepts | Three Column |
| Data/Chart | Title + Chart (full width) |
| Testimonial | Quote Layout |
| Closing/CTA | Title Only or Title + Content |

## Quick Checklist

Before finalizing layout:
- [ ] Is there clear visual hierarchy?
- [ ] Are margins consistent?
- [ ] Do elements align to a grid?
- [ ] Is there enough white space?
- [ ] Would this read well from the back of a room?
