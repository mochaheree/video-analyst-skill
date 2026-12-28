# Tooling and execution

## Tool priority

1. **FFprobe** — authoritative container/stream metadata.
2. **FFmpeg** — frame/audio extraction and conversion.
3. **PySceneDetect** — candidate scene boundaries.
4. **OpenCV** — image sampling, frame comparison, basic motion cues.
5. **Vision-capable model** — semantic interpretation of sampled frames.
6. **Audio tools** — waveform, speech transcription, beat/onset clues when available.

## Preflight commands

```bash
ffprobe -v error -show_format -show_streams -of json INPUT
ffmpeg -i INPUT -vf "fps=1/2" OUTPUT/frame_%04d.jpg
```

Use the provided Python scripts where practical. Quote paths containing spaces.

## Dependency fallback

- No FFprobe: report that technical metadata is incomplete; do not invent it.
- No PySceneDetect: sample frames and identify candidate scene boundaries manually.
- No OpenCV: use FFmpeg for extraction.
- No audio decoder: omit detailed audio analysis and state why.
- No vision model: provide metadata and frame inventory only; do not claim semantic visual analysis.

## Evidence discipline

Use labels:
- **Observed:** directly visible or returned by a tool.
- **Measured:** calculated from metadata or timestamps.
- **Inferred:** likely explanation supported by multiple cues.
- **Speculative:** plausible but not verifiable from the supplied video.

Confidence:
- **High:** clear evidence or direct measurement.
- **Medium:** reasonable interpretation, more than one explanation possible.
- **Low:** ambiguous, occluded, low resolution, or based on sparse samples.

Never infer proprietary software or exact plugins solely from appearance.
