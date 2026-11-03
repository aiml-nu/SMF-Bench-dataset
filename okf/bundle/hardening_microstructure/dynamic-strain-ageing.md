---
type: Phenomenon
title: dynamic strain ageing
description: Dynamic strain ageing is the interaction of solute or interstitial atoms with moving dislocations that temporarily arrests them at obstacles, producing unstable (serrated) plastic flow and a transient rise in strain hardening rate.
tags:
- dynamic strain ageing
- plc effect
- solute diffusion
- strain hardening
- serrated flow
- dislocations
sources:
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dynamic strain ageing describes mobile dislocations being temporarily arrested at obstacles such as solute atoms or interstitial particles, which break free under sufficient stress and are pinned again at the next obstacle [^R0407]. It results from interaction of interstitial atoms with moving dislocations, which produces a rapid rise in strain hardening rate during straining [^R0371]. Solute diffusion to arrested dislocations during plastic flow raises the flow stress and enables PLC instabilities [^R0407].

# Key facts

### Flow stability
- When dislocation motion is not disturbed by interactions, plastic flow is steady and stable; the dislocation-solute interactions make the flow unstable [^R0407].
- A longer waiting time of dislocations at obstacles, caused by a lower plastic strain rate, increases the magnitude of stress drops in jerky flow [^R0407].

### Strain hardening
- Dynamic strain ageing first causes a rapid increase in strain hardening rate; the hardening then decreases once interstitial atoms no longer suffice for dislocation locking [^R0371].
- In high nitrogen steels (0.03 percent) no reduction in strain hardening rate or ductility was noted [^R0371].

### Ageing kinetics
- The ageing time of arrested dislocations grows linearly with constant slope 1 during quasi-static elastic deformation and decays in the viscoplastic domain, dropping near zero during a strain burst when dislocations unlock [^R0407].
- The Cottrell-Bilby-Louat ageing kinetics uses an exponent n; the value 1/3 (pipe diffusion controlled) is now accepted over the original 2/3 for an Al-Mg-Si alloy [^R0407].
- Instability of the homogeneous solution requires the parameter A to exceed Euler's number e, where x1 is the strain increment per ageing cycle (about 10^4 in the cited estimate) [^R0407][^R0407].

# Equations
- Condition for PLC instability: $A = \frac{n r_1}{x_1 E} > e$, where $n$ is the ageing exponent, $r_1$ the saturation DSA stress, $x_1$ the strain increment for ageing reset, $E$ the Young modulus and $e$ Euler's number [^R0407].

# Practical guidance
- Lower plastic strain rate lengthens dislocation waiting time at obstacles and increases stress drop magnitude in jerky flow [^R0407].

# Related concepts

- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [flow stress](/plasticity/flow-stress.md)
- [negative strain-rate sensitivity](/rate_temperature/negative-strain-rate-sensitivity.md)

[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 4
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 369, 370, 383, 387, 390, 391
