---
type: Process
title: extrusion
description: Extrusion forces a billet through a die in a container to produce constant cross-section shapes, with direct and indirect variants differing in friction, force and flow behaviour.
tags:
- extrusion
- metal forming
- direct extrusion
- indirect extrusion
- aluminum
- dead zone
sources:
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Extrusion is a shaping process in which a billet is forced by a ram through a die hole, usually inside a container, to produce a constant cross-section such as rods, bars, tubes or profiles. Forward, backward and indirect modes exist, and direct and indirect types differ mainly in friction and ram force. Simulation is difficult for complex three-dimensional shapes because of strong thermal and flow coupling.[^R0317][^R0325][^R0485][^R0580]

# Key facts

### Process modes and flow
- In forward extrusion the ram and billet move in the same direction, while in backward extrusion the punch moves against the billet.[^R0317]
- Unlubricated direct extrusion has a primary dead zone and a secondary dead zone; the outer billet skin flows into the extrudate.[^R0317]
- With a sticking contact condition in axisymmetric extrusion, a dead zone forms in the corner between die and container and a narrow zone of intense shear forms near the die exit.[^R0580]
- Extrusion defects include pipe, blisters and surface lamination; the discard must be removed after extrusion.[^R0317]
- A dummy block keeps the oxide-laden layer in the container during direct extrusion.[^R0325]

### Force and power
- Direct extrusion friction between billet and container raises ram force.[^R0325]
- Indirect extrusion has no billet-container relative motion, so ram force is lower than in direct extrusion, but the hollow ram is less rigid.[^R0325]
- Indirect extrusion gives about 20% lower power than direct extrusion for the same billet and extrusion speed in the worked example.[^R0403]
- Extrusion pressure rises with extrusion ratio through the natural strain ln(ratio).[^R0403]
- In a demonstration, a 2.625 inch diameter round billet was reduced to a 0.700 inch round (final area 0.4 in^2) and to a 0.500 inch round (final area 0.2 in^2).[^R0485]

### Material and product behaviour
- Aluminium and its alloys allow the most complicated extruded shapes because of their high ductility, which permits large deformation without defects.[^R0580]
- Small perturbations in die shape, friction coefficient or temperature distribution can cause large profile variation or a curved or warped part.[^R0580]
- Longitudinal extrusion of Al6061-T6 round bars produced circumferential symmetry of the material response, but axial and radial yield stresses differed by over 20 percent.[^R0040]
- Longitudinal extrusion of aluminum bars creates strong microstructural texture and anisotropic mechanical response in the final round bar.[^R0040]
- The more severe extrusion of MB2 caused larger elongation and transverse compression, altering the microstructure and raising tensile and yield strength relative to MB1.[^R0040]
- Aluminum is superior for manufacturing thin-walled extruded sections, which enable spaceframe and hybrid designs.[^R0531]

# Equations
- Extrusion ratio: $r_x=A_o/A_f$, where $A_o$ is billet area and $A_f$ is extruded area.[^R0403]
- Direct extrusion pressure: $p_{d}=K_x Y_f(\varepsilon_x+\frac{2L}{D_o})$, where $K_x$ is shape factor, $Y_f$ is flow stress, $L$ is billet length and $D_o$ is billet diameter.[^R0403]
- Indirect extrusion pressure without container friction term: $p_{i}=K_x Y_f \varepsilon_x$.[^R0403]

# Practical guidance
- Remove the discard after extrusion to avoid pipe, blister and lamination defects.[^R0317]
- Keep the oxide-laden billet layer in the container with a dummy block in direct extrusion.[^R0325]
- Control die shape, friction and temperature distribution closely to avoid profile variation or warping.[^R0580]

# Related concepts

- [extrusion ratio](/plasticity/extrusion-ratio.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [yield stress](/plasticity/yield-stress.md)
- [dead zone](/process_design_simulation/dead-zone.md)
- [extrusion pressure](/plasticity/extrusion-pressure.md)
- [friction](/tribology/friction.md)
- [die angle](/tooling_equipment/die-angle.md)
- [shape factor in extrusion](/process_design_simulation/shape-factor-in-extrusion.md)
- [flow stress](/plasticity/flow-stress.md)
- [drawing](/process_design_simulation/drawing.md)
- [mandrel](/tooling_equipment/mandrel.md)
- [spaceframe design](/process_design_simulation/spaceframe-design.md)

[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 5, 11, 13
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 466, 469, 470
[^R0325]: Metal forming processes (lecture slides) (), p. 25, 26, 27
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 291, 292, 293
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 21, 22
[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 25
[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 19, 20, 21
