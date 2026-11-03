---
type: Material
title: power-law hardening material
description: Idealised uniaxial stress-strain law in which stress rises with a power of plastic strain, with the exponent N controlling hardening.
tags:
- power law hardening
- strain hardening
- stress strain
- plasticity
- necking
- stability
sources:
- id: R0276
  resource: /references/R0276.md
  title: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A power law hardening material is an idealised uniaxial stress-strain model in which stress rises with a power of plastic strain. The exponent N, the strain hardening exponent, sets the degree of hardening, ranging from perfect plasticity at N=0 to linear elasticity at N=1 [^R0276]. The same nonlinear elastic style of model is used to study metal flow, where post-bifurcation stability depends on N and on the block aspect ratio [^R0336].

# Key facts

### Hardening limits
- The strain hardening exponent N equals 0 for perfect plasticity and 1 for linear elasticity [^R0276].
- The current yield strength is linked to the accumulated effective plastic strain by a power relation with the initial yield strength and initial yield strain [^R0276].

### Post-bifurcation stability
- For power-law material with N = 0.2 and 0.3, the initial slope of the post-bifurcation load-elongation response is positive over the range plotted, consistent with unstable behaviour [^R0336].
- For N = 0.1 the initial post-bifurcation slope becomes negative for L/h below about 1.6, making post-bifurcation behaviour stable under prescribed elongation for stocky blocks [^R0336].
- For elastic-plastic material with N = 0.3 and sigma*/E = 0.003, blocks with L/h of 2 or more show neck deformation that is independent of L/h [^R0336].

# Equations
- Uniaxial stress-strain law: $\varepsilon=\varepsilon_0\left(\frac{\sigma}{\sigma_0}\right)$ for $\sigma\le\sigma_0$, and $\varepsilon=\varepsilon_0\left(\frac{\sigma}{\sigma_0}\right)^{1/N}$ for $\sigma>\sigma_0$ [^R0276], where $\sigma$ is stress, $\varepsilon$ is strain, $\sigma_0$ is the initial yield strength, $\varepsilon_0$ is the initial yield strain, and $N$ is the strain hardening exponent.

# Practical guidance
- For stocky blocks with N = 0.1, post-bifurcation behaviour under prescribed elongation is stable for L/h below about 1.6 [^R0336].

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [J2 flow theory of plasticity](/plasticity/j2-flow-theory-of-plasticity.md)
- [J-integral](/formability_failure/j-integral.md)
- [necking](/formability_failure/necking.md)

[^R0276]: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material (2011), p. 1, 2
[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 18, 22, 23
