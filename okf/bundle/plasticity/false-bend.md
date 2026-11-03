---
type: Operation
title: false bend
description: A false bend is a deliberately added bend that is later flattened so it does not remain in the final shape, used to control strain, cross-bow, tip geometry and springback.
tags:
- sheet metal
- false bend
- springback
- cross-bow
- roll forming
- blank width
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A false bend is a bend deliberately introduced into a sheet metal element that is not part of the final shape and is flattened so the element ends straight. It is used to reach hidden bend lines, adjust leg angles, or cancel cross-bow in thick narrow sections. In roll forming, small false bends are added to profiles to produce overbend, relieve sharp tips, or compensate springback. [^R0490]

# Key facts

### Strain and length
- The material stretches during a false bend; when the element is straightened it does not contract, so the flattened element ends up slightly longer than before bending. [^R0490]

### Blank width
- For a false bend made with a sharp radius, the blank width calculation should use a slightly smaller than normal k factor for the first trial. [^R0490]
- A large radius false bend with k near 0.5 needs no blank width adjustment. [^R0490]

### Cross-bow and sections
- False bending can eliminate cross-bow in narrow closed sections formed from thick material, because the false bend flattens during bending of the legs. [^R0490]

### Strain distribution
- Sinus wave shaped false bending in the first pass spreads the forming over more elements and reduces internal stresses at the first forming pass compared with conventional forming. [^R0490]

### Roll tips
- Adding false bends adjacent to the final radius gives a larger effective radius at roll tips, avoiding sharp tips that chip; the arcs flatten at the last pass. [^R0490]

### Springback
- False bends can compensate springback for any angle, including partially closed sections, and are relatively flexible. [^R0490]

# Practical guidance
- For a sharp-radius false bend, start the blank width calculation with a slightly smaller than normal k factor for the first trial. [^R0490]
- For a large-radius false bend with k near 0.5, no blank width adjustment is needed. [^R0490]
- Use false bending to eliminate cross-bow in narrow closed sections of thick material. [^R0490]
- Add false bends next to the final radius in roll tooling to avoid sharp, chipping tips. [^R0490]

# Related concepts

- [k-factor](/springback_residual/k-factor.md)
- [cross-bow](/quality_defects/cross-bow.md)
- [first pass roll](/tooling_equipment/first-pass-roll.md)
- [overbending](/springback_residual/overbending.md)
- [roll edge radius](/tooling_equipment/roll-edge-radius.md)
- [springback](/springback_residual/springback.md)

[^R0490]: Roll Forming Handbook (2005), p. 109, 110, 127, 136, 144
