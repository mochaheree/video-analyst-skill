#!/usr/bin/env python3
"""Extract representative frames at evenly spaced timestamps using OpenCV."""
import argparse, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--out", type=Path, default=Path("video-analysis/frames"))
    p.add_argument("--count", type=int, default=12)
    p.add_argument("--start", type=float, default=0.0)
    p.add_argument("--end", type=float, default=None)
    p.add_argument("--jpeg-quality", type=int, default=92)
    args = p.parse_args()

    if args.count < 1:
        sys.exit("--count must be >= 1")
    try:
        import cv2
    except ImportError:
        sys.exit("OpenCV missing. Install requirements: python -m pip install -r scripts/requirements.txt")

    cap = cv2.VideoCapture(str(args.video))
    if not cap.isOpened():
        sys.exit(f"Could not open video: {args.video}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    duration = frame_count / fps if fps and fps > 0 else 0
    start = max(0.0, args.start)
    end = min(args.end if args.end is not None else duration, duration)
    if end <= start:
        sys.exit("Invalid interval: end must be greater than start.")

    args.out.mkdir(parents=True, exist_ok=True)
    # Midpoint sampling avoids repeatedly selecting exact boundary frames.
    if args.count == 1:
        times = [(start + end) / 2]
    else:
        step = (end - start) / args.count
        times = [start + step * (i + 0.5) for i in range(args.count)]

    manifest = []
    for idx, sec in enumerate(times, 1):
        cap.set(cv2.CAP_PROP_POS_MSEC, sec * 1000)
        ok, frame = cap.read()
        if not ok:
            manifest.append({"timestamp_seconds": round(sec, 3), "status": "read_failed"})
            continue
        actual_frame = int(cap.get(cv2.CAP_PROP_POS_FRAMES)) - 1
        actual_sec = actual_frame / fps if fps and fps > 0 else sec
        name = f"frame_{idx:04d}_{actual_sec:010.3f}s.jpg"
        path = args.out / name
        cv2.imwrite(str(path), frame, [cv2.IMWRITE_JPEG_QUALITY, args.jpeg_quality])
        manifest.append({
            "file": name,
            "requested_timestamp_seconds": round(sec, 3),
            "actual_timestamp_seconds": round(actual_sec, 3),
            "frame_index": actual_frame,
            "status": "ok"
        })

    cap.release()
    metadata = {
        "source": str(args.video.resolve()),
        "fps": fps,
        "frame_count": int(frame_count),
        "duration_seconds": duration,
        "interval": [start, end],
        "frames": manifest
    }
    (args.out / "manifest.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(json.dumps(metadata, indent=2))

if __name__ == "__main__":
    main()
