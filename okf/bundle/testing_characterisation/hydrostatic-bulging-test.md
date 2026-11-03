---
type: Test Method
title: hydrostatic bulging test
description: Fluid-pressure bulge test of a clamped circular sheet that yields effective stress-strain behaviour at large strains under equal biaxial tension.
tags:
- bulge test
- biaxial tension
- stress-strain
- large strain
- hydrostatic bulging
- sheet testing
sources:
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hydrostatic bulging test clamps a circular sheet rigidly around its edge and bulges it into an approximately spherical shape using fluid pressure. It produces a true effective stress-strain curve under equal biaxial tension over a wider strain range than the uniaxial tensile test. The test is used to characterise effective stress-strain behaviour at large strains.[^R0566][^R0556]

# Key facts

### Advantages
- Large strains can be reached before failure even in materials with very little strain hardening, larger than the necking strain in a uniaxial tensile test.[^R0566]
- For materials with little strain-hardening, the bulge test reaches much larger strains than the tensile test.[^R0556]

### Measurements and derivation
- Effective stress-strain curves are obtained from measured pole strain (by thickness gauge or circle expansion), pole curvature and current bulging pressure.[^R0566]
- The true stress-strain curve under equal biaxial tension is derived from pressure, dome curvature and pole thickness or membrane strain.[^R0556]

### Anisotropic sheet
- For anisotropic sheet the bulge test gives properties in the through-thickness direction, because the pole stress state is hydrostatic tension plus through-thickness compression, which is assumed not to influence yielding.[^R0566]

# Equations
No equations were given in the source notes.

# Practical guidance
- Use the bulge test when large effective strains are needed, particularly for materials with little strain hardening, since it reaches strains beyond the uniaxial necking strain.[^R0566][^R0556]

# Related concepts

- [true stress](/plasticity/true-stress.md)
- [true strain](/plasticity/true-strain.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [effective stress](/plasticity/effective-stress.md)
- [effective strain](/plasticity/effective-strain.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [necking](/formability_failure/necking.md)
- [membrane stress](/plasticity/membrane-stress.md)

[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 13
[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
