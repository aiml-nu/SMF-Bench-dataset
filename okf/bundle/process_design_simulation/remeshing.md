---
type: Operation
title: remeshing
description: Regeneration of the finite element mesh during a simulation to avoid element distortion and loss of accuracy in Lagrangian and incremental forming models.
tags:
- remeshing
- fem
- lagrangian
- mesh
- sheet metal forming
- incremental forming
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Remeshing is the regeneration of the finite element mesh during a simulation. In updated Lagrangian models nodes move with the material, so element distortion and new contact areas can arise, and remeshing is used to restore element quality and accuracy. It is triggered when element quality tests fail. [^R0577][^R0353]

# Key facts

### Triggers and detection
- In updated Lagrangian simulations, large element distortion and new contact areas can occur, and these events are detected with element quality tests that trigger remeshing. [^R0577]
- For isoparametric elements, degeneracy is tested via the Jacobian determinant; the test det(A)/|A|^2 must exceed a small positive number (e.g. 10^-3), otherwise computation stops and remeshing starts. [^R0577]
- Remeshing has been developed to overcome mesh degeneration. [^R0353]

### Transfer of variables
- History variables such as equivalent strain and temperature must be interpolated from the old mesh to the new one. [^R0577]
- Interpolating a stress field can break equilibrium and the yield condition, so a fictitious displacement increment is used to restore them. [^R0577]
- In rigid-plastic analysis only equivalent plastic strain must be transferred before and after remeshing. [^R0353]

### Remeshing strategy (incremental forming)
- Remeshing at every simulation step, with reduced step lengths, gave a better mesh at the die edge than remeshing every fifth step. [^R0317]
- Static remeshing avoids the excessive errors seen in adaptive remeshing, but adaptive remeshing needs no user intervention. [^R0317]

# Equations
- $\det(A)/|A|^2 > r_d$, where $A$ is the element Jacobian matrix and $r_d$ is a small positive degeneracy tolerance (e.g. $10^{-3}$). [^R0577]

# Practical guidance
- Remesh at every step with reduced step lengths for a better mesh at the die edge, rather than remeshing every fifth step. [^R0317]
- Use static remeshing to avoid excessive errors, accepting that adaptive remeshing needs no user intervention. [^R0317]

# Related concepts

- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [Lagrangian formulation](/process_design_simulation/lagrangian-formulation.md)
- [mesh adaptation](/process_design_simulation/mesh-adaptation.md)
- [mesh generation](/process_design_simulation/mesh-generation.md)
- [mesh quality](/process_design_simulation/mesh-quality.md)
- [adaptive remeshing](/process_design_simulation/adaptive-remeshing.md)
- [updated lagrangian formulation](/process_design_simulation/updated-lagrangian-formulation.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 222, 235
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 11, 15
[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6, 7, 8
