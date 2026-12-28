# Frame-focused analysis

Use when the user requests frame-by-frame analysis or specifies a time interval.

1. Confirm the target interval and whether they mean every encoded frame or dense representative sampling.
2. Read source FPS and calculate frame numbers only from verified metadata.
3. Extract frames at the requested density.
4. Create a frame ledger: frame index, timestamp, visible change, motion, transition/effect, evidence notes.
5. For long/high-FPS intervals, explain the volume and offer a manageable sampling rate unless exhaustive extraction is explicitly required.
6. Never claim every frame was inspected unless all frames were actually extracted and reviewed.
