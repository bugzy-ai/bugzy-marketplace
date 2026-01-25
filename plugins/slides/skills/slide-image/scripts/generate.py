#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "google-genai>=1.0.0",
#     "pillow>=10.0.0",
# ]
# ///
"""
Slide Image Generator - Gemini 3 Pro Image Generation for Presentations

Generate images using Google's Gemini 3 Pro Image API.
API key can be provided via --api-key or GEMINI_API_KEY environment variable.

Features:
- Style consistency via reference images (-r flag)
- Aspect ratio validation post-generation
- Mandatory reference enforcement (--require-reference)
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path


# Expected dimensions for aspect ratios (approximate, allowing 5% tolerance)
ASPECT_RATIO_SPECS = {
    "1:1": 1.0,
    "16:9": 16 / 9,  # 1.778
    "9:16": 9 / 16,  # 0.5625
    "4:3": 4 / 3,    # 1.333
    "3:4": 3 / 4,    # 0.75
}


def validate_aspect_ratio(image_path: Path, expected_ratio: str, tolerance: float = 0.15) -> tuple[bool, str]:
    """
    Validate that the generated image has the expected aspect ratio.

    Args:
        image_path: Path to the generated image
        expected_ratio: Expected aspect ratio string (e.g., "16:9")
        tolerance: Allowed deviation from expected ratio (default 15%)

    Returns:
        Tuple of (is_valid, message)
    """
    try:
        from PIL import Image

        with Image.open(image_path) as img:
            width, height = img.size
            actual_ratio = width / height
            expected = ASPECT_RATIO_SPECS.get(expected_ratio)

            if expected is None:
                return True, f"Unknown aspect ratio '{expected_ratio}', skipping validation"

            deviation = abs(actual_ratio - expected) / expected

            if deviation <= tolerance:
                return True, f"Aspect ratio OK: {width}x{height} ({actual_ratio:.3f}, expected {expected:.3f})"
            else:
                return False, (
                    f"Aspect ratio MISMATCH: {width}x{height} ({actual_ratio:.3f}) "
                    f"differs from expected {expected_ratio} ({expected:.3f}) by {deviation*100:.1f}%"
                )
    except Exception as e:
        return False, f"Could not validate aspect ratio: {e}"


def main():
    parser = argparse.ArgumentParser(
        description="Generate images for slides using Gemini 3 Pro Image"
    )
    parser.add_argument("prompt", help="Text prompt for image generation")
    parser.add_argument(
        "--api-key",
        help="Gemini API key (or set GEMINI_API_KEY env variable)",
    )
    parser.add_argument(
        "-o", "--output",
        help="Output file path (default: ./generated_TIMESTAMP.png)",
    )
    parser.add_argument(
        "-r", "--reference",
        action="append",
        help="Reference image path(s) for style/composition guidance (can be used multiple times)",
    )
    parser.add_argument(
        "--aspect-ratio",
        choices=["1:1", "16:9", "9:16", "4:3", "3:4"],
        default="16:9",
        help="Output aspect ratio (default: 16:9 for slides)",
    )
    parser.add_argument(
        "--require-reference",
        action="store_true",
        help="Require at least one reference image (for style consistency in non-anchor images)",
    )
    parser.add_argument(
        "--skip-aspect-validation",
        action="store_true",
        help="Skip post-generation aspect ratio validation",
    )

    args = parser.parse_args()

    # Validate require-reference flag
    if args.require_reference and not args.reference:
        print("Error: --require-reference specified but no reference image provided.", file=sys.stderr)
        print("Use -r/--reference to specify a style anchor image.", file=sys.stderr)
        print("", file=sys.stderr)
        print("For style consistency, all non-anchor images should reference the style anchor:", file=sys.stderr)
        print("  ./generate.py 'prompt' --require-reference -r ./slides-images/slide-01-bg.png -o output.png", file=sys.stderr)
        sys.exit(1)

    # Get API key from argument or environment
    api_key = args.api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Provide via --api-key or set GEMINI_API_KEY environment variable.", file=sys.stderr)
        sys.exit(1)

    # Import google.genai after argument parsing (faster --help)
    from google import genai
    from google.genai import types

    # Initialize client
    client = genai.Client(api_key=api_key)

    # Build content parts
    contents = []

    # Add reference images if provided
    if args.reference:
        for ref_path in args.reference:
            ref_file = Path(ref_path)
            if not ref_file.exists():
                print(f"Error: Reference image not found: {ref_path}", file=sys.stderr)
                sys.exit(1)

            # Determine mime type
            suffix = ref_file.suffix.lower()
            mime_types = {
                ".png": "image/png",
                ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg",
                ".webp": "image/webp",
                ".gif": "image/gif",
            }
            mime_type = mime_types.get(suffix, "image/png")

            # Read and encode image
            image_data = ref_file.read_bytes()
            contents.append(
                types.Part.from_bytes(data=image_data, mime_type=mime_type)
            )

    # Add the text prompt
    contents.append(args.prompt)

    # Generate image
    print(f"Generating image with prompt: {args.prompt}")
    if args.reference:
        print(f"Using {len(args.reference)} reference image(s) for style consistency")
    else:
        print("No reference image (this should be the style anchor)")
    print(f"Aspect ratio: {args.aspect_ratio}")

    try:
        response = client.models.generate_content(
            model="gemini-3-pro-image-preview",
            contents=contents,
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE", "TEXT"],
            ),
        )
    except Exception as e:
        print(f"Error generating image: {e}", file=sys.stderr)
        sys.exit(1)

    # Process response
    if not response.candidates or not response.candidates[0].content.parts:
        print("Error: No image generated. The model may have refused the prompt.", file=sys.stderr)
        if response.candidates and response.candidates[0].finish_reason:
            print(f"Finish reason: {response.candidates[0].finish_reason}", file=sys.stderr)
        sys.exit(1)

    # Find image in response parts
    image_data = None
    text_response = None
    mime_type = None

    for part in response.candidates[0].content.parts:
        if hasattr(part, "inline_data") and part.inline_data:
            image_data = part.inline_data.data
            mime_type = part.inline_data.mime_type
        elif hasattr(part, "text") and part.text:
            text_response = part.text

    if not image_data:
        print("Error: No image in response.", file=sys.stderr)
        if text_response:
            print(f"Model response: {text_response}", file=sys.stderr)
        sys.exit(1)

    # Determine output path and extension
    if args.output:
        output_path = Path(args.output)
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ext = ".png"
        if mime_type:
            ext_map = {
                "image/png": ".png",
                "image/jpeg": ".jpg",
                "image/webp": ".webp",
            }
            ext = ext_map.get(mime_type, ".png")
        output_path = Path(f"generated_{timestamp}{ext}")

    # Ensure parent directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Save image
    output_path.write_bytes(image_data)
    print(f"Image saved to: {output_path.absolute()}")

    if text_response:
        print(f"Model notes: {text_response}")

    # Post-generation aspect ratio validation
    if not args.skip_aspect_validation:
        is_valid, message = validate_aspect_ratio(output_path, args.aspect_ratio)
        if is_valid:
            print(f"Validation: {message}")
        else:
            print(f"WARNING: {message}", file=sys.stderr)
            print("", file=sys.stderr)
            print("The generated image may not match the expected aspect ratio.", file=sys.stderr)
            print("Consider regenerating or cropping the image.", file=sys.stderr)
            print("Use --skip-aspect-validation to suppress this warning.", file=sys.stderr)
            # Don't exit with error - image was still generated successfully
            # Just warn the user


if __name__ == "__main__":
    main()
