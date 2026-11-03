---
type: Phenomenon
title: strain rate hardening
description: Strain rate hardening is the increase of flow stress with plastic strain rate, which matters for forming speed, drawbead forces and springback.
tags:
- strain rate hardening
- flow stress
- springback
- drawbead
- aluminium
- forming speed
sources:
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain rate hardening is the increase of flow stress with plastic strain rate. It means that the forming speed sets the flow stress level during deformation. The effect is significant for steel in drawbead forces but not for aluminum in that context, and it raises springback at higher process speeds [^R0456][^R0438][^R0550].

# Key facts

### Material dependence
- In drawbead forming, strain rate hardening must be modelled for steel but not for aluminum [^R0456].
- For aluminium alloys at elevated temperatures, strain rate hardening is the dominant deformation mechanism, so different forming speeds give different flow stresses [^R0438].

### Strain rates in forming
- Local strain rates in drawbead bending are about three orders of magnitude higher than the standard tensile test strain rate of 3e-3 per second [^R0456].

### Effect on springback
- Strain rate hardening raised flow stress at higher feed velocity, increasing springback in the reported study [^R0550].

# Equations
- Qualitative relation: flow stress $\sigma_f$ increases with plastic strain rate $\dot{\varepsilon}_p$ (no explicit equation given in the notes).

# Practical guidance
- Model strain rate hardening for steel drawbead forces; for aluminum in drawbead forces it need not be modelled [^R0456].
- Account for higher process speeds when predicting springback, since higher speed raises flow stress and springback [^R0550].

# Related concepts

- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [zener hollomon parameter](/rate_temperature/zener-hollomon-parameter.md)
- [drawbead force](/tooling_equipment/drawbead-force.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [flow stress](/plasticity/flow-stress.md)
- [springback](/springback_residual/springback.md)

[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 14, 15
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 179, 188
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 124
