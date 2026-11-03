---
type: Property
title: necking strain
description: Equivalent plastic strain at which a localized neck forms in a dynamically stretched plate, taken as the minimum over the wavelength in linear stability and finite element analyses.
tags:
- necking
- plastic strain
- dynamic stretching
- localization
- sheet metal
sources:
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Necking strain is the equivalent plastic strain at which a localized neck develops in a dynamically stretched plate. It is identified where the rate of equivalent plastic strain in the unloading zone surrounding the neck falls to zero. The minimum over the wavelength of the perturbation is taken as the critical value.

# Key facts
- The minimum necking strain from finite element calculations increases monotonically with the initial equivalent strain rate, for all materials considered [^R0341].
- For the strain rates studied, the material with tension-compression asymmetry ratio k<0 shows a larger necking strain than the von Mises material (k=0) and the k>0 material across the full range of initial strain rates [^R0341].
- Linear stability analysis predicts the same trends for minimum necking strain as the finite element calculations and agrees quantitatively with them [^R0341].
- The localized necking strain is the point where the rate of equivalent plastic strain in the unloading zone surrounding the neck becomes zero [^R0338].
- For a material with DRX threshold 0.5U*, necking initiates near 0.05 but is arrested near 0.16, and localization is postponed to about 0.23 at low rates [^R0338].

# Equations
- $\dot{\varepsilon}_p(\text{unloading zone}) = 0$ defines the localized necking strain $\varepsilon_{neck}$, where $\dot{\varepsilon}_p$ is the equivalent plastic strain rate in the zone surrounding the neck.

# Practical guidance
- Use the minimum over the wavelength of the perturbation as the critical necking strain, since the minimum defines the onset of localization [^R0338][^R0341].

# Related concepts

- [dynamic necking](/formability_failure/dynamic-necking.md)
- [linear stability analysis](/formability_failure/linear-stability-analysis.md)
- [inertia](/rate_temperature/inertia.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [dynamic necking instability](/formability_failure/dynamic-necking-instability.md)
- [inertia effect](/formability_failure/inertia-effect.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 21, 23
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 34
