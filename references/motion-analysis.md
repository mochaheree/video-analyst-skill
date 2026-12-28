# Motion analysis

Separate camera motion from subject/object motion.

## Camera movement
- Static/locked-off
- Pan / tilt
- Dolly / tracking / lateral move
- Push-in / pull-out
- Zoom (optical/digital cannot always be distinguished)
- Handheld / shake
- Crane / jib / aerial
- Roll / orbit / arc
- Simulated 2D or 3D camera movement

## Subject and graphic movement
- Translation, rotation, scale, deformation, reveal, morph, particle motion.
- Direction, speed, acceleration, deceleration, repetition, loop behavior.
- Screen-space movement versus apparent depth movement.
- Parallax and layer separation.

## Timing and easing
Describe timing in seconds or frames only when measurable. Otherwise use qualitative terms:
- linear;
- ease-in / ease-out / ease-in-out;
- overshoot / bounce;
- abrupt snap;
- staggered / cascading;
- rhythmic / beat-synced.

## Analysis method
Compare sequential timestamped frames. Note position changes, scale changes, direction, and duration. Sparse sampling can miss fast motion; request or extract denser frames around uncertain events.

Do not call every apparent enlargement a zoom: it may be a camera push, subject approach, crop animation, or scale keyframe. List alternatives when ambiguous.
