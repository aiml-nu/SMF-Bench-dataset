---
type: Property
title: lode parameter
description: Dimensionless stress-state parameter bounded between -1 and 1 that locates a stress state on the deviatoric plane and is used with triaxiality to characterize ductile fracture.
tags:
- stress state
- lode parameter
- deviatoric stress
- ductile fracture
- triaxiality
- yield surface
aliases:
- Lode parameter
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Lode parameter is a dimensionless measure of the state of stress that is always limited to the range between -1 and 1. It identifies the position of a stress state on the deviatoric plane and reflects the shape of the stress state, being related to the third deviatoric stress invariant. It is used together with stress triaxiality to describe ductile fracture in full stress space.[^R0043][^R0050]

# Key facts

### Definition and bounds
- The Lode parameter represents the state of stress and is always limited to between -1 and 1.[^R0043]
- For a solution to be guaranteed for all states of stress, the convexity condition must hold for all Lode parameters.[^R0043]
- The Lode parameter ranges from -1 to +1 and is constant for axisymmetric and plane strain loadings; in plane stress it depends on the stress ratio.[^R0050]
- For plane stress the Lode parameter ranges between -1 and +1 as the ratio of in-plane stresses changes.[^R0050]

### Reference stress states
- Uniaxial tension has Lode parameter +1, uniaxial compression -1, and pure shear 0.[^R0043]
- Equi-biaxial compression equals +1 and biaxial tension -1.[^R0043]
- Stress states with the same Lode parameter have similar yield surface characteristics, so plane strain and pure shear produce the same deviatoric tensor.[^R0043]

### Fracture and loading
- Under proportional loading, triaxiality and Lode parameter stay constant, defining a unique intrinsic fracture locus; otherwise the locus is path-dependent.[^R0050]
- The effect of the Lode parameter on fracture strain is not well characterised, because it is hard to vary independently of triaxiality in experiments.[^R0050]

### Measured example
- Lode parameter values for DP980 specimens were about -0.64 for a central hole, -0.02 for plane strain tension and -0.18 for in-plane shear, showing the stress state dependence.[^R0055]

# Equations
- $\cos 3\vartheta=\frac{27J_3}{2\sigma_{vm}^3}$, where $\vartheta$ is the Lode angle, $\sigma_{vm}$ the von Mises stress and $J_3$ the third deviatoric stress invariant.[^R0043]
- $L=\frac{2\sigma_{II}-\sigma_I-\sigma_{III}}{\sigma_I-\sigma_{III}}$, where $L$ is the Lode parameter and $\sigma_I$, $\sigma_{II}$, $\sigma_{III}$ are the ordered principal stresses.[^R0050]

# Practical guidance
- The notes give no explicit recommendations beyond requiring that convexity holds for all Lode parameter values to guarantee a solution.[^R0043]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [first convexity condition of GYS](/plasticity/first-convexity-condition-of-gys.md)
- [convexity of yield surface](/plasticity/convexity-of-yield-surface.md)
- [third deviatoric stress invariant](/plasticity/third-deviatoric-stress-invariant.md)
- [yield surface](/plasticity/yield-surface.md)
- [fracture locus](/formability_failure/fracture-locus.md)
- [ductile fracture locus](/formability_failure/ductile-fracture-locus.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 41, 42, 55, 78
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 25, 26, 74, 82
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 41
