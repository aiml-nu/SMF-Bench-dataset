---
type: Model
title: generalized plane strain
description: Extension of plane strain allowing a uniform axial strain and optionally bending of a long object, with constants fixed by zero net axial force and bending moment.
tags: []
sources:
- id: R0129
  resource: /references/R0129.md
  title: What Is the Difference Between Plane Stress and Plane Strain?
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Extension of plane strain allowing a uniform axial strain and optionally bending of a long object, with constants fixed by zero net axial force and bending moment.

# Key facts

- In common use, generalized plane strain allows the long object to expand axially (coefficient c), and including coefficients a and b also allows constant-curvature bending of the extrusion.[^R0129]
- The constants a, b, c are determined by requiring zero net axial force and zero bending moment on the cross section, i.e. free ends.[^R0129]
- For a long object with free boundaries, away from the ends, generalized plane strain is the appropriate approximation, and it is better than plain plane strain for thick bodies.[^R0129]
- In the thermal example, generalized plane strain with pure extension gave stress from -184 to 61 MPa; with bending added the range was -61 to 61 MPa.[^R0129]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)

[^R0129]: What Is the Difference Between Plane Stress and Plane Strain? (2021), p. 4, 9, 14
