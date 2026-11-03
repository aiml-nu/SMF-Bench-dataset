---
type: Model
title: ductile damage accumulation
description: Damage from growth and coalescence of voids under tensile stress, accumulated as a stress-triaxiality-weighted integral of effective plastic strain.
tags: []
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Damage from growth and coalescence of voids under tensile stress, accumulated as a stress-triaxiality-weighted integral of effective plastic strain.

# Key facts

- Damage accumulation from void growth and coalescence under tensile normal stresses is modelled as a weighted integral of effective plastic strain using stress triaxiality.[^R0550]
- Averaging with a Macaulay bracket prevents accumulation of negative damage, which matters when stress triaxiality is negative.[^R0550]
- Cold forming of aluminium alloys under quasi-static loading has shown cut-off stress triaxiality values down to about -0.6.[^R0550]

# Equations

- $D = \int_0^{\varepsilon} \frac{\sigma_m}{\sigma} d\varepsilon$ — Damage D accumulated as the integral of stress triaxiality over effective plastic strain epsilon.[^R0550]
- $\eta = \frac{1}{\varepsilon}\int_0^{\varepsilon} \frac{\sigma_m}{\sigma} d\varepsilon$ — Average stress triaxiality eta over the strain path, used to predict fracture under non-proportional loading.[^R0550]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [fracture forming limit](/formability_failure/fracture-forming-limit.md)
- [mcclintock ductile damage criterion](/formability_failure/mcclintock-ductile-damage-criterion.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 56, 57, 58
