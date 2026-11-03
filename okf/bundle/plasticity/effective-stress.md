---
type: Property
title: effective stress
description: Effective stress is a scalar equivalent measure of a stress state, used to compare multiaxial stress states with the uniaxial flow curve and, in porous and damaged materials, to denote the stress acting on the load-carrying solid or undamaged area.
tags:
- effective stress
- von mises
- equivalent stress
- flow stress
- damage
- plasticity
sources:
- id: R0071
  resource: /references/R0071.md
  title: Strain Transformation equations
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0560
  resource: /references/R0560.md
  title: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Effective stress is a scalar combination of the stress components (commonly the principal stresses) that reduces a general stress state to one equivalent value. It is compared with the uniaxial flow curve to decide yielding and to map any deformation onto a single stress-strain relation. In porous materials the term also denotes the stress carried by the solid skeleton, and in damage mechanics it denotes the stress on the undamaged area.

# Key facts

### Definition and yielding
- Effective stress is also called equivalent stress; for a Von Mises material it can be written in plane stress as a function of alpha and sigma_1. [^R0412]
- The material is considered to yield when the effective stress equals the current flow stress sigma_f. [^R0412][^R0151]
- Effective stress is a function of the principal stresses, and for uniaxial stress it reduces to the yield strength. [^R0071]
- For an isotropic material the effective stress-strain curve coincides with the uniaxial true stress-strain curve. [^R0560]
- The flow curve from effective stress versus effective strain equals the flow curve obtained in uniaxial tension for any complex deformation. [^R0317]
- Equivalence of plastic work means the effective stress-strain curve coincides with the uniaxial tensile true stress-strain curve. [^R0559]
- In uniaxial tension effective stress equals the first principal stress sigma_1. [^R0412]
- At the pole of a bulged sheet the effective stress equals the meridional membrane stress. [^R0566]

### Plane stress and von Mises form
- Under plane stress, the von Mises effective stress is sigma bar = sigma1 sqrt(1 - alpha + alpha^2). [^R0412]
- Under von Mises yield the effective tension satisfies T = t*sqrt(1 - alpha + alpha^2) times stress, where alpha is the principal stress ratio. [^R0560]
- Under plane stress, effective stress is computed from principal stresses as sqrt(sigma1^2 - sigma1 sigma2 + sigma2^2) and reduces to the uniaxial flow stress for uniaxial loading. [^R0576][^R0559]
- For a stress ratio alpha, sigma1 = sigma / sqrt(1 - alpha + alpha^2), so effective stress is linked to principal stresses through the stress ratio. [^R0576]
- For the same effective strain, a constant-thickness (beta = -1) deformation needs a lower effective stress than equi-biaxial stretching because thickness strain is zero. [^R0412]
- Principal axes contain only normal stresses with no shear terms, and Mohr's circle allows rotation of axes about one principal axis. [^R0151]

### Porous materials
- Effective stress equals total stress plus the pore pressure term, which removes the hydrostatic pressure component from the total stress. [^R0118]
- Pore water pressure acts on a porous solid as a body force, and only effective stress deforms the solid phase. [^R0118]

### Damage mechanics
- Lemaitre and Chaboche assume elastic strain equivalence: the constitutive law of a damaged material is that of the undamaged material with the Cauchy stress replaced by the effective stress. [^R0407]
- Under strain equivalence the damaged elastic modulus equals the undamaged modulus multiplied by one minus the damage variable. [^R0407]
- The effective stress is obtained by dividing the Cauchy stress by the factor (1-D) with D the scalar damage variable. [^R0407]
- In the Lamer-Tsakmakis models A, B, C the stress, back stress and hardening variable respectively are replaced by their effective counterparts in the yield function. [^R0407]

# Equations
- Effective stress in porous media: $\sigma'=\sigma+m p$, where $\sigma$ is total stress, $p$ is pore pressure, and $m=[1,1,0]^T$ in plane problems. [^R0118]
- Von Mises effective stress, general state: $\bar\sigma=\frac{1}{\sqrt2}\left[(\sigma_x-\sigma_y)^2+(\sigma_y-\sigma_z)^2+(\sigma_z-\sigma_x)^2+6(\tau_{xy}^2+\tau_{yz}^2+\tau_{xz}^2)\right]^{1/2}$. [^R0317]
- Plane stress, principal stresses: $\bar\sigma=\sqrt{\sigma_1^2-\sigma_1\sigma_2+\sigma_2^2}$, with $\sigma_1,\sigma_2$ the principal stresses. [^R0559][^R0576]
- Plane stress with stress ratio: $\bar\sigma=\sqrt{1-\alpha+\alpha^2}\,\sigma_1$, with $\alpha=\sigma_2/\sigma_1$. [^R0412][^R0403]
- Rearranged at yield: $\bar\sigma=\sigma_f/\sqrt{1-\alpha+\alpha^2}$, giving $\sigma_1$ from flow stress $\sigma_f$. [^R0412]
- Effective tension: $T=\sigma t=\sigma_1 t\sqrt{1-\alpha+\alpha^2}$, with $T_1$ principal tension and $\alpha$ the stress ratio. [^R0560]
- Hardening flow law: $\sigma_{eff}=K\epsilon_{eff}^{n}$, with $\sigma_{eff}$ effective stress, $\epsilon_{eff}$ effective strain, $K$ strength coefficient, $n$ hardening exponent. [^R0151]
- Hardening form with offset: $\bar\sigma=K(a+\bar\varepsilon)^n$, with $a$ and $n$ constants. [^R0403]
- Effective strain in plane stress: $\bar\varepsilon=\sqrt{\tfrac{4}{3}(1+\beta+\beta^2)}\,\varepsilon_1$, with $\beta$ the strain ratio and $\varepsilon_1$ the principal strain in direction 1. [^R0403]
- Damage effective stress: $\tilde{\sigma}=\frac{\sigma}{1-D}$, with $\sigma$ Cauchy stress and $D$ scalar damage. [^R0407]
- Damaged modulus: $E=E_0(1-d)$, with $E_0$ undamaged modulus and $d$ damage. [^R0407]

# Practical guidance
- Use the effective (von Mises) stress to compare a multiaxial state with the uniaxial flow curve, and treat yielding as effective stress equal to the current flow stress. [^R0412][^R0317]

# Related concepts

- [effective strain](/plasticity/effective-strain.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [flow stress](/plasticity/flow-stress.md)
- [stress ratio](/plasticity/stress-ratio.md)
- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [yield strength](/plasticity/yield-strength.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [work of plastic deformation](/plasticity/work-of-plastic-deformation.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [damage variable](/formability_failure/damage-variable.md)

[^R0071]: Strain Transformation equations (), p. 6
[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 17, 18
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 28, 31, 32
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 80
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 184
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 319, 335, 337
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 68, 71, 72, 75, 80, 83
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 13, 14
[^R0560]: 3 Deformation of sheet in plane stres - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 8, 12
[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5
