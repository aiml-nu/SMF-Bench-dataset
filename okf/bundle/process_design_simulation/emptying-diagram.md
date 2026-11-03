---
type: Model
title: emptying diagram
description: Grid-line diagram tracing which billet material has flowed out of the die at each instant of extrusion, built from transverse and longitudinal emptying lines or computed by FEM.
tags:
- extrusion
- emptying diagram
- flow analysis
- grid lines
- FEM
- billet flow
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
An emptying diagram is a grid-line tracing method that shows how billet material flows out of the container during extrusion. It is formed by transverse (T) and longitudinal (L) emptying lines that separate material already extruded from material still in the container. It can be drawn manually or computed by backward FEM tracking from the final part to the initial slug.

# Key facts

### Construction
- A transverse emptying line (T-line) is drawn through the grid elements in the die opening when extrusion stops, separating billet material already extruded from material still in the container [^R0317]
- Merging T-lines with L-lines gives a full emptying diagram showing the sequence in which billet material flows through the die [^R0317]
- In FEM, an emptying diagram is obtained by adding a transverse line to the final simulated workpiece and running the FEM backwards to the initial state to see where its particles came from [^R0317]
- In an FEM study, a pattern of straight T and L lines was fitted to the extruded rod and traced backwards to earlier stages to create a computed emptying diagram [^R0317]

### Limitations
- Backward point tracking loses material points near the punch edge because remeshing occurs repeatedly, so part of the line must be extrapolated manually [^R0317]

### Late extrusion
- Running the simulation to the end of extrusion extended the computed emptying diagram to the rear of the upset billet, showing L-lines fanning out laterally [^R0317]
- This lateral fanning shows that steady-state flow no longer prevails in late extrusion [^R0317]

# Equations
No equations are given in the source notes.

# Practical guidance
- Extrapolate lines manually where backward FEM tracking loses material points near the punch edge [^R0317]

# Related concepts

- [backward extrusion](/process_design_simulation/indirect-extrusion.md)
- [contrast pin stripe pattern technique](/testing_characterisation/contrast-pin-stripe-pattern-technique.md)
- [direct extrusion](/process_design_simulation/direct-extrusion.md)
- [backward cup extrusion](/process_design_simulation/backward-cup-extrusion.md)
- [deformed grid pattern](/testing_characterisation/deformed-grid-pattern.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [particle path](/process_design_simulation/particle-path.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 209, 210, 211, 295, 296, 372
