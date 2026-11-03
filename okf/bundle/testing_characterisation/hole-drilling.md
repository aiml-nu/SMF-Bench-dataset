---
type: Test Method
title: hole drilling
description: Hole drilling is a semi-destructive residual stress measurement method that relaxes stress by drilling a small hole and measuring the resulting strain, plus a practical procedure for accurately drilling holes in sheet metal.
tags:
- residual stress
- hole drilling
- relaxation method
- strain gauge
- sheet metal
- punch marks
sources:
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0313
  resource: /references/R0313.md
  title: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection
- id: R0314
  resource: /references/R0314.md
  title: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hole drilling is a semi-destructive residual stress technique in which a small hole is drilled and the relaxation strain or displacement around it is measured, often with a strain gauge rosette at the hole centre, and converted to stress [^R0313][^R0314]. It is one of the most widely used residual stress methods, relatively simple, cheap, quick and versatile [^R0313]. The term also covers a sheet metal procedure for accurately locating and drilling holes using punch marks, pilot holes and step drills [^R0192].

# Key facts

### Method and applicability
- Hole drilling is one of the most widely used residual stress techniques, relatively simple, cheap, quick and versatile, and can be laboratory-based or portable [^R0313].
- It is classed as semi-destructive because a small hole is introduced; this can often be tolerated or repaired in large structures [^R0313].
- Incremental hole drilling allows stress profiles and gradients to be measured [^R0313].
- The basic analysis assumes isotropic linear elastic material and applies only where residual stresses do not exceed about half the yield strength [^R0313].
- Measurements deeper than roughly the drill diameter gain no additional strain, so there is no point measuring deeper [^R0313].
- Improvements have included application to thick coatings and materials with non-uniform, severe stress gradients, and novel drilling techniques to increase strain sensitivity and reliability [^R0313].

### Analysis methods
- The ASTM E837-99 standard applies only to essentially uniform stress fields; the integral method suits highly non-uniform fields while the power series method suits smoothly varying stresses [^R0313].

### Uncertainty
- Surface roughness, flatness, hole concentricity and diameter errors, and gauge size strongly influence hole drilling uncertainty [^R0313].
- In one validation study, neighbouring hole interaction was under 2% for the first nine holes and about 5% for the later ten holes, and random uncertainty was 10 to 15 MPa [^R0314].

### Validation practice (speckle interferometry)
- Holes were drilled in depth increments of 0.1 mm with speckle interferometry measurements between increments, and the shallowest increment was used as the surface stress for superposition [^R0314].
- Drill diameter and rotational speed were chosen by checking for drilling-induced stress in stress-free material; the study used a 1.59 mm drill at 15,000 RPM and a 0.79 mm drill at 10,000 RPM [^R0314].

### Sheet metal hole layout
- Punch mark size should be about the width of the drill chisel edge; too small lets the bit walk, and too heavy deforms the metal and work-hardens it [^R0192].
- Holes 3/16 inch and larger should be pilot drilled with a bit equal to the chisel edge width of the final bit [^R0192].
- Large holes can be stepped with step drills to about 1/64 inch under final size, then finish reamed [^R0192].

# Equations
No equations are given in the source notes.

# Practical guidance
- Keep the basic analysis within about half the yield strength, and do not plan measurements deeper than roughly the drill diameter [^R0313].
- Control surface roughness, flatness, hole concentricity and diameter, and gauge size, as these dominate uncertainty [^R0313].
- For sheet metal holes, size the punch mark to about the chisel edge width, pilot drill holes 3/16 inch and larger, and step drill large holes to about 1/64 inch under size before finish reaming [^R0192].

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [burr](/quality_defects/burr.md)
- [drill bit](/tooling_equipment/drill-bit.md)
- [drill bushing](/tooling_equipment/drill-bushing.md)
- [reamer](/tooling_equipment/reamer.md)
- [strain gauge rosette](/testing_characterisation/strain-gauge-rosette.md)
- [measurement uncertainty](/testing_characterisation/measurement-uncertainty.md)
- [deep hole drilling](/testing_characterisation/deep-hole-drilling.md)
- [superposition principle for residual stress](/testing_characterisation/superposition-principle-for-residual-stress.md)
- [surface superposition contour method](/testing_characterisation/surface-superposition-contour-method.md)

[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 20
[^R0313]: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection (2001), p. 15, 25, 26, 30
[^R0314]: Measuring Inaccessible Residual Stresses Using Multiple Methods and Superposition (2011), p. 6
