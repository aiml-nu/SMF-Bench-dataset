---
type: Model
title: anisotropic plastic flow potential
description: Phenomenological stress-based flow potential with orientation-dependent material functions for orthotropic sheet, associated flow rule, and isotropic hardening.
tags: []
sources:
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological stress-based flow potential with orientation-dependent material functions for orthotropic sheet, associated flow rule, and isotropic hardening.

# Key facts

- The plane stress flow potential uses a stress exponent a and five anisotropic material functions of loading orientation angle, and an associated flow rule for plastic strain rates.[^R0126]
- Recommended stress exponent is a=6 for BCC metals and a=8 for FCC metals.[^R0126]
- For orthotropic sheets the anisotropic functions need only be defined for 0 to pi/2 and are represented by truncated cosine or sine Fourier series in twice the loading angle.[^R0126]
- Three models with 3, 5 and 7 uniaxial tension tests respectively were built; each uses Fourier series of increasing order for the hardening-related functions.[^R0126]

# Equations

- $\sigma=\left\{F(\theta)|\sigma_1|^a+G(\theta)|\sigma_2|^a+H(\theta)|\sigma_1-\sigma_2|^a\right\}^{1/a}=\bar\sigma_0(\bar n,\dot{\bar\varepsilon})$ — Plane stress flow potential; sigma1, sigma2 principal stresses, theta loading orientation, a stress exponent, F G H anisotropic functions, sigma0 effective flow strength[^R0126]
- $\bar\sigma_0=\sigma_0(\bar n,\dot{\bar\varepsilon})=g_0(\bar n+n_0)^n\left(\frac{\dot{\bar\varepsilon}}{\dot{\bar\varepsilon}_0}\right)^{1/m}$ — Power-law strain hardening and rate dependence; n hardening exponent, m rate sensitivity exponent, g0 reference flow strength[^R0126]

# Related concepts

- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 4, 5, 6, 10, 11
