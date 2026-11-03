---
type: Operation
title: focused ion beam milling
description: Focused ion beam milling is an ion-beam machining method used to cut micron-scale pillars and cantilever specimens from bulk material, with current stepped down across stages.
tags:
- focused ion beam
- micro-machining
- micro-cantilever
- ion damage
- milling current
- specimen preparation
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0347
  resource: /references/R0347.md
  title: 'Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Focused ion beam (FIB) milling is an ion-beam machining technique used to isolate micron-sized crystal pillars from bulk samples and to cut and finish micro-cantilever specimens. The milling is performed in stages of decreasing beam current. Surface damage from the ion beam can influence the deformation response of the specimen.

# Key facts

### Staging and currents
- FIB milling is done in three phases: rough cut at about 10 nA, closer cut at about 500 pA, and precision cut at about 80 pA to reduce tapering [^R0011]
- Pillars are isolated from bulk samples in three stages of decreasing current [^R0011]
- A micro-cantilever was cut by FIB milling at 500 pA and 30 keV as the finishing current [^R0347]

### Geometry and damage
- The finished micro-cantilever had a beam width of 8.64 micrometres and a thickness of 7.05 micrometres [^R0347]
- A beam thickness above 5 micrometres was chosen to reduce shear localization and ion beam damage influence [^R0347]
- FIB cutting and finishing can introduce surface damage that promotes localization [^R0347]

# Practical guidance
- Use a precision cut at about 80 pA to reduce tapering [^R0011]
- Keep the beam thickness above 5 micrometres to reduce shear localization and ion beam damage influence [^R0347]

# Related concepts

- [microcompression](/testing_characterisation/microcompression.md)
- [transmission electron microscopy](/testing_characterisation/transmission-electron-microscopy.md)
- [size effect in micro-scale plasticity](/hardening_microstructure/size-effect-in-micro-scale-plasticity.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 23, 24
[^R0347]: Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending (2010), p. 2
