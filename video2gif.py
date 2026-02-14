#!/usr/bin/env python3
"""
Video to GIF Converter
Optimized for quick demos and email sharing

Usage:
    python video2gif.py input.mp4 output.gif
    python video2gif.py input.mp4 output.gif --width 600 --fps 10
    python video2gif.py input.mp4 output.gif --max-duration 30

Requirements:
    - ffmpeg (install via: brew install ffmpeg)
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path


def check_ffmpeg():
    """Check if ffmpeg is installed"""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def get_video_duration(input_file):
    """Get video duration in seconds"""
    try:
        cmd = [
            'ffprobe', '-v', 'error',
            '-show_entries', 'format=duration',
            '-of', 'default=noprint_wrappers=1:nokey=1',
            input_file
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return float(result.stdout.strip())
    except Exception as e:
        print(f"⚠️  Warning: Could not determine video duration: {e}")
        return None


def convert_to_gif(input_file, output_file, width=800, fps=15, max_duration=None):
    """
    Convert video to GIF using ffmpeg with optimized 2-pass palette generation

    Args:
        input_file: Path to input video
        output_file: Path to output GIF
        width: Width in pixels (height auto-scaled to maintain aspect ratio)
        fps: Frames per second
        max_duration: Maximum duration in seconds (None = no limit)
    """

    # Check input file exists
    if not os.path.exists(input_file):
        print(f"❌ Error: Input file '{input_file}' not found")
        sys.exit(1)

    # Get video duration
    duration = get_video_duration(input_file)
    if duration:
        print(f"📹 Video duration: {duration:.1f} seconds")

        # Warn about long videos (skip prompt if max_duration is set)
        if duration > 60 and not max_duration:
            print(f"⚠️  WARNING: Video is {duration:.1f}s long. GIF will be VERY large (likely 50-100MB+)")
            print("   Recommended: Trim video to <30 seconds for email-friendly file sizes")
            response = input("   Continue anyway? (y/n): ")
            if response.lower() != 'y':
                print("❌ Conversion cancelled")
                sys.exit(0)
        elif duration > 60 and max_duration:
            print(f"⚠️  Video is {duration:.1f}s but will be trimmed to {max_duration}s")
        elif duration > 30 and not max_duration:
            print(f"⚠️  Note: Video is {duration:.1f}s. GIF will be 10-30MB (may exceed some email limits)")

    # Build filter string
    filters = f"fps={fps},scale={width}:-1:flags=lanczos"

    # Add duration limit if specified
    duration_filter = f"-t {max_duration}" if max_duration else ""

    # Create palette file path
    palette_file = "/tmp/palette.png"

    print(f"\n🎨 Generating optimized color palette...")

    # Step 1: Generate palette
    palette_cmd = [
        'ffmpeg', '-v', 'warning',
        *(['-t', str(max_duration)] if max_duration else []),
        '-i', input_file,
        '-vf', f"{filters},palettegen=stats_mode=diff",
        '-y', palette_file
    ]

    try:
        subprocess.run(palette_cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error generating palette: {e}")
        sys.exit(1)

    print(f"🎬 Converting to GIF (width={width}px, fps={fps})...")

    # Step 2: Generate GIF using palette
    gif_cmd = [
        'ffmpeg', '-v', 'warning',
        *(['-t', str(max_duration)] if max_duration else []),
        '-i', input_file,
        '-i', palette_file,
        '-lavfi', f"{filters}[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle",
        '-y', output_file
    ]

    try:
        subprocess.run(gif_cmd, check=True)

        # Get output file size
        size_mb = os.path.getsize(output_file) / (1024 * 1024)

        print(f"\n✅ Success! GIF created: {output_file}")
        print(f"📦 File size: {size_mb:.2f} MB")

        # Provide feedback on file size
        if size_mb > 25:
            print("⚠️  File is >25MB - too large for most email services")
            print("   Try: --width 600 --fps 10 or trim the video shorter")
        elif size_mb > 10:
            print("⚠️  File is >10MB - may exceed some email limits (Gmail is 25MB)")
        else:
            print("✅ File size is email-friendly!")

    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating GIF: {e}")
        sys.exit(1)
    finally:
        # Clean up palette file
        if os.path.exists(palette_file):
            os.remove(palette_file)


def main():
    parser = argparse.ArgumentParser(
        description='Convert video to GIF optimized for demos and email sharing',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python video2gif.py demo.mp4 demo.gif
  python video2gif.py demo.mp4 demo.gif --width 600 --fps 10
  python video2gif.py demo.mp4 demo.gif --max-duration 30

Tips for smaller file sizes:
  - Keep videos under 30 seconds
  - Use --width 600 for smaller files
  - Use --fps 10 for less smooth but smaller files
  - Trim your video before conversion
        """
    )

    parser.add_argument('input', help='Input video file')
    parser.add_argument('output', help='Output GIF file')
    parser.add_argument('--width', type=int, default=800,
                       help='Width in pixels (default: 800)')
    parser.add_argument('--fps', type=int, default=15,
                       help='Frames per second (default: 15)')
    parser.add_argument('--max-duration', type=float, default=None,
                       help='Maximum duration in seconds (cuts video if longer)')

    args = parser.parse_args()

    # Check ffmpeg is installed
    if not check_ffmpeg():
        print("❌ Error: ffmpeg is not installed")
        print("   Install with: brew install ffmpeg")
        sys.exit(1)

    # Convert
    convert_to_gif(
        args.input,
        args.output,
        width=args.width,
        fps=args.fps,
        max_duration=args.max_duration
    )


if __name__ == '__main__':
    main()
