---
type: Equipment
title: membrane element
description: A membrane element models a thin sheet as a surface, neglecting through-thickness bending and normal stress, which is computationally efficient but loses accuracy for small tool radius to thickness ratios.
tags:
- membrane element
- sheet fe
- surface model
- shell approximation
- tool radius ratio
- fe formulation
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A membrane element is a finite element representation of a thin sheet in which bending is neglected by treating stress and strain as independent of position through the thickness. The sheet is represented as a surface in three dimensions, with the normal stress components set to zero. Its variables are derived from local surface tangent vectors and a surface Jacobian. The approach is efficient but less accurate where bending matters.

# Key facts

### Assumptions
- Bending is neglected by treating stress and strain as independent of position through the thickness, which gives high computational efficiency [^R0578]
- In the membrane approximation, stress components involving the surface normal (σ_i3 and σ_3i) are neglected [^R0582]

### Geometry
- Membrane variables are deduced from the surface tangent vectors g1 and g2, with normal g3 = j/|j| where j = g1 x g2 [^R0582]

### Accuracy limits
- Membrane theory accuracy deteriorates for stretch-type operations when the tool radius to sheet thickness ratio is less than about 6 [^R0578]

# Equations
- Membrane stress condition: $\sigma_{i3}=\sigma_{3i}=0,\quad i=1,2,3$, where $\sigma_{i3}$ and $\sigma_{3i}$ are the stress components involving the surface normal, which vanish [^R0582]
- Surface normal: $g_3=\mathbf{j}/|\mathbf{j}|$, where $g_3$ is the unit normal, $\mathbf{j}=g_1\times g_2$ is the surface Jacobian vector, and $g_1$, $g_2$ are the surface tangent vectors [^R0582]

# Practical guidance
- Use of membrane elements is not recommended when the tool radius to sheet thickness ratio is small (below about 6) for stretch-type operations, since accuracy deteriorates [^R0578]

# Related concepts

- [shell element](/process_design_simulation/shell-element.md)
- [bending under tension](/formability_failure/bending-under-tension.md)
- [thin shell element](/process_design_simulation/thin-shell-element.md)
- [isoparametric element](/process_design_simulation/isoparametric-element.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 4
[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 13, 14
