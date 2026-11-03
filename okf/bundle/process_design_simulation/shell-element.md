---
type: Equipment
title: shell element
description: Thin-shell finite element type widely used to model sheet blanks in forming, springback and wrinkling simulations.
tags:
- shell element
- sheet forming
- springback
- fem
- s4r
- membrane element
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0380
  resource: /references/R0380.md
  title: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shell elements are thin-shell finite element types used to model sheet blanks in sheet forming simulations. They are described as the predominant choice for sheet forming and springback because they are efficient and capture bending, and they capture thickness strain distribution with moderate computing time. They assume strain varies linearly through the thickness.[^R0068][^R0380][^R0578]

# Key facts

### Accuracy and applicability
- Shell elements are accurate for R/t ratios down to about 5 or 6; solid elements are needed for smaller ratios at much higher cost.[^R0068]
- A curvature limit of about r/t > 3 is reported, depending on formulation.[^R0578]
- Shell elements include bending stiffness and are efficient for wrinkling analysis.[^R0389][^R0068]

### Comparison with other element types
- Membrane elements exclude bending and miss most of springback because they are unstable in bending; they also lack bending stiffness and are unsuitable for wrinkling.[^R0068][^R0389]
- Standard linear brick solid elements are very stiff in bending and give poor springback results; higher-order solid elements perform better.[^R0068]
- Continuum elements are accurate but computationally expensive.[^R0389]
- Shell elements need extra tangent degrees of freedom and typically cost 3 to 20 times more computation than a membrane model.[^R0578]

### Typical usage
- Four-node reduced-integration shell elements (S4R) were used for the blank, while tools were modelled as rigid bodies.[^R0389]
- The blank was meshed with S4R shell elements, while rigid tools were meshed with R3D4 surface elements.[^R0380]

# Practical guidance
- Use shell elements for sheet blanks when R/t is about 5 or 6 or larger; for smaller ratios, solid elements are needed at much higher cost.[^R0068]
- Prefer shell elements over membrane elements when bending, springback or wrinkling must be captured.[^R0068][^R0389]

# Related concepts

- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [integration point](/process_design_simulation/integration-point.md)
- [anticlastic curvature](/springback_residual/anticlastic-curvature.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [explicit central-difference time integration](/process_design_simulation/explicit-central-difference-time-integration.md)
- [membrane element](/process_design_simulation/membrane-element.md)
- [solid element](/process_design_simulation/solid-element.md)

[^R0068]: Springback (2006), p. 13, 16
[^R0380]: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM (2019), p. 2
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 56, 57
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 4, 5
