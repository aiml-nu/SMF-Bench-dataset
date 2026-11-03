---
type: Operation
title: bridgman correction
description: Correction applied to necked tensile specimens to recover the uniaxial flow curve by compensating for triaxial stress and non-uniform strain in the neck.
tags:
- bridgman correction
- tensile test
- necking
- flow curve
- triaxial stress
- fea
aliases:
- Bridgman correction
sources:
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Bridgman correction adjusts tensile-test flow stress after necking, when the axial stress no longer equals the effective stress because the neck curvature induces triaxial stress. It assumes uniform strain across the neck, an assumption that finite element analysis shows to fail. The correction factor depends on the neck-centre radius and the radius of curvature of the lateral surface.

# Key facts

### Assumptions and limitations
- Bridgman assumes uniform strain across the neck; FEA of tensile testing predicts larger effective strain at the neck centre than near its surface, contradicting this assumption [^R0317]
- For strain-hardening metals a larger flow stress correction than Bridgman's is appropriate in tensile testing [^R0317]
- The FEM-corrected flow curve lies significantly below the Bridgman-corrected curve, which lies below the uncorrected flow stress curve [^R0317]

### Magnitude and behaviour
- After necking, the axial stress is no longer equal to the effective stress [^R0317]
- The Bridgman correction factor is 1 at the start of necking and rises to about 1.10 to 1.15 for soft aluminium alloys near fracture, reducing the end-of-curve stress by roughly 10 to 15 percent [^R0317]
- The curvature of a round bar at the neck centre reduces the Mises effective stress relative to the axial Cauchy stress, so the strain at the neck centre is less than for a uniform bar at the same Cauchy stress [^R0336]

### Alternative models
- Bridgman's stress reduction ratio is reproduced exactly to first order in rho by the one-dimensional model [^R0336]
- The Coleman-Newman upper-bound construction gives stress reductions typically about 40% off because of a spurious factor lambda^3/(lambda^3-1), typically 1.81, and it depends on stretch rather than only on rho [^R0336]

### Use in experiments
- For tension tests, the strain range was extended into the necking range using the Bridgman correction, which required measuring profile radii [^R0275]

# Equations
- $\bar\sigma=\frac{\sigma}{(1+\frac{2R}{r})\ln(1+\frac{r}{2R})}=\frac{\sigma}{K_B}$ gives the effective stress from average axial stress $\sigma$, neck radius of curvature $R$ and minimum neck radius $r$ [^R0317]
- $\frac{\sigma_0(\lambda_{ct})}{\sigma_{ct}}=\frac{1}{1+\rho/4}$ is the stress reduction factor for a round bar neck from the one-dimensional model, where $\sigma_0$ is the effective true stress at uniform stretch $\lambda_{ct}$, $\sigma_{ct}$ is the average true stress at the neck centre, and $\rho$ is the neck-centre radius divided by the curvature radius [^R0336]
- $\frac{\sigma_0(\lambda_{ct})}{\sigma_{ct}}=(1+\frac{h(0)}{12}\frac{d^2h}{dx^2}(0))^{-1}$ is the stress reduction for a sheet or block neck, where $h(0)$ is the neck-centre thickness and $d^2h/dx^2$ is the axial curvature of the outer surface there [^R0336]
- $\frac{\sigma_0}{\sigma_{ct}}=\frac{1}{(1+2/\rho)\ln(1+\rho/2)}$ is Bridgman's stress reduction ratio, with $\rho$ as defined above [^R0336]

# Practical guidance
- Use the Bridgman correction only as an approximation; for strain-hardening metals expect the flow stress correction to be larger than Bridgman's [^R0317]

# Related concepts

- [necking](/formability_failure/necking.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [inverse analysis](/testing_characterisation/inverse-analysis.md)

[^R0275]: Strain path dependence of flow curves (1991), p. 2
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 116, 117, 254, 255, 258
[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 23, 24, 25
