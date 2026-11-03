---
type: Model
title: flow rule
description: 'Levy-Mises flow rule: plastic strain increments are proportional to deviatoric stresses, so hydrostatic stress does not drive shape change.'
tags:
- plasticity
- flow rule
- levy-mises
- deviatoric stress
- associated flow
- yield surface
aliases:
- levy mises flow rule
- levy-mises flow rule
sources:
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0063
  resource: /references/R0063.md
  title: Another perspective on elastic and plastic anisotropy of textured metals
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0445
  resource: /references/R0445.md
  title: Revisiting the fundamentals of single point incremental forming by means of membrane analysis
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Levy-Mises flow rule relates plastic strain increments to deviatoric stresses, analogous to Hooke's law. It assumes that hydrostatic stress does not influence the shape change of a constant-volume plastic solid, so strain increment ratios equal deviatoric stress ratios. It is a special case of the associated (normality) flow rule, in which the plastic potential equals the yield function.

# Key facts

### Core statement
- Hydrostatic stress is unlikely to influence deformation of a solid deforming at constant volume, so deviatoric stress components are the ones associated with shape change [^R0412]
- Hydrostatic stress is assumed not to influence plastic shape change in a constant volume solid, so strain increments are proportional to deviatoric stresses [^R0559]
- The Levy-Mises flow rule gives plastic strain increments proportional to the deviatoric stresses [^R0572]
- Plastic strain increments are proportional to deviatoric stresses, with the proportionality factor always positive [^R0317]
- Plastic deformation is independent of superimposed hydrostatic (fluid) pressure, so strain ratios do not change under added pressure [^R0576]
- Strain increment ratios equal deviatoric stress ratios; the strain increment vector for any stress state on the von Mises locus is perpendicular to that locus [^R0559]

### Relation to strain magnitude
- The Levy-Mises flow rule gives the ratio of strains and stresses but not the magnitude of strains; magnitudes must come from the original definition of strain [^R0412]
- Compared with Hooke's law, Poisson ratio nu is replaced by 1/2 and 1/E is replaced by the ratio of effective strain increment to effective stress [^R0317]

### Associated flow and yield surface
- The flow rule is associated with the yield surface, so plastic strain-rate components are proportional to the gradient of the yield function [^R0042]
- Associated flow: plastic strain increment is along the normal to the yield surface and the plastic multiplier is positive [^R0555]
- With an associated flow rule and a convex yield surface, Drucker's material stability postulate is satisfied [^R0131]
- Plastic flow is time independent unless viscoplasticity is considered; the yield surface is convex and changes size but not shape under isotropic hardening [^R0555]
- Under purely isotropic hardening, the equivalent plastic strain describes the evolution of the yield surface [^R0042]
- Using homogeneity of the equivalent stress, the multiplier lambda equals the equivalent plastic strain rate [^R0042]
- In the associated flow rule the plastic potential equals the yield function; this holds for isotropic metals but not generally for anisotropic sheet [^R0353]
- The non-associated flow rule (non-AFR) introduces plastic potentials separate from the yield function and is considered in literature on anisotropic sheets [^R0047]
- Non-associated flow rules are more general; their use is increasing and they improve thickness prediction in hole expansion tests [^R0353]

### Anisotropic and textured cases
- For anisotropic sheet, the Lankford value rather than the yield function coefficients must be used to determine the coefficients of the plastic potential [^R0353]
- For the textured model the plastic flow is incompressible and associated only when the friction coefficients match: associated flow is recovered only when mu_P = mu_Y [^R0063]
- For molybdenum the friction coefficients were -0.09 and 0.3, so the flow is non-associated [^R0063]

### Stress-strain ratio relations
- Strain increments proportional to deviatoric stresses in each direction yield the relation alpha = (2 beta + 1)/(2 + beta) between stress and strain ratios [^R0403]
- With zero circumferential strain, the Levy-Mises equations give the circumferential stress as half the sum of the thickness and meridional stresses [^R0445]
- Hydrostatic stress is the mean of the three principal stresses; with sigma3 = 0 it must still be divided by 3, not 2 [^R0412]

# Equations
- Levy-Mises flow rule (principal form): $\frac{d\varepsilon_1}{\sigma_1'}=\frac{d\varepsilon_2}{\sigma_2'}=\frac{d\varepsilon_3}{\sigma_3'}=d\lambda$, where $d\varepsilon_i$ are principal plastic strain increments, $\sigma_i'$ are deviatoric principal stresses and $d\lambda$ is a positive proportionality factor (plastic multiplier) [^R0412][^R0559][^R0317]
- Deviatoric stress: $\sigma_i' = \sigma_i - \sigma_h$, with hydrostatic stress $\sigma_h=\frac{\sigma_1+\sigma_2+\sigma_3}{3}$ [^R0412]
- Levy-Mises increment in principal direction 1: $d\varepsilon_1=\frac{d\bar\varepsilon}{\bar\sigma}\left(\sigma_1-\tfrac12(\sigma_2+\sigma_3)\right)$, where $d\bar\varepsilon$ is the effective strain increment and $\bar\sigma$ the effective stress [^R0317]
- Associated flow rule: $D^p=\dot{\lambda}\,\frac{\partial \Phi}{\partial \sigma}$, with $\dot\lambda$ the positive plastic multiplier and $\Phi$ the yield function [^R0131]
- Plastic strain rate tensor from flow tensor: $\dot{\varepsilon}^p = M \dot{e}^p_{eq}/2$, with $M$ the flow tensor and $\dot{e}^p_{eq}$ the equivalent plastic strain rate [^R0063]
- Non-associated plastic increment: $d\varepsilon^{P}_{ij} = \lambda \frac{\partial g(\sigma)}{\partial \sigma_{ij}} df$, with $g$ the plastic potential and $f$ the yield function [^R0353]
- Stress-strain ratio relation: $\alpha = \frac{2\beta+1}{2+\beta}$, with $\alpha$ the stress ratio and $\beta$ the strain ratio [^R0403]
- Circumferential stress in plane strain: $\sigma_\theta = \tfrac{1}{2}(\sigma_\phi + \sigma_t)$, with $\sigma_\phi$ meridional and $\sigma_t$ thickness stress [^R0445]

# Practical guidance
- Use the Levy-Mises rule for proportional deformation of isotropic materials, where it applies [^R0572]
- Obtain strain magnitudes from the definition of strain, since Levy-Mises fixes only strain ratios [^R0412]
- For anisotropic sheet, do not assume associated flow; determine the plastic potential coefficients from the Lankford value rather than the yield function coefficients [^R0353]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [effective strain](/plasticity/effective-strain.md)
- [stress ratio](/plasticity/stress-ratio.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [yield surface](/plasticity/yield-surface.md)
- [effective stress](/plasticity/effective-stress.md)
- [strain ratio](/plasticity/strain-ratio.md)
- [deviatoric stress](/plasticity/deviatoric-stress.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)

[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 3
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 3
[^R0063]: Another perspective on elastic and plastic anisotropy of textured metals (2021), p. 5
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 29
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 85
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 8, 9
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 181, 182
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 65, 66, 80, 81
[^R0445]: Revisiting the fundamentals of single point incremental forming by means of membrane analysis (2008), p. 8
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 9
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 9, 10
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 6
