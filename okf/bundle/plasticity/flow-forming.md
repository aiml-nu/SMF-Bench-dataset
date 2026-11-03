---
type: Process
title: flow forming
description: Flow forming is a rotary cold-working process that thins the wall and lengthens a ductile preform on a rotating mandrel using automatically controlled rollers, producing thin-walled axisymmetric parts.
tags:
- flow forming
- spinning
- tube spinning
- rotary forming
- mandrel
- wall thinning
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0487
  resource: /references/R0487.md
  title: A review of spinning, shear forming and flow forming processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flow forming is a rotary forming process that fabricates rotationally symmetric parts from ductile materials by pressing rollers onto a workpiece clamped to a rotating mandrel. It is a modernized form of metal spinning in which automated rollers make the material flow axially and radially, reducing wall thickness and lengthening the part. The process produces thin-walled axisymmetric parts with controlled thickness variation.

# Key facts

### Process and control
- Flow forming replaced the manually guided pivoted pointer of metal spinning with automatically controlled rollers, improving flexibility and accuracy for parts with large thickness variation.[^R0319]
- The gap between the mandrel and the rollers sets the finished wall thickness, and the gap can be programmed to vary along the part length.[^R0319]
- The preform is made by machining, forging, or deep drawing.[^R0319]
- In flow forming the workpiece is clamped to a rotating mandrel and pressed into contact with it by rollers, which reduce wall thickness and lengthen the workpiece axially.[^R0076]
- Deformation is highly localized, because the rollers contact only a very small area at any moment.[^R0076]
- Combined mandrel rotation and linear roller movement produce contact along a helical path; together with the curved roller profile this gives a very complicated contact area.[^R0076]
- Flow forming can be viewed as a simultaneous combination of rolling and extrusion (or drawing) deformation.[^R0076]
- Most modern flow forming machines use two or three rollers; three rollers spaced 120 degrees apart give a balanced load and prevent mandrel deflection.[^R0487][^R0358]
- Modern machines are more structurally complex than spinning or shear forming machines.[^R0358]

### Material flow and geometry
- The sheet or tube is displaced axially along the mandrel while the inner diameter remains constant, so wall thickness is reduced and length increases.[^R0358][^R0487]
- Flow forming is a cold work process; the material is deformed permanently without external heating.[^R0319]
- Flow forming is considered ideal for axisymmetric thin-walled parts with final wall thickness of 0.020 to 0.2 inch, diameter of 1 to 24 inch and length-to-diameter ratio above 3.5 to 1, as stated by a commercial flow former.[^R0319]
- Flow forming can produce hydraulic cylinders and stepped hollow parts, with the benefits of cold-work hardening and better surface finish, at simple tool design and low tooling cost.[^R0487]
- Multipass tube flow forming at elevated temperature is applied to titanium parts due to simple tooling, low forming force and high material utilisation.[^R0358]

# Equations
- Final length from volume constancy with negligible tangential flow: $L_1 = L_0 \frac{S_0(d_i + S_0)}{S_1(d_i + S_1)}$[^R0487]
  - $L_1$: final length
  - $L_0$: blank length
  - $S_0$: starting wall thickness
  - $S_1$: final wall thickness
  - $d_i$: internal diameter

# Practical guidance
- Use three rollers spaced 120 degrees apart for a balanced load and to prevent mandrel deflection; two or three rollers are typical on modern machines.[^R0487][^R0358]
- Consider multipass flow forming at elevated temperature for titanium parts.[^R0358]

# Related concepts

- [metal spinning](/process_design_simulation/metal-spinning.md)
- [mandrel](/tooling_equipment/mandrel.md)
- [backward flow forming](/plasticity/backward-flow-forming.md)
- [forward flow forming](/plasticity/forward-flow-forming.md)
- [roller contact area](/process_design_simulation/roller-contact-area.md)
- [extrusion ratio](/plasticity/extrusion-ratio.md)
- [preform](/process_design_simulation/preform.md)
- [cold working](/hardening_microstructure/cold-working.md)
- [shear spinning](/plasticity/shear-spinning.md)
- [spinning](/process_design_simulation/spinning.md)
- [titanium alloy](/formability_failure/titanium-alloy.md)
- [attack angle](/process_design_simulation/attack-angle.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 1, 8
[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 2, 3, 4, 5
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 29, 35
[^R0487]: A review of spinning, shear forming and flow forming processes (2003), p. 12, 13, 14
