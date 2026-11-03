---
type: Model
title: crachfem failure model
description: Phenomenological failure model in LS-DYNA that separately treats local tensile instability, ductile normal fracture and ductile shear fracture for crack initiation.
tags: []
sources:
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological failure model in LS-DYNA that separately treats local tensile instability, ductile normal fracture and ductile shear fracture for crack initiation.

# Key facts

- CrachFEM monitors three failure mechanisms separately: local instability by tension, ductile normal fracture from micro-void nucleation, growth and coalescence, and ductile shear fracture from shear band localization.[^R0057]
- Its instability criterion is based on the Marciniak and Kuczynski model and introduces a refinement of the initial imperfection geometry with isotropic-kinematic hardening for nonlinear strain paths.[^R0057]
- The instability FLC used by CrachFEM considers only tensile instability and is not defined for alpha below -0.5, making predictions conservative for paths with an initial shear-like part followed by plane strain tension.[^R0057]

# Related concepts

- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [ductile normal fracture](/formability_failure/ductile-normal-fracture.md)
- [ductile shear fracture](/formability_failure/ductile-shear-fracture.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 2, 10
