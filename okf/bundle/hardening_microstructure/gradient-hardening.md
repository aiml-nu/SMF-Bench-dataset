---
type: Model
title: gradient hardening
description: Hardening contribution that depends on the polar dislocation density (spatial gradient of plastic distortion), introducing a length scale into the Voce-type hardening law.
tags: []
sources:
- id: R0008
  resource: /references/R0008.md
  title: Microstructure in plasticity without nonconvexity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hardening contribution that depends on the polar dislocation density (spatial gradient of plastic distortion), introducing a length scale into the Voce-type hardening law.

# Key facts

- The strength evolves by a gradient-modified Voce law, where a parameter characterises hardening produced by polar density and carries a length scale.[^R0008]
- Setting the gradient hardening parameter to zero (standard hardening) removes spatial patterning in the model with transport, showing that gradient hardening is needed for patterns in that case.[^R0008]

# Equations

- $\dot{g}=\theta_0\left(1-\frac{g}{g_s}\right)\dot{\gamma}^p_{\text{eff}}+k_0\,\partial_x \dot{\gamma}... $ — Gradient-modified Voce hardening; g strength, g_s saturation stress, theta_0 stage II hardening rate, k_0 gradient hardening parameter (approximate reconstruction from text)[^R0008]

# Related concepts

- [dislocation transport](/hardening_microstructure/dislocation-transport.md)
- [saturation stress](/hardening_microstructure/saturation-stress.md)

[^R0008]: Microstructure in plasticity without nonconvexity (2016), p. 5, 30, 31
