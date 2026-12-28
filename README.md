# Video Analyst — Claude Code Skill

A universal, adaptive video-analysis skill that produces both a technical breakdown and a recreation blueprint.

## Install

Clone into your project (run from the project root):

```bash
git clone https://github.com/mochaheree/video-analyst-skill.git .claude/skills/video-analyst
```

Or install it for all your projects:

```bash
git clone https://github.com/mochaheree/video-analyst-skill.git "$HOME/.claude/skills/video-analyst"
```

To update later, run `git pull` inside the cloned folder.

### Manual install

Copy the `video-analyst` directory into your project:

```text
your-project/
└── .claude/
    └── skills/
        └── video-analyst/
            ├── SKILL.md
            ├── references/
            ├── workflows/
            ├── templates/
            └── scripts/
```

Or install it for your user by placing it under `~/.claude/skills/video-analyst/` if that is your preferred Claude Code skill location.

Restart/reload Claude Code if the skill is not detected. Invoke it by asking Claude to use the `video-analyst` skill, or by using the skill's slash command if your Claude Code version exposes it.

### Other AI agents

`SKILL.md` is an open format that other coding agents also read. Clone the skill into the folder your agent uses:

| Agent | Project folder | User folder (all projects) |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| OpenAI Codex | `.agents/skills/` | `~/.agents/skills/` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/` | `~/.gemini/skills/` or `~/.agents/skills/` |
| Cursor | `.cursor/skills/` or `.agents/skills/` | `~/.cursor/skills/` or `~/.agents/skills/` |
| GitHub Copilot | `.github/skills/` or `.agents/skills/` | `~/.copilot/skills/` or `~/.agents/skills/` |

For every agent in the table except Claude Code, this one command works:

```bash
git clone https://github.com/mochaheree/video-analyst-skill.git .agents/skills/video-analyst
```

The agent needs a vision-capable model and permission to run local commands. This skill was written for Claude Code and has not been tested in the other agents. Folder locations can change, so check your agent's documentation if the skill is not detected.

## Requirements

Minimum:
- Claude Code with access to the local project files.
- FFmpeg and FFprobe recommended.
- Python 3.10+ recommended.

Optional Python packages:
- `opencv-python`
- `scenedetect[opencv]` (install package as `scenedetect[opencv]`; no leading space)
- `numpy`
- `Pillow`
- `librosa` (optional audio feature analysis; may require compatible NumPy/SciPy versions)

Install Python dependencies:

```bash
python -m pip install -r scripts/requirements.txt
```

Install FFmpeg separately using your operating system's package manager or the official FFmpeg distribution. Verify:

```bash
ffmpeg -version
ffprobe -version
```

## Quick start

```bash
python scripts/inspect_video.py "/path/to/reference.mp4"
python scripts/extract_frames.py "/path/to/reference.mp4" --out "./video-analysis/frames" --count 12
```

Then ask Claude Code:

> Use the video-analyst skill to analyze `./reference.mp4` in Standard mode. Produce both a technical breakdown and a recreation blueprint. Save the report under `./video-analysis/`.

## Modes

- **Quick:** overview and representative frames.
- **Standard:** default scene-by-scene analysis.
- **Deep:** dense sampling and detailed production plan.
- **Frame-focused:** concentrated inspection of a chosen interval.

## Important limitations

- Scene detection can miss subtle cuts or flag flashes as cuts. Verify boundaries visually.
- Metadata tools cannot infer the camera, editing software, plugins, or exact effects used.
- Motion estimation from sparse frames is approximate. Inspect additional frames for fast movement.
- Audio beat/onset analysis is not equivalent to musical understanding.
- The skill relies on a vision-capable model to interpret extracted frames; extraction scripts alone do not perform semantic analysis.
- URLs are not automatically downloadable. Use a permitted local copy or an authorized retrieval integration.

## License

Released under the [MIT License](LICENSE).
