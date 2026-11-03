---
type: Phenomenon
title: equal biaxial stretching
description: Sheet deformation mode with equal in-plane principal strains (beta = 1), typical of the pole of a punch-stretched dome.
tags:
- equal biaxial stretching
- biaxial strain path
- beta=1
- effective strain
- work hardening
- sheet metal forming
aliases:
- equal-biaxial stretching
sources:
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Equal biaxial stretching is a deformation mode in which the sheet is pulled equally in both in-plane directions, giving beta = 1 and equal major and minor strains. It typically occurs at the pole region of a punch-stretched dome. In the bi-linear path studied here it serves as the first segment of loading.

# Key facts

### Strain state
- Beta = 1, with equal major and minor strains in the sheet plane [^R0132]
- Occurs at the pole region of a punch-stretched dome [^R0132]

### Hardening and effective strain
- Effective strain equals twice the major strain, so work hardening is rapid compared with other paths [^R0132]

### Segment 1 imposed strains
- Segment 1 strains targeted true strains of 5%, 10%, 15% and 20% in each direction [^R0291]
- These are equivalent to about 10%, 20%, 30% and 40% von Mises effective strain [^R0291]

# Equations
- $\bar{\varepsilon}=2\varepsilon_1$, where $\bar{\varepsilon}$ is the effective strain and $\varepsilon_1$ is the major strain [^R0132]
- $\bar{\epsilon}=\sqrt{\tfrac{2}{3}\epsilon_{ij}\epsilon_{ij}}$, where $\bar{\epsilon}$ is the von Mises effective plastic strain and $\epsilon_{ij}$ is the plastic strain tensor; the normal strain is obtained from volume conservation [^R0291]

# Practical guidance
- Segment 1 strain levels may be chosen by targeting true strains of 5% to 20% in each direction, corresponding to roughly 10% to 40% von Mises effective strain [^R0291]

# Related concepts

- [strain path](/formability_failure/strain-path.md)
- [effective strain](/plasticity/effective-strain.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [Marciniak cup test](/testing_characterisation/marciniak-cup-test.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)

[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 7, 8
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 3
