---
type: Test Method
title: contour method
description: Destructive residual stress mapping method that cuts a body, measures the distortion of the cut surface, and uses finite element analysis to recover the relaxed original stress.
tags:
- residual stress
- contour method
- destructive testing
- wire EDM
- finite element
- stress mapping
sources:
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The contour method is a destructive residual stress mapping technique in which a body is cut in two, typically with wire EDM. The surface contour of the cut faces is measured as the stress relaxes and distorts the new surface. An elastic finite element analysis then computes the original stress that was relaxed by the cut [^R0314][^R0311].

# Key facts

### Measured quantities
- The traditional contour method maps the normal stress on the cut plane and cannot measure other stress components without extra measurements [^R0314].
- For a girth weld, the method can map hoop stress on a radial-axial cross section but not axial stress directly [^R0314].
- The original out-of-plane residual stress is found from the measured profile of the cut surface using a finite element model that forces the distorted surface back to planarity [^R0311].

### Cutting and specimen conditions
- The cut should be made by wire EDM with skim-cut settings, and the specimen must be clamped on both sides so the cut width stays constant and stresses relax without extra distortion [^R0314].
- Averaging the contours measured on both faces of the cut removes errors from released shear stresses when only normal stress is determined; the part must be geometrically symmetric about the cut [^R0314].

### Uncertainty
- In the validation specimen, the random uncertainty was about 12 MPa for hoop stress and about half that for in-plane stresses [^R0314].

# Equations
No equations are given in the source notes.

# Practical guidance
- Use wire EDM with skim-cut settings and clamp the specimen on both sides so the cut width stays constant [^R0314].
- When only normal stress is determined, average the contours measured on both cut faces to remove shear-release errors, and only do so for parts that are geometrically symmetric about the cut [^R0314].

# Related concepts

- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [residual stress](/springback_residual/residual-stress.md)
- [superposition principle for residual stress](/testing_characterisation/superposition-principle-for-residual-stress.md)
- [wire electric discharge machining](/tooling_equipment/wire-electric-discharge-machining.md)
- [neutron diffraction](/testing_characterisation/neutron-diffraction.md)

[^R0311]: Residual stress and its role in failure (2007), p. 11
[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 1, 3, 4, 5
