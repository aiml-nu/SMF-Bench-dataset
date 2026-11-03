---
type: Property
title: modulus of elasticity
description: The modulus of elasticity (Young's modulus) is the slope of the initial linear elastic part of the stress-strain curve, measuring stiffness.
tags:
- elasticity
- stiffness
- young's modulus
- stress-strain
- hooke's law
- plane strain
sources:
- id: R0376
  resource: /references/R0376.md
  title: 'MMSM 1 - Handout: Plasticity and Hardening'
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The modulus of elasticity is the slope of the initial linear portion of the stress-strain curve and describes stiffness in the elastic range. It is determined as the change in stress divided by the change in percentage extension over the evaluation range. For wide sheets, a plane-strain corrected (effective) modulus is used instead of the conventional value [^R0376][^R0504][^R0392].

# Key facts

### Definition and reporting
- Modulus of elasticity is the change in stress divided by the change in percentage extension in the evaluation range, multiplied by 100 percent [^R0504].
- It is recommended to report the modulus in GPa, rounded to the nearest 0,1 GPa [^R0504].

### Measurement limits
- A Class 1 extensometer required for the tensile test is generally not accurate enough to measure the very small elastic strains with acceptable uncertainty for the modulus, so the slope of the elastic region is not automatically the modulus [^R0504].
- The notes disagree on the practical role of the elastic slope: one note reports that a standard extensometer is often too imprecise to measure E accurately from a tensile test [^R0504], and the standard itself treats the slope as the modulus only through a dedicated determination.
- Determination of the proof strength does not require the modulus determination annex; the slope of the elastic part is not needed for Rp [^R0504].

### Plane strain and wide sheets
- For a narrow beam the conventional modulus can be used, while for wide sheets the effective modulus E' = E/(1 - v^2) should be used because the width is large relative to thickness [^R0392].

### Typical values
- Modulus of elasticity of AISI 304 in the cited data was about 215 to 244 GPa [^R0392].
- Modulus for Weldox 1100 was about 175 GPa [^R0392].

# Equations
- Hooke's law in the linear elastic range: $E = \frac{\sigma}{\varepsilon}$, where $E$ is the modulus of elasticity, $\sigma$ is stress, and $\varepsilon$ is strain [^R0376].
- Modulus over the evaluation range: $E = \frac{\Delta R}{\Delta e} \times 100\%$, where $E$ is the modulus of elasticity, $\Delta R$ is the change in stress, and $\Delta e$ is the change in percentage extension over the evaluation range [^R0504].
- Plane-strain modulus: $E' = \frac{E}{1-\nu^2}$, where $E$ is Young's modulus and $\nu$ is Poisson's ratio [^R0392].

# Practical guidance
- Use the conventional modulus for a narrow beam, but use the effective modulus $E'$ for wide sheets [^R0392].
- Report the modulus in GPa rounded to 0,1 GPa [^R0504].
- Do not assume the elastic slope from a standard tensile test equals the modulus when the extensometer lacks accuracy for small elastic strains [^R0504].

# Related concepts

- [stress strain curve](/plasticity/stress-strain-curve.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [tangent modulus](/hardening_microstructure/tangent-modulus.md)
- [springback](/springback_residual/springback.md)
- [elastic recovery](/springback_residual/elastic-recovery.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [engineering strain](/plasticity/engineering-strain.md)
- [extensometer](/testing_characterisation/extensometer.md)
- [coefficient of correlation](/testing_characterisation/coefficient-of-correlation.md)

[^R0376]: MMSM 1 - Handout: Plasticity and Hardening (), p. 1
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 2, 3, 7, 8
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 6, 8
