---
type: Operation
title: adaptive mesh refinement
description: Adaptive mesh refinement subdivides only those finite elements whose error indicator, such as the elemental bound gap in limit analysis, exceeds a threshold.
tags:
- mesh refinement
- adaptivity
- limit analysis
- finite elements
- h-refinement
- hanging nodes
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Adaptive mesh refinement is a finite element technique that measures an element-wise error and subdivides only those elements where the error is large. In limit analysis it is used to resolve slip lines and plastic regions. Refinement rules handle hanging nodes by subdividing neighbouring transition elements.

# Key facts

### Error measurement
- In limit analysis, adaptive refinement measures the error in each element using both upper and lower bounds and subdivides elements automatically where required [^R0051]
- The adaptivity indicator used is the elemental bound gap, the difference between upper and lower bound contributions [^R0051]
- Elements are refined when their adaptivity indicator exceeds a threshold, using one of several refinement schemes [^R0051]

### Refinement method
- Refinement by element subdivision (h-refinement) keeps the coarse mesh as basis and subdivides elements by joining edge midpoints [^R0051]
- Hanging nodes created by subdividing an element are handled by subdividing or bisecting neighbouring transition elements, keeping triangles regular [^R0051]

### Effect on bounds and cost
- Adaptive refinement concentrates fine elements in plastic regions, as seen in the collapse mechanisms of the two span beam and fixed-ends beam [^R0051]
- Uniform refinement gives the same bound progression but needs more storage and processing time because of more unknowns [^R0051]
- Uniform telescopic refinement gives more degrees of freedom but is simpler to implement [^R0051]

# Practical guidance
- Subdivide only elements whose elemental bound gap exceeds the chosen threshold, so fine elements concentrate in plastic regions and bounds tighten with fewer unknowns than uniform refinement [^R0051]

# Related concepts

- [bound gap](/testing_characterisation/bound-gap.md)
- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [slip line](/plasticity/slip-line.md)
- [flux equilibration method](/process_design_simulation/flux-equilibration-method.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [limit load](/formability_failure/limit-load.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 6, 10, 104, 127, 128, 129, 132, 133, 134, 192, 207, 208
