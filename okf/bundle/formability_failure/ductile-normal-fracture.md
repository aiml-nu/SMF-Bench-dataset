---
type: Defect
title: ductile normal fracture
description: Fracture by micro-void nucleation, growth and coalescence, controlled by stress triaxiality; modelled in CrachFEM with a damage integral.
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

Fracture by micro-void nucleation, growth and coalescence, controlled by stress triaxiality; modelled in CrachFEM with a damage integral.

# Key facts

- Ductile normal fracture is governed by micro-void nucleation, growth and coalescence and depends on stress triaxiality.[^R0057]
- The normal fracture strain increases exponentially with the normal fracture stress-state parameter beta.[^R0057]
- In the triaxiality range of [1/3, 2/3] the fracture mode of material M1 was found to be shear dominated rather than normal.[^R0057]

# Equations

- $\beta = \frac{1+2\eta}{\sqrt{3}}\,... $ — Stress-state dependent normal fracture parameter beta in CrachFEM, a function of stress triaxiality eta and the material parameter s_NF (exact form garbled in source; not reliable).[^R0057]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [crachfem failure model](/formability_failure/crachfem-failure-model.md)
- [ductile shear fracture](/formability_failure/ductile-shear-fracture.md)

[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 2, 3, 4
