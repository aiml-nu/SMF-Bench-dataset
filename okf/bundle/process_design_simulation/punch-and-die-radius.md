---
type: Property
title: punch and die radius
description: Corner radii of the punch and die; for cylindrical first draws they should lie between 4 and 10 times sheet thickness, and the elliptical system uses 4–6 times.
tags: []
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Corner radii of the punch and die; for cylindrical first draws they should lie between 4 and 10 times sheet thickness, and the elliptical system uses 4–6 times.

# Key facts

- Cups tear at a punch shoulder radius below about twice the blank thickness; if the punch radius exceeds about 10 times thickness, stretching may be introduced.[^R0402]
- For a constant punch shoulder radius, the maximum load decreases as the die radius increases.[^R0402]
- For elliptical parts the first-draw punch and die radii are set to 6t and 4t respectively (Cfp = 6.0, Cfd = 4.0).[^R0402]
- In redrawing, punch and die radii are scaled from the cup diameter difference; the redraw radius coefficients are Crp 1.5–2.0 and Crd 1.0–1.4.[^R0402]

# Equations

- $R_p = C_{fp} \cdot t,\quad R_d = C_{fd} \cdot t$ — First-draw punch radius Rp and die radius Rd as multiples of initial sheet thickness t, with Cfp = 6.0 and Cfd = 4.0[^R0402]
- $R_p = \frac{(D_{n-1}-D_n)}{2}\cdot C_{rp},\quad R_d = \frac{(D_{n-1}-D_n)}{2}\cdot C_{rd}$ — Redraw punch and die radii from the diameter reduction between previous cup Dn-1 and present cup Dn, with 1.5<Crp<2.0 and 1.0<Crd<1.4[^R0402]

# Related concepts

- [drawing coefficient](/process_design_simulation/drawing-coefficient.md)
- [elliptical deep drawing](/formability_failure/elliptical-deep-drawing.md)
- [blank design](/process_design_simulation/blank-design.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 169, 170, 171, 179, 181, 182
