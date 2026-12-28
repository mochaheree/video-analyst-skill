# Segmentation and sampling workflow

1. Read duration and frame rate from FFprobe.
2. If PySceneDetect is available, generate candidate cuts with a conservative threshold.
3. Review candidate boundaries; flashes, strobes, and rapid exposure changes may create false cuts.
4. If scene detection is unavailable, sample a coarse grid across the duration.
5. For each scene, sample:
   - near the beginning;
   - around the middle;
   - near the end;
   - extra frames around major motion, transition, text reveal, or beat event.
6. For a long clip, prioritize representative scenes and ask before spending excessive compute on exhaustive inspection.
7. Save frames with timestamps in filenames or a manifest.
8. Maintain a scene table with start, end, duration, sampled frames, and notes.

Suggested adaptive starting points (not rigid rules):
- Quick: 6–12 frames total for a short clip.
- Standard: 2–5 frames per scene, depending on scene length and complexity.
- Deep: 5–12 frames per scene plus targeted transition samples.
- Frame-focused: dense samples in the requested interval, typically 2–10 fps depending on motion speed.

These are starting points. Adjust for duration, resolution, complexity, and user objective.
