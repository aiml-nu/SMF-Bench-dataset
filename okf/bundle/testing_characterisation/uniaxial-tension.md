---
type: Test Method
title: uniaxial tension
description: Uniaxial tension is a loading state with one nonzero normal stress and a strain mode (beta = -1/2, alpha = 0) in which the sheet stretches in one direction and contracts in the other.
tags:
- uniaxial tension
- strain path
- poisson effect
- effective strain
- tensile test
- plane stress
sources:
- id: R0123
  resource: /references/R0123.md
  title: Plane Stress and Strain
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Uniaxial tension is a reference loading state in which only one normal stress is nonzero. It is used to compare against constrained plane stress and plane strain responses. In the corresponding deformation mode, beta = -1/2 and alpha = 0, so the sheet stretches in one direction and contracts in the other, as in a tensile test.

# Key facts

### Stress and strain state
- In uniaxial tension the lateral normal stresses are zero, but the lateral strains are nonzero because of the Poisson effect. [^R0123]
- Uniaxial tension has beta = -1/2 and alpha = 0, with the ellipse shrinking in width while stretching in length. [^R0132]

### Comparison with constrained states
- Under the same axial strain, a constrained sheet carries a higher stress than a bar in uniaxial tension, by a factor of 1/(1 - nu^2). [^R0123]

### Hardening response
- Effective strain for uniaxial tension is about 1.155 eps1, giving more gradual work hardening than equal biaxial stretching. [^R0132]

# Equations
- Effective strain for beta = -1/2: $\bar{\varepsilon}=\frac{2}{\sqrt{3}}\varepsilon_1$, where $\bar{\varepsilon}$ is the effective strain and $\varepsilon_1$ is the major (axial) strain. [^R0132]
- Constrained-to-bar stress ratio: $\frac{\sigma_{\text{constrained}}}{\sigma_{\text{bar}}}=\frac{1}{1-\nu^2}$, where $\nu$ is the Poisson ratio. [^R0123]

# Related concepts

- [laterally constrained sheet](/plasticity/laterally-constrained-sheet.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [plane stress](/plasticity/plane-stress.md)
- [strain path](/formability_failure/strain-path.md)
- [effective strain](/plasticity/effective-strain.md)
- [work hardening](/hardening_microstructure/work-hardening.md)

[^R0123]: Plane Stress and Strain (), p. 3, 5
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 8, 9, 12
