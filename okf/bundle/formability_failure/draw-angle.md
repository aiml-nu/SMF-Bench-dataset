---
type: Property
title: draw angle
description: The angle between the inclined wall of a formed sheet part and the initial flat sheet, which sets the formability limit for single-pass forming.
tags:
- sheet metal
- draw angle
- formability
- AISF
- wall angle
- fracture limit
sources:
- id: R0445
  resource: /references/R0445.md
  title: Revisiting the fundamentals of single point incremental forming by means of membrane analysis
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The draw angle is the angle between the inclined wall of a formed part and the initial flat sheet, equal to pi/2 minus the semi-cone angle [^R0445]. It is the maximum wall angle a sheet can reach in one pass without tearing, and it serves as the material formability benchmark for single pass AISF [^R0492][^R0445]. Its maximum value depends on material and thickness [^R0492].

# Key facts

### Definition and geometry
- The draw angle is the angle between the inclined wall and the initial flat configuration of the sheet, and equals pi/2 minus the semi-cone angle [^R0445].
- With a constant draw angle the inclined wall of the sheet maintains its geometry after forming [^R0445].

### Formability limit
- There is a limit on the maximum draw angle that can be formed in one pass; beyond it the sheet thins to fracture [^R0492].
- The largest design draw angle of a part must be less than the material maximum draw angle phi_max for the part to be formed without tearing [^R0492].
- Increasing draw angle reduces wall thickness until fracture occurs, so phi_max is a material and thickness dependent formability limit [^R0492].
- Embedding the part in the sheet surface can reduce the largest design draw angle, allowing single pass forming [^R0492].
- Research indicates a relationship between maximum draw angle and major strain at fracture [^R0492].

### Thickness and process decisions
- Sheet thickness strongly depends on draw angle, which can produce an inhomogeneous thickness distribution in the final part [^R0492].
- Knowing the maximum draw angle for a given material and thickness lets a designer decide whether a part can be made in one pass or needs two or more passes [^R0492].

### Benchmark values
- Benchmark tests use a cone with base diameter 72 mm and height 40 mm, run to tearing failure [^R0492].
- Pyramid tests on DC04 and AA 1100 showed a process fracture limit of about 65 degrees [^R0492].

# Equations
- $\psi = \pi/2 - \alpha$, where $\psi$ is the draw angle and $\alpha$ is the semi-cone angle [^R0445].
- $\phi_{max}$ is the maximum draw (wall) angle that can be formed in one pass without fracture [^R0492].
- $\phi_{max}=8.5t_0+60.7^{\circ}$ for AA 3003-O, where $t_0$ is the initial thickness in mm [^R0492].
- $\phi_{max}=3.3t_0+58.3^{\circ}$ for AA 5754-O, where $t_0$ is the initial thickness in mm [^R0492].

# Practical guidance
- Compare the largest design draw angle of the part with phi_max for the chosen material and thickness; the design must keep it below phi_max to form without tearing [^R0492].
- If the part exceeds phi_max in one pass, plan two or more passes [^R0492].
- Consider embedding the part in the sheet surface to reduce the largest design draw angle and allow single pass forming [^R0492].

# Related concepts

- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [sine law thickness relation](/springback_residual/sine-law-thickness-relation.md)
- [asymmetric incremental sheet forming](/process_design_simulation/asymmetric-incremental-sheet-forming.md)
- [formability](/formability_failure/formability.md)
- [spinnability](/formability_failure/spinnability.md)
- [sine law](/plasticity/sine-law.md)

[^R0445]: Revisiting the fundamentals of single point incremental forming by means of membrane analysis (2008), p. 1, 6
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 7, 8, 23, 24
