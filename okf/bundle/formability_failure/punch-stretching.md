---
type: Process
title: punch stretching
description: Punch stretching forms a clamped sheet over a fixed-geometry punch so the material is stretched rather than drawn in, with friction and geometry controlling strain distribution and the forming limit.
tags:
- sheet metal
- punch stretching
- forming limit
- friction
- ductility
- strain distribution
sources:
- id: R0332
  resource: /references/R0332.md
  title: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punch stretching is the forming of a sheet clamped at its edge over a fixed-geometry punch, so that the material is stretched rather than drawn in. Both principal strains are tensile, and the limit is set by plastic instability and ductile fracture [^R0455][^R0332]. Friction at the punch-sheet interface and the punch geometry strongly govern the strain distribution and the forming limit [^R0456][^R0332].

# Key facts

### Friction and strain distribution
- Decreasing friction gives greater minor strain [^R0455].
- Friction retards deformation over the punch, so the thinning front passes through material elements, which can raise the limit strain [^R0455].
- Friction over the punch head complicates punch stretching, and a moving contact boundary requires trial-and-error solution [^R0456].
- Increasing the friction coefficient makes the peak strain increase more rapidly with punch depth in hemispherical punch stretching [^R0455].
- Friction produces a distinct radial strain peak near the punch in hemispherical punch stretching [^R0455][^R0456].
- Lower friction at the punch-sheet interface shifts the failure location toward the pole and gives a more uniform strain distribution [^R0332].
- Increasing strain hardening capacity, lubrication quality, and punch radius of curvature improves depth in punch stretching by distributing strain more uniformly [^R0332].

### Forming limit and ductility
- Punch stretching and hydraulic bulging give a slower change in strain path than in-plane stretching and tend to raise the FLD [^R0455].
- Friction and curvature produce strain gradients that raise the forming limit relative to in-plane stretching [^R0455].
- Stretching limits are typically much shallower than drawing depth limits [^R0332].
- The depth at which the sheet fractures under hemispherical punch stretching is usually taken as the measure of ductility [^R0455][^R0456].

### Plane strain and geometry
- In plane strain punch stretching, once the punch depth exceeds about 27 mm, the material under the punch sticks and moves as a rigid body while strain in the unsupported region rises rapidly [^R0455].
- At large punch depths in hemispherical punch stretching, most incremental radial strain concentrates in a small area of the sheet [^R0455].
- A dry solid punch is used for the plane strain end, and a rubber punch for near balanced biaxial tension [^R0455].
- Stiffening channels in a flat panel can be represented by a plane strain punch stretching analysis [^R0456].

### Analysis methods
- In plane strain punch stretching, an elastic-viscoplastic finite element analysis is applied to determine the strain distribution [^R0455].
- The radial strain distribution is the more critical comparison measure in punch stretching than thickness strain [^R0455].
- A standard laboratory punch speed of 0.423 mm/s (1 in/min) was used in hemispherical punch stretching analyses [^R0456].

# Equations
No equations are given in the notes.

# Practical guidance
- Reduce friction at the punch-sheet interface to shift failure toward the pole and obtain a more uniform strain distribution [^R0332].
- Improve lubrication quality, strain hardening capacity, and punch radius of curvature to improve depth in punch stretching [^R0332].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [friction](/tribology/friction.md)
- [strain distribution](/formability_failure/strain-distribution.md)
- [rigid-plastic finite element method](/process_design_simulation/rigid-plastic-finite-element-method.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [fracture strain](/formability_failure/fracture-strain.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [strain gradient](/formability_failure/strain-gradient.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0332]: Plastic Instability and Fracture in Sheets Stretched over Rigid Punches (1961), p. 3, 12, 43, 48, 57
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 292, 293, 294, 350, 374, 381, 382, 391, 395, 399
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 348, 351, 373, 381
