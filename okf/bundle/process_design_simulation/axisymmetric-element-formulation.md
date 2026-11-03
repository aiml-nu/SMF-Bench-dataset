---
type: Model
title: axisymmetric element formulation
description: Reduction of axisymmetric forming problems to a half cross-section in (r,z) coordinates, with volume integrals weighted by radius.
tags: []
sources:
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Reduction of axisymmetric forming problems to a half cross-section in (r,z) coordinates, with volume integrals weighted by radius.

# Key facts

- For an axisymmetric domain the volume integral reduces to 2π times an integral over the half section weighted by r.[^R0582]
- In axisymmetric problems the velocity has only radial and axial components and the hoop strain-rate component is v_r/r, appearing on the θ axis.[^R0582]

# Equations

- $\int_{\Omega} f\,dV=2\pi\int_{\Omega_{rz}} f(r,z)\,r\,dr\,dz$ — Volume integral of an axisymmetric function, where r is radius and Ω_rz is a half-section of the part.[^R0582]

# Related concepts

- [torsion in axisymmetric forming](/process_design_simulation/torsion-in-axisymmetric-forming.md)
- [isoparametric element](/process_design_simulation/isoparametric-element.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 9
