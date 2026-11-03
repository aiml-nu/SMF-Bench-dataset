---
type: Process
title: shear spinning
description: Spinning process that thins the wall deliberately while holding the blank radius, so final thickness follows the sine law with wall angle.
tags:
- shear spinning
- sine law
- metal spinning
- wall thinning
- roller forming
- conical parts
sources:
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Shear spinning is a spinning variant in which the wall thickness is deliberately reduced by a roller working against a cone or shaped mandrel, while the blank diameter is largely retained. The radial position of each blank element stays constant during deformation, so the final wall thickness is set by the sine law through the wall angle. It is used to make cylindrical or conical parts with a thick base and a thin wall.[^R0411][^R0496]

# Key facts

### Thickness and sine law
- Final thickness t1 relates to initial thickness t0 and wall angle alpha by the sine law t1 = t0 sin(alpha).[^R0411]
- The radial position of a blank element stays the same during deformation, so the final wall thickness is governed by the sine law.[^R0496]
- Mandrel-free processes that spin a pre-formed shell, replace the mandrel with a roller, or use a simple cylindrical mandrel follow the sine law and are classed as shear spinning.[^R0496]

### Process behaviour
- True shear spinning following the sine law can form a blank of any size without wrinkling or flange bending, because internal stresses are confined under the roller and the flange stays virtually stress-free.[^R0411]
- Shear spinning is a single-pass operation, typically using one roller; two opposed rollers are occasionally used for high strength materials and thick walls.[^R0411]
- Best results are obtained with true shear spinning, where the roller setting equals the sine-law thickness, giving uniform wall thickness equal to the roller setting.[^R0411]
- Under-spinning (thickness greater than the sine-law value) pulls flange material inwards and may cause wrinkling.[^R0411]
- Over-spinning (thickness less than the sine-law value) builds up material ahead of the roller and bends the flange away.[^R0411]
- Under-spinning gives a thicker-than-expected wall that varies by more than 10% along the wall, with a minimum near the wrinkling onset.[^R0411]
- Over-spinning gives a thinner wall with less variation along the wall.[^R0411]

### Process conditions and results
- Typical unit pressures go up to 3000 MPa, circumferential speeds up to 5 m/s and feed rates of 0.01–0.25 mm per revolution.[^R0358]
- Shear spinning gives a very smooth surface and higher mechanical properties through work hardening, often removing the need for post heat treatment.[^R0358]
- It is well suited to hard-to-deform materials such as titanium alloys, nickel-based alloys and stainless steel, because of high material utilisation, simple tooling and low forming force.[^R0358]

# Equations
- $t_1 = t_0 \sin\alpha$, sine law: $t_1$ is final wall thickness, $t_0$ is initial blank thickness, $\alpha$ is the wall angle between the part wall and the rotation axis.[^R0411]
- $t_f = t_0 \sin\alpha$, final conical shell thickness: $t_f$ is final thickness, $t_0$ is initial blank thickness, $\alpha$ is the semi-cone angle of the workpiece.[^R0496]

# Practical guidance
- Aim for true shear spinning by setting the roller so the wall thickness equals the sine-law value, since this gives uniform wall thickness.[^R0411]
- Avoid under-spinning, which risks wrinkling, and over-spinning, which bends the flange away.[^R0411]

# Related concepts

- [sine law](/plasticity/sine-law.md)
- [over-spinning](/process_design_simulation/over-spinning.md)
- [spinnability](/formability_failure/spinnability.md)
- [spinning](/process_design_simulation/spinning.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [flow forming](/plasticity/flow-forming.md)
- [wall angle](/formability_failure/wall-angle.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [power spinning](/plasticity/power-spinning.md)

[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 29, 34
[^R0411]: A review of the mechanics of metal spinning (2010), p. 5, 6, 7, 14
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 5, 21
