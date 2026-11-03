---
type: Phenomenon
title: path-dependence of the J-integral
description: 'Path dependence of the J integral in elastic-plastic materials: J computed near a crack tip can differ from the far-field value and varies with contour or domain size.'
tags:
- j integral
- path dependence
- elastic-plastic fracture
- nonproportional loading
- crack tip
- fracture mechanics
aliases:
- path dependence of J
sources:
- id: R0276
  resource: /references/R0276.md
  title: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The J integral computed close to a stationary crack tip in an elastic-plastic material can be significantly lower than its far-field value, because of nonproportional plastic loading. More generally, the calculated J varies with the integration contour or domain size, a effect that arises in incremental plasticity and at blunting or growing crack tips. [^R0276][^R0280]

# Key facts

### Mode I and mode II
- For elastic-perfectly plastic material with Poisson's ratio 0.3 under mode I loading, J on a contour of vanishing radius is about 18% lower than the far-field value. [^R0276]
- Practically no path-dependence is found for pure mode II loading; the study could not rule out a small residual. [^R0276]

### Dependence on material and Poisson's ratio
- The relative decrease in J at the crack tip falls monotonically with the strain hardening exponent, from about 18% for perfect plasticity to zero for linear elastic behaviour. [^R0276]
- For mode I with perfect plasticity, the relative decrease is about 17.5% at Poisson's ratio 0.49 and about 20.5% at Poisson's ratio 0, so the effect is mild over typical metal values (0.1 to 0.4). [^R0276]

### Numerical influence
- Increasing mesh density or the number of load increments increases the computed path-dependence, with results converging from above. [^R0276]
- J increases monotonically with domain size because plastic work dissipated is positive; any other trend indicates an error in contour definition or evaluation. [^R0280]
- Path dependence is much more pronounced in large-deformation analysis than in small-deformation analysis. [^R0280]

### Blunting and growing cracks
- At a blunting crack tip the stress singularity vanishes under finite strains, so J does not keep a finite value for vanishing contours. [^R0280]
- For growing cracks the energy release rate of the elastic-plastic crack tip is zero, the so-called paradox of elastic-plastic fracture mechanics. [^R0280]

# Equations
- Relative path-dependence for mode I, elastic-perfectly plastic, $\nu = 0.3$: $(J_{far} - J_{tip})/J_{far} \approx 0.18$, where $J_{far}$ is the far-field J value, $J_{tip}$ is J on a vanishing-radius contour, and $\nu$ is Poisson's ratio. [^R0276]

# Practical guidance
- Refine the mesh and increase the number of load increments when assessing path-dependence, since computed path-dependence increases with refinement and converges from above. [^R0276]
- Check that J increases monotonically with domain size; any other trend indicates an error in contour definition or evaluation. [^R0280]

# Related concepts

- [J-integral](/formability_failure/j-integral.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [elastic perfectly plastic material](/plasticity/elastic-perfectly-plastic-material.md)
- [incremental plasticity](/plasticity/incremental-plasticity.md)
- [far-field J](/formability_failure/far-field-j.md)
- [contour dependence](/process_design_simulation/contour-dependence.md)

[^R0276]: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material (2011), p. 3, 4, 5
[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 12, 26, 27
