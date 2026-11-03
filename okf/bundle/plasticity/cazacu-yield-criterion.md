---
type: Model
title: cazacu yield criterion
description: Isotropic, pressure-insensitive quadratic yield criterion depending on all principal values of the stress deviator, with an asymmetry parameter k that reduces to von Mises when k=0.
tags: []
sources:
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Isotropic, pressure-insensitive quadratic yield criterion depending on all principal values of the stress deviator, with an asymmetry parameter k that reduces to von Mises when k=0.

# Key facts

- The isotropic quadratic Cazacu et al. criterion is pressure-insensitive, involves all principal deviatoric stresses, and has a single scalar internal variable k; for convexity k must lie between -1 and 1.[^R0341]
- When k=0 the criterion reduces to the von Mises yield criterion.[^R0341]

# Equations

- $\phi(\sigma)=(|s_1|-k s_1)^2+(|s_2|-k s_2)^2+(|s_3|-k s_3)^2$ — Yield function in terms of principal deviatoric stresses s_i; k is the material asymmetry constant.[^R0341]
- $\bar{\sigma}=m\sqrt{(|s_1|-ks_1)^2+(|s_2|-ks_2)^2+(|s_3|-ks_3)^2},\quad m=\sqrt{\tfrac{9}{2}(3k^2-2k+3)}$ — Equivalent stress; m is a normalising factor so that the criterion matches the uniaxial tensile yield stress.[^R0341]

# Related concepts

- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 4, 5
