---
type: Phenomenon
title: dead zone
description: A stagnant, weakly deforming region of workpiece material that sticks to or lies against a tool surface and shields the main flow, typically forming under dies, at container corners, or at high friction.
tags:
- dead zone
- stagnant flow
- friction
- shear band
- extrusion
- compression
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A dead zone is a region of workpiece material that remains essentially stationary or undergoes only little plastic deformation during forming. It sits adjacent to a tool surface, often as a triangular wedge under a die or as a stagnant corner in extrusion. Its boundaries with the main metal flow are typically shear bands.

# Key facts

### Geometry and location
- Dead zones form under each die as triangular regions with only small plastic deformation, extending as wedges into the plastic zone. [^R0317]
- At high width-to-thickness ratio (alpha of about 2) two dead zones form below the dies in plane strain compression. [^R0317]
- In cylinder compression, conical dead zones form below each compression platen because friction causes barreling. [^R0317]
- A characteristic dead zone appears at the centre of a cylinder compressed with friction factor m = 0.4 in FEA. [^R0317]
- Dead zones form at die corners in plane strain compression and in extrusion, where material is stagnant and deformation is limited. [^R0317]
- In extrusion through a flat-faced die, a dead zone of billet metal forms in front of the die and the interior flow occurs against it. [^R0317]
- In wiredrawing simulations a small stagnant dead zone forms adjacent to the conical die face, with shear bands forming on both sides of it. [^R0317]
- In strip rolling, dead zones lie between the legs of deformation crosses and the material passes through them during rolling. [^R0317]

### Number and flow behaviour
- In extrusion welding FEM, four dead zones are predicted in the die, with very low flow velocity compared with the metal streams. [^R0317]
- Pronounced shear bands form in the boundary layers between dead zones and the main metal stream. [^R0317]
- Strain rates in dead zones predicted by FEM are below 0.05 s-1. [^R0317]

### Influence of friction
- Dead zone size increases when friction along the container wall is high, since the peripheral layer is retained. [^R0317]
- Dead zones are associated with high friction, where material sticks to the die and does not flow. [^R0317]

# Practical guidance
- Dead zone size grows with container wall friction, so reducing that friction limits the retained peripheral layer. [^R0317]

# Related concepts

- [shear cross](/process_design_simulation/shear-cross.md)
- [plane strain compression test](/testing_characterisation/plane-strain-compression-test.md)
- [friction hill](/tribology/friction-hill.md)
- [tresca friction](/tribology/tresca-friction.md)
- [shear band](/formability_failure/shear-band.md)
- [friction](/tribology/friction.md)
- [extrusion welding](/process_design_simulation/extrusion-welding.md)
- [deformation cross](/process_design_simulation/deformation-cross.md)
- [wiredrawing](/plasticity/wiredrawing.md)
- [extrusion](/process_design_simulation/extrusion.md)
- [plane strain compression](/testing_characterisation/plane-strain-compression.md)
- [metal flow in extrusion](/process_design_simulation/metal-flow-in-extrusion.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 53, 61, 244, 247, 248, 249, 260, 339, 353, 366, 402, 416, 417, 466, 470
