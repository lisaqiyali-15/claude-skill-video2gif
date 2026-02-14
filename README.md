# video2gif Skill

Convert video files to GIFs optimized for demos and email sharing.

## Installation

**Required:** Install ffmpeg first
```bash
brew install ffmpeg
```

## Usage

In Claude Code, use the `/video2gif` skill:

```bash
# Basic usage
/video2gif demo.mp4

# With custom output name
/video2gif demo.mp4 output.gif

# Optimize for smaller file
/video2gif demo.mp4 demo.gif --width 600 --fps 10

# Limit to first 30 seconds
/video2gif demo.mp4 demo.gif --max-duration 30
```

## Features

- ✅ Auto-optimized for email-friendly file sizes
- ✅ Warns if video is too long
- ✅ Smart defaults: 800px width, 15 FPS
- ✅ 2-pass conversion for better quality
- ✅ File size reporting and optimization tips

## Limitations

- Videos >30s will be 10-30MB (may exceed email limits)
- Videos >60s will be 50-100MB+ (too large for email)
- GIFs only support 256 colors (best for UI demos, not photos)
- Email attachment limits are typically 10-25MB

## File Size Estimates

| Duration | Settings | Approx Size |
|----------|----------|-------------|
| 10 sec | 800px, 15fps | ~5-8 MB |
| 20 sec | 800px, 15fps | ~10-15 MB |
| 30 sec | 800px, 15fps | ~15-20 MB |
| 30 sec | 600px, 10fps | ~8-12 MB |

## Tips for Smaller Files

1. Keep videos under 30 seconds
2. Use `--width 600` for smaller files
3. Use `--fps 10` for less smooth but smaller files
4. Trim your video before conversion
5. Combine options: `--width 600 --fps 10 --max-duration 30`
