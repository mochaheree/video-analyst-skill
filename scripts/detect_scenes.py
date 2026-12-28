#!/usr/bin/env python3
"""Suggest scene boundaries using PySceneDetect. Boundaries require visual validation."""
import argparse, json, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--threshold", type=float, default=27.0)
    p.add_argument("--min-scene-seconds", type=float, default=0.5)
    p.add_argument("--out", type=Path, default=None)
    args = p.parse_args()

    try:
        from scenedetect import open_video, SceneManager
        from scenedetect.detectors import ContentDetector
    except ImportError:
        sys.exit('PySceneDetect missing. Install with: python -m pip install "scenedetect>=0.7"')

    video = open_video(str(args.video))
    manager = SceneManager()
    manager.add_detector(ContentDetector(
        threshold=args.threshold,
        min_scene_len=max(1, int(args.min_scene_seconds * video.frame_rate))
    ))
    manager.detect_scenes(video)
    # start_in_scene: a video without cuts is one full-length scene, not an empty list.
    scenes = manager.get_scene_list(start_in_scene=True)
    output = []
    for i, (start, end) in enumerate(scenes, 1):
        output.append({
            "scene": i,
            "start_seconds": round(start.seconds, 3),
            "end_seconds": round(end.seconds, 3),
            "duration_seconds": round(end.seconds - start.seconds, 3),
            "start_timecode": str(start),
            "end_timecode": str(end)
        })
    payload = {"source": str(args.video.resolve()), "scene_count": len(output),
               "warning": "Candidate boundaries only; verify flashes and rapid lighting changes.",
               "scenes": output}
    rendered = json.dumps(payload, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(rendered, encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
