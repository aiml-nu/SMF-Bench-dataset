---
type: Model
title: plane strain bending under tension
description: Analytical and numerical treatment of plane strain bending of sheet under superimposed tensile force, used to predict strains, stresses and the onset of necking via a force-maximum criterion.
tags:
- plane strain bending
- tension
- necking
- bending under tension
- force maximum
- sheet forming
sources:
- id: R0053
  resource: /references/R0053.md
  title: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plane strain bending under tension describes the bending of a sheet over a radius while a tensile force acts on it. Analytical models give logarithmic strains and equilibrium stresses for this process. Finite analyses treat the sheet as rigid perfectly plastic or strain-hardening viscoplastic, with equivalent strain as the independent variable. The models are used to predict the onset of necking.

# Key facts

### Strains
- Under plane strain, the hoop and radial logarithmic strains depend on the neutral plane radius and the local radius of curvature; elasticity is ignored[^R0053]
- The equivalent plastic strain equals 2/sqrt(3) times the magnitude of the hoop strain[^R0053]

### Failure criterion
- Necking is assumed to start when the tensile force passes its maximum, the point where deformation becomes unstable[^R0053][^R0055]
- Out-of-plane shear was ignored in the analytical model, which explains small differences from FE results[^R0053]

### Modelling assumptions
- Friction during bending under tension is ignored in the analytical model[^R0053]
- The finite analysis models the sheet as rigid perfectly plastic, with the tensile force compensated by a uniform pressure over surface CD[^R0550]
- The solution allows an arbitrary dependence of yield stress on equivalent strain and equivalent strain rate, and the process parameters depend on loading speed[^R0550]
- Simplified formulations that neglect radial stress are not valid: radial stress is quite high near the neutral line except at the very beginning of the process[^R0550]

## Equations
- Hoop and radial logarithmic strains at radius $r$: $\varepsilon_\theta=\ln(r_n/r)$ and $\varepsilon_r=-\ln(r_n/r)$, where $r_n$ is the neutral plane radius[^R0053]
- Alternative sign convention for the same normal logarithmic strains: $\varepsilon_\theta=\ln(r_n/r)$ and $\varepsilon_r=\ln(r/r_n)$, where $r_n$ is the neutral plane radius of curvature[^R0055]
- Equivalent plastic strain with elasticity neglected: $\bar{\varepsilon}=\frac{2}{\sqrt{3}}|\ln(r_n/r)|$[^R0053]
- Radial equilibrium for bending under tension: $\frac{\partial\sigma_{rr}}{\partial r}+\frac{\sigma_{rr}-\sigma_{\theta\theta}}{r}=\pm\frac{2}{\sqrt{3}}\sigma$, where $\sigma_{rr}$ and $\sigma_{\theta\theta}$ are radial and hoop stresses, $\sigma$ is effective stress, and the sign depends on whether $r$ is above or below $r_n$[^R0053]
- Boundary conditions: $\sigma_{rr}(R_{outer})=0$ and $\sigma_{rr}(R_{inner})=-T/R$, where $T$ is the tensile force and $R$ the inner radius[^R0053]

# Practical guidance
- Use the tensile force maximum as the necking criterion for bending under tension[^R0053][^R0055]
- Do not use simplified formulations that neglect radial stress near the neutral line[^R0550]

# Related concepts

- [shear fracture](/formability_failure/shear-fracture.md)
- [necking](/formability_failure/necking.md)
- [adiabatic flow stress](/rate_temperature/adiabatic-flow-stress.md)
- [failure criterion](/formability_failure/failure-criterion.md)
- [strain-hardening viscoplasticity](/rate_temperature/strain-hardening-viscoplasticity.md)
- [neutral line](/plasticity/neutral-line.md)
- [bending moment](/springback_residual/bending-moment.md)

[^R0053]: Finite Element and Analytical Study of Plane Strain Draw-Bend Failure of Advanced High Strength Steels (2010), p. 3, 4
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 106, 107
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 31, 32, 33, 34
