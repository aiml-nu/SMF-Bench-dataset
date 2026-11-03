---
type: Phenomenon
title: martensitic transformation
description: Diffusionless, displacive transformation of austenite to martensite during rapid quenching, which gives hot-stamped steel its high strength and hardness and causes volume change.
tags:
- martensite
- diffusionless transformation
- quenching
- hot stamping
- 22MnB5
- volume change
aliases:
- martensite transformation
sources:
- id: R0001
  resource: /references/R0001.md
  title: Plasticity of Metals and Intermetallics (Plasticity Lecture, Introduction)
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0427
  resource: /references/R0427.md
  title: Investigation of the thermo-mechanical properties of hot stamping steels
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Martensitic transformation is a diffusionless, displacive transformation of austenite to martensite that occurs when steel is cooled above a critical cooling rate. Diffusion is suppressed, so the transformation is completed in a very short time. It produces a hard, high-strength microstructure and is accompanied by a volume change that must be accommodated, mainly by plastic deformation or twinning.

# Key facts

### Mechanism
- At high cooling rates above the critical cooling rate, diffusion is suppressed and the transformation is displacive and diffusionless; neighbouring atoms before and after remain the same [^R0001]
- Martensite formation is displacive and completed in a very short time because it does not depend on diffusion [^R0373]
- Rapid quenching prevents carbon from forming carbides, so carbon remains supersaturated and distorts the lattice to body-centred tetragonal martensite with very high hardness [^R0373]
- FCC austenite transforms to BCT martensite on rapid quenching [^R0373]

### Volume change and accommodation
- Under equilibrium, Fe changes volume during the gamma to alpha transformation, and the volume change to be accommodated increases with supercooling due to differing thermal expansion coefficients [^R0001]
- The strain is accommodated mainly by plastic deformation such as dislocation movement and generation [^R0001]
- Carbon increases the volume change to be accommodated; at high carbon contents twinning becomes a major accommodation mechanism [^R0001]
- The austenite to martensite change increases volume, which affects stress and distortion during quenching [^R0431]
- The volume change and latent heat from martensitic transformation affect springback in hot stamping, and the stress induced by hot stamping decreases during this transformation [^R0437]

### Properties
- Martensitic Fe is harder than reconstructively transformed Fe [^R0001]
- Hot-stamped parts are hard and have a tensile strength of about 1.5 GPa because the austenite transforms to martensite on quenching [^R0437]

### 22MnB5 hot stamping
- A cooling rate of at least 27 K/s is needed to avoid bainitic transformation and obtain a fully martensitic microstructure in 22MnB5 [^R0427]
- A cooling rate above about 27 K/s at around 400 C induces diffusionless martensite transformation for 22MnB5 [^R0431]
- The martensite start temperature of 22MnB5 is about 400 C [^R0427], whereas another source gives about 425 C (Ms) [^R0431]; these values disagree
- Martensite transformation ends at about 280 C (Mf) [^R0431]
- Forming usually takes place between about 850 and 400 C [^R0427]
- A furnace dwell time of at least 3.5 min is needed for a 1.75 mm blank to reach a homogeneous austenitic structure [^R0427]

### Critical cooling rate in other steels
- For Fe, martensitic transformation occurs at about 10^4 K/s critical cooling rate, with cooling to at least 550 C (Ms) [^R0001]
- Medium-Mn steel martensite transformation is almost independent of cooling rates from 0.1 to 100 C/s, so no critical cooling rate must be ensured [^R0437]

# Equations
- Volume fraction of martensite as a function of temperature T below the martensite start temperature T_MS (Koistinen-Marburger form): $z_M(T) = 1 - e^{-a(T_{MS}-T)}$, where $z_M$ is the martensite volume fraction, $T$ is the current temperature, $T_{MS}$ is the martensite start temperature, and $a$ is a fitted coefficient [^R0431]

# Related concepts

- [cooling rate](/rate_temperature/cooling-rate.md)
- [22MnB5](/hardening_microstructure/22mnb5.md)
- [pseudo-elasticity](/hardening_microstructure/pseudo-elasticity.md)
- [shape memory effect](/hardening_microstructure/shape-memory-effect.md)
- [twinning](/hardening_microstructure/twinning.md)
- [bainitic transformation](/hardening_microstructure/bainitic-transformation.md)
- [retained austenite](/hardening_microstructure/retained-austenite.md)
- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [transformation plasticity](/hardening_microstructure/transformation-plasticity.md)
- [die quenching](/hardening_microstructure/die-quenching.md)
- [springback](/springback_residual/springback.md)

[^R0001]: Plasticity of Metals and Intermetallics (Plasticity Lecture, Introduction) (2024), p. 22, 23
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 45
[^R0427]: Investigation of the thermo-mechanical properties of hot stamping steels (2006), p. 2
[^R0431]: A review on hot stamping (2010), p. 2, 5, 7
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 2, 8, 9
