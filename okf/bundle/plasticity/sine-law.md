---
type: Equation
title: sine law
description: Analytical rule relating the final wall thickness of a formed conical or sloped wall to the starting blank thickness and the wall or mandrel half-cone angle, via the sine of that angle.
tags:
- sine law
- shear spinning
- incremental forming
- wall thickness
- thinning
- metal forming
sources:
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The sine law is an analytical relation that predicts the final wall thickness of a sheet formed to a wall angle, in shear spinning and incremental forming, from the initial blank thickness and the angle. It assumes constant volume, an undeformed flange and uniform thinning. It is an approximation that is accurate at low strain but misses localized thinning at high draw angles.[^R0492][^R0405][^R0447]

# Key facts

### Basic relation
- Final wall thickness equals the initial thickness multiplied by the sine of the mandrel half-cone or spinning angle; a larger angle gives less thickness reduction.[^R0487][^R0492][^R0496]
- The flange remains undeformed, so wall thickness can be calculated by the sine law assuming constant volume.[^R0492]
- Experimental cones formed at various wall angles showed measured wall thickness matched the sine law.[^R0492]
- In single-stage incremental forming the final wall thickness is set by the initial sheet thickness and the wall angle, so a steeper wall gives more thinning.[^R0405]
- The final wall thickness in force-controlled shear spinning is determined by the half-angle, the inclination angle and the original blank thickness according to the sine law.[^R0496]

### Agreement and limits
- The sine law assumes uniform wall thinning and agrees well with measured thickness for single-step z-level toolpaths at low draw angles.[^R0492]
- Along a 70 degree cone the sine law predicted 0.41 mm final wall thickness for a single pass.[^R0492]
- Measured cone walls were thinner than the sine law prediction (1.10 mm), indicating over-spinning; the sine law does not predict the localized thinning band at high draw angles.[^R0492]
- Bending, necking, and strains parallel to the tool direction reduce the actual sheet thickness below the sine law prediction.[^R0447]
- The sine law approximates sheet thinning in SPIF and applies to pure stretching, pure shear, combined shear-stretching and plane strain deformation.[^R0447]
- In double-sheet dieless shear spinning, measured wall thicknesses deviate from the sine law value, with the cover thinner and the base thicker than predicted.[^R0358]

### Deviation and defects
- Over-reduction (gap too small or thicker starting material) makes material build up ahead of the roller and the unspun flange lean toward the headstock, so thickness deviates from the sine law value.[^R0487]
- Under-reduction (thinner starting material or gap too large) pulls the flange inward and tends to cause wrinkling, also producing deviation from the sine law thickness.[^R0487]
- Deviation from the sine law and the wall angle strongly affect shear spinnability.[^R0411]
- Non-uniform thickness and possible flange bending or wrinkling result when the sine law is not followed.[^R0411]

### Multistage forming
- In multistage forming the wall angle is increased in stages (about 50 degrees, then 65, then 80 degrees for a cylindrical wall) and the sine law is modified to account for the angle change at each stage.[^R0405]

# Equations
- $T = t \sin(90^\circ - \alpha)$: single-stage sine law for incremental forming, where $T$ is final wall thickness, $t$ is initial sheet thickness and $\alpha$ is the wall angle.[^R0405]
- $t_f = t_i \sin\alpha$: final wall thickness $t_f$ from initial thickness $t_i$ and spinning angle $\alpha$.[^R0492]
- $S_1 = S_0 \sin\alpha$: $S_1$ final wall thickness, $S_0$ starting wall thickness, $\alpha$ mandrel half-cone angle.[^R0487]
- $t_f = t_0 \sin\alpha$: $t_f$ final wall thickness, $t_0$ initial blank thickness, $\alpha$ semi-cone angle of the workpiece.[^R0496]
- $t_f = t_0 \sin(\phi_0)$: thickness after a single forming pass, $t_f$ final wall thickness, $t_0$ initial sheet thickness, $\phi_0$ wall angle.[^R0492]
- $t_2 = t_1 \frac{\sin \alpha_1}{\sin \alpha_2}$: modified sine law for stage 2 of multistage forming, where $t_2$ and $t_1$ are wall thicknesses at stages 2 and 1, and $\alpha_1$, $\alpha_2$ are the wall angles at stages 1 and 2.[^R0405]

# Practical guidance
- For uniform wall thickness in shear spinning, follow the sine law; when followed closely, any blank dimension can be formed without failure or defects.[^R0411][^R0487]
- Keep the roller gap and starting thickness balanced to avoid over-reduction (build-up ahead of the roller) and under-reduction (flange wrinkling).[^R0487]

# Related concepts

- [shear spinning](/plasticity/shear-spinning.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [over-spinning](/process_design_simulation/over-spinning.md)
- [spinnability](/formability_failure/spinnability.md)
- [dieless shear spinning](/tooling_equipment/dieless-shear-spinning.md)
- [wall angle](/formability_failure/wall-angle.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [shear forming](/plasticity/shear-forming.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [cone angle](/process_design_simulation/cone-angle.md)
- [draw angle](/formability_failure/draw-angle.md)

[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 35
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 22, 23
[^R0411]: A review of the mechanics of metal spinning (2010), p. 16, 19
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 18
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 9
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 2, 3, 12, 13, 14, 17
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 5, 21
