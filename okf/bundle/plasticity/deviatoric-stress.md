---
type: Property
title: deviatoric stress
description: The stress remaining after the hydrostatic (mean) stress is removed from the stress state; it governs plastic yielding and shape change.
tags:
- stress
- deviatoric
- yield
- plasticity
- hydrostatic
- sheet metal
sources:
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deviatoric stress is the part of the stress state left after the hydrostatic (mean) stress is removed. It is obtained by subtracting the hydrostatic stress from each principal stress and is the component that controls plastic yielding and shape change [^R0412][^R0317]. Yield criteria can be written in terms of these reduced stresses [^R0567].

# Key facts

### Decomposition
- The stress tensor splits additively into a deviatoric part and a hydrostatic part equal to the mean of the three normal stresses [^R0133].
- The stress tensor is split into a spherical (pressure) part, insensitive to plastic deformation, and a deviatoric part [^R0555].
- The deviatoric stress tensor s equals sigma minus its hydrostatic part [^R0555].

### Role in plasticity
- Plastic yielding is pressure-independent because hydrostatic pressure does not affect dislocation motion [^R0133].
- The deviatoric part is the part that causes change of shape [^R0317] and controls yield theories and plastic deformation [^R0412].
- Deviatoric stress drives plastic flow [^R0412][^R0555].

### Plane stress
- For plane stress (sigma3 = 0) with alpha = sigma2/sigma1, the deviatoric components reduce to fractions of sigma1 [^R0412].
- In plane stress the deviatoric stresses are proportional to sigma1 with factors depending only on the stress ratio alpha [^R0559].

# Equations
- $\sigma_{ij}=\sigma'_{ij}+\sigma_m\delta_{ij}$, where $\sigma_{ij}$ is the stress tensor, $\sigma'_{ij}$ the deviatoric stress, $\sigma_m$ the hydrostatic stress and $\delta_{ij}$ the Kronecker delta [^R0133].
- $\sigma_m=\frac{1}{3}(\sigma_1+\sigma_2+\sigma_3)$, where $\sigma_m$ (or $\sigma_h$) is the hydrostatic stress and $\sigma_i$ are principal stresses [^R0133][^R0403].
- $\sigma_1'=\frac{2\sigma_1-\sigma_2-\sigma_3}{3}$, $\sigma_2'=\frac{2\sigma_2-\sigma_3-\sigma_1}{3}$, $\sigma_3'=\frac{2\sigma_3-\sigma_1-\sigma_2}{3}$, giving the deviatoric principal stresses [^R0412].
- $\sigma'_i=\sigma_i-\sigma_h$, where $\sigma'_i$ is the deviatoric principal stress [^R0559][^R0403].
- $\sigma=\sigma_p I+s$, where $\sigma_p I$ is the hydrostatic (pressure) part and $s$ the deviatoric part [^R0555].

# Related concepts

- [hydrostatic stress](/plasticity/hydrostatic-stress.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [principal stress](/plasticity/principal-stress.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [cauchy stress](/plasticity/cauchy-stress.md)

[^R0133]: Fundamentals of Metal Forming (), p. 9, 12
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 77, 78
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 180
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 49, 50, 51
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 3, 4
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7
[^R0567]: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
