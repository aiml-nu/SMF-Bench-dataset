---
type: Operation
title: toolpath generation
description: Generation of tool motion programs (stylus trajectories, typically from CAD via contour or spiral strategies) that determine the final geometry and quality of incrementally formed parts.
tags:
- toolpath
- incremental forming
- SPIF
- CAM
- spiral toolpath
- z-level contour
sources:
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Toolpath generation creates the tool motion programs used in incremental sheet forming. The stylus trajectory, usually derived from CAD using z-level contours or spiral paths, dictates the final SPIF geometry because local deformations are superimposed along the path. Full 3D deformation simulation of every candidate toolpath is computationally impractical, so efficient generation algorithms are needed. [^R0146][^R0447]

# Key facts

### Strategies
- Contour toolpaths with fixed vertical increments are the most common strategy but leave transition marks and force peaks. [^R0492]
- Spiral toolpaths avoid step-down marks and typically give better surface finish than z-level paths, which have an abrupt downward transition between contours. [^R0492][^R0447]
- Toolpaths are usually contour finishing passes built from CAD and CAM, with step-down, roll-over and ramp transitions tailored to avoid defects. [^R0492]
- Single-stage and multi-stage forming strategies are developed for complex geometries. [^R0146]

### Transitions and start position
- The roll-over-all-surfaces setting starts the tool at the sheet surface so the tip does not contact the sheet too far below it, which would cause premature failure. [^R0492]
- Abrupt z-axis plunges at the same x-y location on each pass cause localized work hardening that can lead to visible flaws or fracture. [^R0492]

### Algorithm requirements
- Toolpath algorithms must account for springback, in-process part distortion and multi-feature interactions to meet dimensional accuracy, cycle time and surface finish. [^R0146]

### Feed rates
- Feed rates in incremental forming are much higher than conventional milling feeds, and a hemispherical tool does not have the chip-per-tooth limit that governs milling feeds. [^R0492]
- Hamilton and Jeswiet showed that tool speeds above 5 m/min can be used without significantly compromising surface finish or structural integrity. [^R0447]

# Practical guidance
- Use ramped transitions spaced around the perimeter instead of abrupt plunges at one x-y location. [^R0492]
- Start the roll-over-all-surfaces toolpath at the sheet surface. [^R0492]
- Prefer spiral toolpaths when surface finish is critical. [^R0447][^R0492]
- Tool speeds above 5 m/min can be considered without significantly compromising surface finish or structural integrity. [^R0447]

# Related concepts

- [double-sided incremental forming](/tooling_equipment/double-sided-incremental-forming.md)
- [springback](/springback_residual/springback.md)
- [dimensional accuracy](/quality_defects/dimensional-accuracy.md)
- [incremental depth](/tooling_equipment/incremental-depth.md)
- [scallop error](/quality_defects/scallop-error.md)
- [surface finish](/quality_defects/surface-finish.md)
- [step size](/process_design_simulation/step-size.md)
- [spiral toolpath](/process_design_simulation/spiral-toolpath.md)
- [part accuracy](/quality_defects/part-accuracy.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)

[^R0146]: Rapid Freeform Sheet Metal Forming Technology (RAFFT) (), p. 2
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 12, 13
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 14, 15, 16
