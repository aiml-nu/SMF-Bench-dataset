---
type: Process
title: free expansion of a tube by internal pressure
description: A round tube expanded by internal pressure without axial length change deforms in plane strain, with pressure first rising from strain hardening and then falling from wall thinning, reaching a maximum at hoop strain n/2.
tags: []
sources:
- id: R0558
  resource: /references/R0558.md
  title: 11 Hydroforming - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A round tube expanded by internal pressure without axial length change deforms in plane strain, with pressure first rising from strain hardening and then falling from wall thinning, reaching a maximum at hoop strain n/2.

# Key facts

- A tube expanded without change in length deforms in plane strain, so axial strain is zero and the hoop and thickness strains are equal and opposite for an isotropic material.[^R0558]
- Pressure to expand a strain-hardening tube first tends to increase with deformation, while wall thinning and radius growth tend to decrease it; the pressure peaks where hoop strain equals n/2, beyond which the tube swells locally.[^R0558]
- Splitting in the bulged region is expected approximately when hoop strain reaches the strain hardening index n; anisotropy may cause splitting at lower strains than predicted if only axial tensile data are used.[^R0558]

# Equations

- $p=\frac{2}{\sqrt{3}}K\left(\frac{2}{\sqrt{3}}\ln\frac{r}{r_0}\right)^{n}\frac{t_0}{r_0}\frac{r_0}{r}$ — Internal pressure for free tube expansion; p fluid pressure, K strength coefficient, n strain hardening index, r current radius, r0 initial radius, t0 initial thickness.[^R0558]
- $p^*=\frac{2}{\sqrt{3}}K\left(\frac{2}{\sqrt{3}}n\right)^{n}\frac{t_0}{r_0}\exp(-2n)$ — Pressure at which the tube splits, when hoop strain equals n; p* splitting pressure, r* radius at splitting.[^R0558]

[^R0558]: 11 Hydroforming - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3, 4
