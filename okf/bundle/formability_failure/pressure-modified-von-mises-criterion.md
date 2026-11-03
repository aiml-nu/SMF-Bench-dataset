---
type: Model
title: pressure-modified von Mises criterion
description: Yield condition for amorphous polymers in which the deviatoric stress limit depends linearly on volumetric (pressure) stress.
tags: []
aliases:
- pressure modified von Mises criterion
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Yield condition for amorphous polymers in which the deviatoric stress limit depends linearly on volumetric (pressure) stress.

# Key facts

- The criterion is written as sigma_d = sigma_crit - mu sigma_v; the pressure coefficient mu is temperature dependent and lies between 0.3 and 1 for polymers.[^R0113]
- Local values of deviatoric and volumetric stress at failure follow a pressure modified von Mises relation with slopes between 0.33 and 0.54 for volumetric stresses from about -30 MPa to 60 MPa; the relation breaks down at larger volumetric stress.[^R0113]
- Applied (far-field) stresses at failure do not follow a single pressure modified von Mises trend because the specimen geometry, voids and surface grooves create local stress concentrations, so applied stresses should not be used directly as a local yield criterion.[^R0113]
- In the elliptical void analysis, the pressure modified von Mises relation for the applied stress breaks down at a critical volumetric stress that decreases as the void becomes more crack-like (larger stress concentration factor fs).[^R0113]

# Equations

- $\sigma_d=\sigma_{crit}-\mu_{vM}\sigma_v$ — Deviatoric stress at yield; sigma_crit yield stress in pure shear, mu_vM pressure coefficient, sigma_v volumetric stress.[^R0113]
- $\sigma_{d}=\mu_{vM}\sigma_{v}+\text{const}$ — Pressure modified von Mises relation: deviatoric stress at failure is linear in volumetric stress with slope mu_vM (approximately 0.33 to 0.54 here)[^R0113]
- $|\sigma_1-\sigma_2| = A + B\,\sigma_v$ — Sternstein crazing yield relation; A and B are temperature dependent fitted parameters, sigma_v the volumetric stress[^R0113]

# Related concepts

- [crazing](/formability_failure/crazing.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [yield surface](/plasticity/yield-surface.md)
- [stress invariants](/plasticity/stress-invariants.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 75, 86, 88, 99, 100, 101, 102
