---
type: Phenomenon
title: excessive hardening
description: Excessive hardening is the prestrain-induced hardening that peaks in a stress state different from the prestrain state, so yield stress in other directions exceeds the isotropic-hardening prediction.
tags:
- excessive hardening
- prestrain
- isotropic hardening
- yield stress
- bauschinger effect
- sheet metal
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Excessive hardening occurs when the maximum hardening induced by prestrain appears in a stress state different from the prestrain state [^R0456][^R0455]. As a result, the yield stress in other directions exceeds the value predicted by the isotropic hardening circle [^R0456][^R0455]. It is quantified by an excessive hardening factor $K_{\alpha}$ [^R0456].

# Key facts

### Occurrence
- Excessive hardening appears when prestrain is large and the ratio of yield stress at angle alpha to that at zero degrees exceeds unity [^R0456].
- It is observed when the ratio of yield stress at 180 degrees to that at 0 degrees exceeds unity at large prestrain, indicating hardening beyond isotropic expansion in the opposite direction [^R0455].

### Material dependence
- Among the materials tested, aluminum-stabilized steel showed easy excessive hardening [^R0456].
- Low carbon steel showed medium excessive hardening [^R0456].
- Aluminum showed small-medium excessive hardening [^R0456].
- 70/30 brass showed hard excessive hardening [^R0456].

# Equations
- $K_{\alpha}=(\sigma_{\alpha}-\sigma_{\alpha}')/\sigma_{00}$ is the excessive hardening factor [^R0455][^R0456].
- $K_{\alpha}$: excessive hardening factor in direction alpha.
- $\sigma_{\alpha}$: yield stress in direction alpha. The sources disagree on its meaning: one defines it as the actual yield stress [^R0455], the other as the yield stress magnitude after prestrain [^R0456].
- $\sigma_{\alpha}'$: the second yield stress term. One source defines it as the yield stress from the isotropic hardening circle [^R0455], the other as the Bauschinger-corrected value [^R0456].
- $\sigma_{00}$: yield stress at alpha = 0 degrees, normalising the factor [^R0455][^R0456]. One source specifies it as the value before prestrain [^R0456].

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [yield surface for prestrained anisotropic material](/hardening_microstructure/yield-surface-for-prestrained-anisotropic-material.md)
- [yield surface](/plasticity/yield-surface.md)
- [prestrain](/hardening_microstructure/prestrain.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 110, 111
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 110, 111
