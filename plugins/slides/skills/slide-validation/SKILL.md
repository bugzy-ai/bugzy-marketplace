---
name: slide-validation
description: "Pre-delivery validation checklist for slide presentations. Use when verifying images are embedded, checking file sizes, and ensuring presentation quality. Trigger phrases include: 'validate presentation', 'check images embedded', 'verify slides', 'pre-delivery check'."
---

# Slide Validation Checklist

A mandatory pre-delivery checklist to ensure all generated images are properly embedded and the presentation is ready for delivery.

## When to Use This Checklist

Run this validation:
- After PPTX creation, before delivery
- When troubleshooting missing images
- Before marking presentation complete
- If PPTX file size seems too small

---

## 1. File Size Analysis

The most reliable indicator of embedded images is file size comparison.

### Quick Check Command

```bash
# Get PPTX size in bytes
PPTX_SIZE=$(stat -f%z presentation.pptx 2>/dev/null || stat -c%s presentation.pptx)
echo "PPTX size: $PPTX_SIZE bytes ($(($PPTX_SIZE / 1024)) KB)"

# Get total image size
IMAGE_TOTAL=$(du -cb ./slides-images/*.png 2>/dev/null | tail -1 | cut -f1 || \
              du -c ./slides-images/*.png | tail -1 | awk '{print $1 * 1024}')
echo "Images total: $IMAGE_TOTAL bytes ($(($IMAGE_TOTAL / 1024)) KB)"

# Calculate ratio
if [ "$IMAGE_TOTAL" -gt 0 ]; then
  RATIO=$((PPTX_SIZE * 100 / IMAGE_TOTAL))
  echo "PPTX/Images ratio: ${RATIO}%"
fi
```

### Size Ratio Interpretation

| Ratio | Status | Meaning | Action |
|-------|--------|---------|--------|
| > 80% | GOOD | All images likely embedded | Proceed to visual check |
| 50-80% | OK | Images embedded with compression | Verify visually |
| 20-50% | WARNING | Some images may be missing | Check manifest statuses |
| < 20% | CRITICAL | Images NOT embedded | Re-create PPTX |

### Why This Works

- PPTX files contain images as embedded media
- Even with compression, embedded images add significant size
- A 10-slide deck with 10 images should be several MB, not KB
- If PPTX is under 100KB with images, they're likely not embedded

---

## 2. Manifest Completion Check

Verify all images reached `embedded` status.

### Status Verification

```yaml
# Check image-manifest.yaml
# ALL images should show: status: embedded

images:
  - id: slide-01-bg
    status: embedded  # REQUIRED

  - id: slide-02-bg
    status: embedded  # REQUIRED

  - id: slide-03-hero
    status: generated  # PROBLEM - not yet embedded!
```

### Status Summary

Count statuses in manifest:

| Status | Count | Issue |
|--------|-------|-------|
| `pending` | > 0 | Images not generated |
| `generated` | > 0 | Images not embedded in PPTX |
| `embedded` | = total | All OK |

### Quick Status Check

```bash
# Count each status (manual verification)
grep -c "status: pending" image-manifest.yaml || echo "0 pending"
grep -c "status: generated" image-manifest.yaml || echo "0 generated"
grep -c "status: embedded" image-manifest.yaml || echo "0 embedded"
```

---

## 3. Visual Inspection Checklist

Even if file sizes look good, perform visual verification.

### Slide-by-Slide Check

For each slide with an assigned image:

- [ ] Image is visible (not a placeholder or broken icon)
- [ ] Image is on the correct slide number
- [ ] Image type matches manifest (background vs hero vs illustration)
- [ ] Image is properly positioned (not cut off or misaligned)
- [ ] Image style is consistent with other slides
- [ ] Text is readable over image (if applicable)

### Red Flags

Look for these common embedding failures:

| Visual Issue | Likely Cause |
|--------------|--------------|
| White/gray placeholder box | Image path incorrect |
| "Image not found" icon | Image file missing |
| Stretched/distorted image | Wrong aspect ratio |
| Pixelated/blurry image | Low resolution source |
| Different style from others | Missing reference flag |
| Text unreadable on image | Missing overlay/shadow |

---

## 4. Common Issues and Fixes

### Issue: Images Not Embedded

**Symptoms:**
- PPTX file size < 20% of images total
- Placeholders instead of images in PPTX
- status stuck at `generated`

**Fixes:**
1. Check image paths in HTML/PPTX creation
2. Use absolute paths instead of relative
3. Verify images exist at specified paths
4. Re-run html2pptx with correct paths

### Issue: Style Inconsistent

**Symptoms:**
- Images look like they're from different presentations
- Color schemes clash between slides
- Mix of styles (flat/3D, minimal/detailed)

**Fixes:**
1. Check manifest: all non-anchor images should have `reference:` set
2. Regenerate inconsistent images with `--require-reference -r [anchor]`
3. Add "maintaining consistent style" to prompts

### Issue: Wrong Aspect Ratio

**Symptoms:**
- Images appear stretched or squished
- Aspect ratio validation warnings during generation
- Portrait images on landscape slides

**Fixes:**
1. Regenerate with correct `--aspect-ratio` flag
2. Use 16:9 for standard presentations
3. Check validation output after generation

### Issue: Images on Wrong Slides

**Symptoms:**
- Manifest shows correct slide numbers but visuals are misplaced
- Image IDs don't match slide content

**Fixes:**
1. Verify manifest `slide:` numbers match outline
2. Check HTML slide file naming convention
3. Ensure image references in HTML match manifest IDs

---

## 5. Pre-Delivery Signoff

Complete this checklist before delivery:

### Mandatory Checks

- [ ] File size ratio > 50% (PPTX vs images)
- [ ] All manifest statuses = `embedded`
- [ ] Visual inspection passed for all slides
- [ ] Style is consistent across all images
- [ ] No placeholder or broken image icons

### Quality Checks

- [ ] Text readable on all slides
- [ ] Colors match brand/theme
- [ ] Layouts are varied (not all text-heavy)
- [ ] Image-first layouts used where specified

### Final Verification

```bash
# Final file listing
ls -lah presentation.pptx
ls -lah ./slides-images/

# Confirm manifest is complete
cat image-manifest.yaml
```

---

## Quick Validation Script

Run this to perform basic automated checks:

```bash
#!/bin/bash
# slide-validation-check.sh

PPTX_FILE="${1:-presentation.pptx}"
IMAGE_DIR="${2:-./slides-images}"
MANIFEST="${3:-image-manifest.yaml}"

echo "=== Slide Validation Report ==="
echo ""

# Check PPTX exists
if [ ! -f "$PPTX_FILE" ]; then
    echo "ERROR: PPTX file not found: $PPTX_FILE"
    exit 1
fi

# Check image directory
if [ ! -d "$IMAGE_DIR" ]; then
    echo "ERROR: Image directory not found: $IMAGE_DIR"
    exit 1
fi

# File size analysis
PPTX_SIZE=$(stat -f%z "$PPTX_FILE" 2>/dev/null || stat -c%s "$PPTX_FILE")
IMAGE_COUNT=$(ls -1 "$IMAGE_DIR"/*.png 2>/dev/null | wc -l)
IMAGE_TOTAL=$(du -c "$IMAGE_DIR"/*.png 2>/dev/null | tail -1 | awk '{print $1}')

echo "PPTX: $(($PPTX_SIZE / 1024)) KB"
echo "Images: $IMAGE_COUNT files, ${IMAGE_TOTAL}KB total"

if [ "$IMAGE_TOTAL" -gt 0 ]; then
    # Convert IMAGE_TOTAL from KB to bytes for comparison
    IMAGE_TOTAL_BYTES=$((IMAGE_TOTAL * 1024))
    RATIO=$((PPTX_SIZE * 100 / IMAGE_TOTAL_BYTES))
    echo "Ratio: ${RATIO}%"

    if [ "$RATIO" -lt 20 ]; then
        echo "STATUS: CRITICAL - Images likely NOT embedded"
    elif [ "$RATIO" -lt 50 ]; then
        echo "STATUS: WARNING - Check embedding manually"
    else
        echo "STATUS: OK - Images appear embedded"
    fi
fi

echo ""

# Manifest check (if exists)
if [ -f "$MANIFEST" ]; then
    echo "=== Manifest Status ==="
    PENDING=$(grep -c "status: pending" "$MANIFEST" 2>/dev/null || echo 0)
    GENERATED=$(grep -c "status: generated" "$MANIFEST" 2>/dev/null || echo 0)
    EMBEDDED=$(grep -c "status: embedded" "$MANIFEST" 2>/dev/null || echo 0)

    echo "Pending: $PENDING"
    echo "Generated: $GENERATED"
    echo "Embedded: $EMBEDDED"

    if [ "$PENDING" -gt 0 ] || [ "$GENERATED" -gt 0 ]; then
        echo "STATUS: INCOMPLETE - Not all images embedded"
    else
        echo "STATUS: COMPLETE - All images embedded"
    fi
fi

echo ""
echo "=== Validation Complete ==="
```

---

## Summary

Before marking a presentation complete:

1. **File Size**: PPTX should be at least 50% of total image size
2. **Manifest**: All statuses must be `embedded`
3. **Visual**: Every slide's image is visible and correct
4. **Style**: Consistent look across all generated images

If any check fails, do not deliver. Fix the issue and re-validate.
