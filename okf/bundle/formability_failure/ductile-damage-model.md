---
type: Model
title: ductile damage model
description: A continuum damage approach that couples void nucleation, growth and coalescence into finite element plasticity to predict ductile fracture and its effect on flow and necking.
tags:
- damage mechanics
- ductile fracture
- void growth
- lemaitre model
- continuum damage
- sheet metal
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0342
  resource: /references/R0342.md
  title: 'Damage in sheet metal forming: prediction of necking phenomenon'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The ductile damage model is a continuum damage mechanics description (Lemaitre type) coupled into finite element analysis that represents void nucleation, growth and coalescence leading to fracture [^R0342][^R0055]. Ductile failure is treated as the final stage of progressive nucleation, growth and coalescence of voids and micro-cracks during large plastic deformation [^R0055]. Damage is described by a void volume fraction that makes the material compressible and modifies the flow rule and necking prediction [^R0342]. The damage variable D is defined so that it runs from undamaged to rupture under the strain equivalence hypothesis [^R0055].

# Key facts

### Damage variable and formulation
- The damage variable D ranges from 0 (undamaged) to 1 (rupture) under the strain equivalence hypothesis [^R0055].
- The damage model extends the Gelin and Predeleanu formulation; the volume change due to damage is related to the initial and current void volume fractions f0 and f [^R0342].

### Effect on material behaviour
- With damage, the mass conservation condition makes the material compressible, so the trace of the strain rate is non-zero [^R0342].
- The model modifies the flow rule and the necking prediction through the void volume fraction [^R0342].

### Applicability
- The combination of this damage model with the Banabic yield locus had not been studied at the time of the paper [^R0342].

# Equations
- Effective stress from nominal stress: $\tilde{\sigma}=\frac{\sigma}{1-D}$, where $\tilde{\sigma}$ is the effective stress, $\sigma$ the nominal stress and $D$ the damage variable (0 undamaged, 1 rupture) [^R0055].
- Volume change due to damage evolution: $\varepsilon_d=\frac{f-f_0}{1-f_0}$, where $\varepsilon_d$ is the damage-induced volume change, $f_0$ the initial void volume fraction and $f$ the current void volume fraction (form as given in the source) [^R0342].

# Related concepts

- [failure criterion](/formability_failure/failure-criterion.md)
- [Ito-Goya instability criterion](/formability_failure/ito-goya-instability-criterion.md)
- [necking](/formability_failure/necking.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 111
[^R0342]: Damage in sheet metal forming: prediction of necking phenomenon (2001), p. 7
