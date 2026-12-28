#!/usr/bin/env python3
"""Print video metadata using ffprobe. Requires FFmpeg/FFprobe on PATH."""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--json", action="store_true", help="Print raw ffprobe JSON")
    args = p.parse_args()

    if not args.video.is_file():
        sys.exit(f"Input file not found: {args.video}")
    if not shutil.which("ffprobe"):
        sys.exit("ffprobe not found. Install FFmpeg and ensure ffprobe is on PATH.")

    cmd = [
        "ffprobe", "-v", "error", "-show_format", "-show_streams",
        "-of", "json", str(args.video)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        sys.exit(result.stderr.strip() or "ffprobe failed")

    data = json.loads(result.stdout)
    if args.json:
        print(json.dumps(data, indent=2))
        return

    fmt = data.get("format", {})
    print(f"File: {args.video.resolve()}")
    print(f"Duration: {fmt.get('duration', 'unknown')} seconds")
    print(f"Size: {fmt.get('size', 'unknown')} bytes")
    print(f"Format: {fmt.get('format_name', 'unknown')}")
    for i, s in enumerate(data.get("streams", [])):
        print(f"\nStream {i} ({s.get('codec_type', 'unknown')}):")
        for key in ("codec_name", "profile", "width", "height", "pix_fmt",
                    "r_frame_rate", "avg_frame_rate", "sample_rate",
                    "channels", "channel_layout", "bit_rate", "duration"):
            if key in s:
                print(f"  {key}: {s[key]}")

if __name__ == "__main__":
    main()
