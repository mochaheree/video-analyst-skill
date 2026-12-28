# Local analysis scripts

Run from the skill directory or provide the script's path.

```bash
python scripts/inspect_video.py input.mp4
python scripts/inspect_video.py input.mp4 --json
python scripts/extract_frames.py input.mp4 --out ./analysis/frames --count 16
python scripts/extract_frames.py input.mp4 --start 12 --end 20 --count 40 --out ./analysis/closeup
python scripts/detect_scenes.py input.mp4 --out ./analysis/scenes.json
```

Scripts create local analysis outputs only. They do not upload media or perform semantic interpretation.
