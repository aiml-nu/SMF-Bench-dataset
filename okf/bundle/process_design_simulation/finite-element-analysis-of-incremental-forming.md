---
type: Model
title: finite element analysis of incremental forming
description: Explicit finite element models predict thinning and strains well and allow toolpath optimisation, while implicit models are more accurate for geometry but much slower.
tags: []
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Explicit finite element models predict thinning and strains well and allow toolpath optimisation, while implicit models are more accurate for geometry but much slower.

# Key facts

- Explicit FEA of a benchmark symmetric cup ran in about 35 min on a 2.6 GHz single processor, giving a thinning deviation of about 7 percent, whereas implicit FEA was far slower but more accurate on geometry and thickness.[^R0492]
- Explicit FEA is generally considered ill-suited for springback prediction, so implicit analysis is commonly used for the springback step after an explicit forming analysis.[^R0492]
- Shell elements do not represent the full 3D stress field under the tool, so continuum brick elements are needed when local stresses are of interest.[^R0492]

# Related concepts

- [springback](/springback_residual/springback.md)
- [sine law](/plasticity/sine-law.md)
- [triaxiality](/formability_failure/triaxiality.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 17, 18
