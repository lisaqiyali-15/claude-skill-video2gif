---
name: video2gif
description: Convert video files to GIFs optimized for demos and email sharing
---

## Instructions

This skill converts video files to GIF format, optimized for quick demos, colleague sharing, and email embedding.

**Key Features:**
- Smart file size optimization for email-friendly GIFs
- Auto-warns if video is too long (>30s recommended for email)
- 2-pass conversion for better quality
- Default settings: 800px width, 15 FPS
- Customizable quality settings

**Best for:**
- Product demos and feature walkthroughs
- Screen recordings to share with colleagues
- Email attachments (targets <10MB for reliable delivery)
- UI/workflow demonstrations

---

## Expected Input

$ARGUMENTS

**User can provide:**
- Just a video file path → auto-generates output filename
- Video file + output filename
- Video file + custom settings (width, fps, max duration)

---

## Workflow

### Step 1: Check Requirements

First, verify ffmpeg is installed:

```bash
which ffmpeg
```

If not found, inform the user:
```
⚠️  ffmpeg is required but not installed.

Install with: brew install ffmpeg

Once installed, re-run this skill.
```

### Step 2: Parse User Input

Parse the arguments to determine:
- Input video file path
- Output GIF path (if specified, otherwise auto-generate from input name)
- Custom settings: `--width`, `--fps`, `--max-duration`

**Examples of valid inputs:**
- `/video2gif demo.mp4`
- `/video2gif demo.mp4 output.gif`
- `/video2gif demo.mp4 demo.gif --width 600 --fps 10`
- `/video2gif demo.mp4 --max-duration 30`

### Step 3: Run Conversion

Execute the conversion script:

```bash
python3 ~/.claude/skills/video2gif/video2gif.py [input] [output] [options]
```

The script will:
1. Check video duration and warn if too long
2. Generate optimized color palette from the video
3. Create the GIF with smart defaults
4. Report file size and provide optimization tips if needed

### Step 4: Report Results

After successful conversion, inform the user:

```
✅ GIF created successfully!

📁 Output: [path-to-gif]
📦 File size: [size] MB

[File size assessment:]
- If <10MB: "✅ Email-friendly file size!"
- If 10-25MB: "⚠️ May exceed some email limits (Gmail max is 25MB)"
- If >25MB: "⚠️ Too large for most email services. Try: --width 600 --fps 10"
```

### Step 5: Provide Optimization Tips (if needed)

If the GIF is larger than expected, suggest optimizations:

```
💡 To reduce file size, try:
- Trim video to <30 seconds: --max-duration 30
- Reduce width: --width 600
- Lower frame rate: --fps 10
- Combine options: --width 600 --fps 10 --max-duration 30
```

---

## Technical Details

**Limitations to communicate:**
- Videos >30 seconds will produce large files (10-30MB)
- Videos >60 seconds will be VERY large (50-100MB+)
- GIFs only support 256 colors (best for UI, not photos)
- Email attachment limits are typically 10-25MB

**Optimal settings:**
- **Quick demos**: 800px, 15fps (default)
- **Smallest file**: 600px, 10fps
- **Duration**: <30 seconds for email

**File size estimates:**
| Duration | Settings | Approx Size |
|----------|----------|-------------|
| 10 sec | 800px, 15fps | ~5-8 MB |
| 20 sec | 800px, 15fps | ~10-15 MB |
| 30 sec | 800px, 15fps | ~15-20 MB |
| 30 sec | 600px, 10fps | ~8-12 MB |

---

## Error Handling

**If ffmpeg not installed:**
- Provide install command: `brew install ffmpeg`
- Do not attempt conversion

**If input file doesn't exist:**
- Confirm the file path with user
- Ask if they want to specify a different path

**If output file size is huge (>25MB):**
- Explain why (video too long, high resolution, high fps)
- Provide specific optimization commands
- Ask if they want to retry with optimized settings

---

## Usage Examples

**Simple conversion:**
```bash
/video2gif demo.mp4
# Creates demo.gif with default settings
```

**Custom output name:**
```bash
/video2gif demo.mp4 product-demo.gif
```

**Optimize for small file size:**
```bash
/video2gif demo.mp4 demo.gif --width 600 --fps 10
```

**Limit duration:**
```bash
/video2gif long-video.mp4 clip.gif --max-duration 30
```

**Full custom settings:**
```bash
/video2gif demo.mp4 optimized.gif --width 600 --fps 10 --max-duration 30
```
