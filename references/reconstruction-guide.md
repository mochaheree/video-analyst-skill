# Reconstruction guide

The goal is a practical, original recreation plan based on observed techniques—not a claim to recover the original project file.

## Translate analysis into production decisions

For every important scene, define:
1. Intended visual outcome.
2. Required source assets.
3. Layer/compositing structure.
4. Motion and timing.
5. Transition into and out of the scene.
6. Audio synchronization.
7. Export and quality checks.

## Software recommendations

Recommend tools by task, not by unsupported guesses about the original creator:
- Editing: DaVinci Resolve, Premiere Pro, or equivalent.
- Motion graphics: After Effects, Blender, Cavalry, or equivalent.
- 3D: Blender or another suitable 3D package.
- VJ playback: Resolume or the user's target playback system.
- Image work: Photoshop, Affinity Photo, or equivalent.
- Audio: Audition, Reaper, or equivalent.

Give a lightweight alternative where possible.

## Recreation fidelity

Classify elements:
- **Directly reproducible:** timing, broad composition, basic typography, simple transitions.
- **Requires assets:** logos, footage, product imagery, specific textures, fonts.
- **Requires further measurement:** complex camera path, exact easing, 3D geometry, particle behavior, hidden compositing.
- **Cannot be recovered from reference alone:** original project structure, source footage, exact plugin settings, proprietary assets.

## Prompt writing

If the user wants AI generation prompts:
- Write prompts per scene/shot, not one vague prompt for the whole video.
- Specify subject, environment, composition, lighting, palette, movement, camera, duration, aspect ratio, and continuity constraints.
- Avoid asking an image model to generate exact text/logos; recommend adding typography in post when precision matters.
- Include negative constraints only when they address likely failure modes.
