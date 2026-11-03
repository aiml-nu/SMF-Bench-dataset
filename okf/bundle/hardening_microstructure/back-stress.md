---
type: Property
title: back stress
description: Internal (backstress) stress that shifts the yield surface centre during plastic straining and strain path changes, opposing forward dislocation motion and aiding reverse motion.
tags:
- backstress
- kinematic hardening
- bauschinger effect
- dislocations
- yield surface
- springback
aliases:
- backstress
sources:
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0107
  resource: /references/R0107.md
  title: Modeling anisotropic yield surface evolution
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0345
  resource: /references/R0345.md
  title: Effect of Strain and Strain Rate on the Bauschinger Effect Response of Three Different Steels
- id: R0347
  resource: /references/R0347.md
  title: 'Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending'
- id: R0349
  resource: /references/R0349.md
  title: Study of Bauschinger Effect in Various Spring Steels
- id: R0350
  resource: /references/R0350.md
  title: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Backstress is an internal stress that develops during plastic straining and shifts the centre of the yield surface (kinematic hardening). It arises from dislocation pile-ups and polarized dislocation arrays, opposing forward dislocation motion while assisting reverse motion. It governs non-linear unloading, the Bauschinger effect and hardening after strain path change[^R0283][^R0347][^R0097].

# Key facts

### Origin and mechanism
- Backstresses accumulate in strain gradient regions where dislocations of the same polarity pile up, opposing the applied resolved shear stress and contributing to hardening[^R0283].
- Dislocation pile-ups at grain boundaries and Orowan loops around strong precipitates are two main sources of back stress[^R0345].
- Internal backstresses are created by polarized dislocation arrays accumulated during forward bending and support load reversal[^R0347].
- Long-range backstress from accumulated polarized dislocations resists forward flow and supports reverse flow[^R0345][^R0349].

### Effect on reverse loading
- Upon strain path reversal, previously accumulated backstress can assist dislocation movement, producing non-linear unloading, softening and/or lower subsequent yield stress[^R0283].
- Local back stresses assist dislocation movement in the reverse direction, so the reverse yield strength is lower[^R0345].
- Back stress must reach a sufficient magnitude to cause a yield decrease on reverse loading, which is one reason a minimum prestrain is needed[^R0345].

### Magnitude
- In the EPSC study, backstress reached about 15% of the total subsequent flow stress at higher strain levels in all pre-strain cases[^R0283].
- Without backstress, the EPSC model gave subsequent uniaxial flow stress about 15% below the predictions including backstress and the measurements at high strain[^R0283].
- Atkinson found in dispersion-hardened copper that back stress was close to 0.5 times the permanent-softening flow stress difference[^R0349].
- Closely spaced carbides increase the number of dislocation pileups and so raise the overall back stress at a given plastic strain[^R0349].
- Pre-deformation by tension and by cyclic torsion at ±0.1 % shifted the yield surface centre significantly, indicating elevated back stress, whereas ±0.2 % torsion gave minimal back stress[^R0098].

### Dependencies
- Back stress magnitude depends on the number of sites for dislocation pileups (set by carbide number and morphology, i.e. carbon and silicon content) and on the number of mobile dislocations in each pileup (set by dislocation density and interaction, which depend on tempering temperature)[^R0349].

### Geometry of yield surface
- In the classical nonlinear kinematic hardening model the backstress X equals C times the kinematic hardening variable alpha, and saturates at C/gamma[^R0097].
- The backstress is taken as the centre of the elastic domain for proportional loading and as the symmetry axis of the egg-shaped yield surface[^R0097].
- Simple microstructural models show that the back-stress should not govern the direction of high curvature of the yield surface[^R0107].

### Evaluation and disagreement
- Backstresses develop during strain path changes in sheet metal forming and make the final part geometry after springback difficult to predict with conventional models that ignore them[^R0283].
- Back stress can be estimated as half the difference between peak forward stress and reverse flow stress[^R0349][^R0350].
- In fatigue and tensile tests, cycle back stress was estimated using the cyclic reference stress (elastic limit or 0.05% offset yield limit)[^R0364].
- Predicted true back stress was compared with experimental true back stress as a function of true plastic strain to verify the kinematic model[^R0364].

# Equations
- Backstress in the classical model: $X = C\alpha$, where $X$ is the backstress, $C$ the kinematic hardening modulus and $\alpha$ the back strain variable[^R0097].
- Slip system resistance: $\tau_s^{c}=\tau_0+\tau_s^{forest}+\tau_{debris}$, where $\tau_0$ is the Peierls stress and the other terms are forest and debris dislocation contributions[^R0283].
- Forward flow stress: $\sigma_F = \sigma_0 + \sigma_{for} + \sigma_{BK}$, where $\sigma_0$ is basic flow stress, $\sigma_{for}$ forest hardening and $\sigma_{BK}$ the back stress[^R0349].
- Reverse flow stress: $\sigma_R = \sigma_0 + \sigma_{for} - \sigma_{BK}$, back stress being subtracted because it assists reverse flow[^R0349].
- Back stress from measurements: $\sigma_{BK} = (\sigma_P - \sigma_R)/2$, where $\sigma_P$ is peak forward stress and $\sigma_R$ is reverse yield stress[^R0349].

# Practical guidance
- Include backstress in models of strain path change, since models ignoring it mispredict subsequent flow stress and springback geometry[^R0283].

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [dislocation pile-up](/hardening_microstructure/dislocation-pile-up.md)
- [chaboche model](/hardening_microstructure/chaboche-model.md)
- [egg-shaped yield surface](/plasticity/egg-shaped-yield-surface.md)
- [yield surface](/plasticity/yield-surface.md)
- [distortional hardening model](/hardening_microstructure/distortional-hardening-model.md)
- [springback](/springback_residual/springback.md)
- [elasto-plastic self-consistent model](/process_design_simulation/elasto-plastic-self-consistent-model.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 3, 7, 8
[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 11
[^R0107]: Modeling anisotropic yield surface evolution (2021), p. 1
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 1, 2, 4, 8, 9
[^R0345]: Effect of Strain and Strain Rate on the Bauschinger Effect Response of Three Different Steels (2005), p. 1, 4
[^R0347]: Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending (2010), p. 1, 6
[^R0349]: Study of Bauschinger Effect in Various Spring Steels (1998), p. 23, 29, 30, 85, 86
[^R0350]: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments (2012), p. 3
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 110, 112, 114, 116, 118, 193, 203, 207, 216, 217, 219, 224, 291, 302, 304, 307, 309
