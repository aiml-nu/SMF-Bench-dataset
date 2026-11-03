---
type: Property
title: drawbead force
description: Restraining force generated when sheet metal is drawn over drawbead restraints, combining bending/unbending deformation and friction contributions.
tags:
- drawbead
- drawing force
- clamping force
- friction
- cyclic hardening
- sheet forming
sources:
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
The drawbead force is the restraining force developed when sheet metal is drawn through beads in a die. It has a deformation (bending and unbending) component and a friction component. Design of a drawbead requires both the drawing force and the clamping force.

# Key facts

### Components
- Drawbead drawing force has two contributions: the deformation force from bending and unbending the sheet, and the friction force at the bead and shoulders [^R0456]
- The deformation part can be measured with frictionless roller beads; the friction part is obtained by subtracting it from the force measured in fixed beads [^R0455]
- Each bend-unbend-rebend sequence adds a net tensile force, so drawing force increases with each bend and friction contribution as the sheet passes through the drawbead [^R0456]

### Friction share
- For mild lubricant (mill oil) on steel, friction accounted for about 38-45% of total drawing force; for the best soap-base lubricant it fell to about 13-19% [^R0455][^R0456]
- Friction can contribute up to 50% of the drawing load for poor lubricants [^R0455][^R0456]

### Definitions of forces
- Drawing force is the force needed to pull the sheet through the beads; clamping force holds the opposing binder faces at fixed separation, setting bead depth [^R0455][^R0456]

### Strain and hardening
- Bending in a drawbead strains the top surface in tension and the bottom in compression, with a neutral axis between them; for 1 mm A-K steel the total accumulated surface strain was about 46-53% while net tensile strain was about 9-10% [^R0455]
- Strain hardening in drawbeads is cyclic, with strain reversing about four times; isotropic hardening is inadequate and a kinematic hardening model including cyclic hardening is needed [^R0455]

### Strain rate and friction modelling
- Strain rates in drawbeads are about three orders of magnitude above standard tensile test rates (about 3.5-7 per second at 85 mm/s) [^R0455]
- Strain-rate hardening must be modelled for steel but not for aluminium in drawbead forces; friction is adequately represented by a Coulomb coefficient of friction [^R0455]

### Context
- Drawbead forces depend on sheet deformation, friction, cyclic strain effects and strain rate effects [^R0456]
- Beads restrain sheet flow in deep drawing, and their restraint effects can be studied by specially designed tests [^R0456]

# Equations
- Total drawing force $F_{total} = F_{deformation} + F_{friction}$, where $F_{deformation}$ is the bending/unbending component (measured with frictionless rollers) and $F_{friction}$ is the friction component at the bead and shoulders [^R0455][^R0456]

# Practical guidance
- Use a good soap-base lubricant rather than mill oil to reduce the friction share of drawing force, since friction fell from about 38-45% to about 13-19% of total force [^R0455][^R0456]
- Model steel with strain-rate hardening and a kinematic cyclic hardening model; aluminium does not require strain-rate hardening in drawbead force models [^R0455]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [drawbead](/tooling_equipment/drawbead.md)
- [friction](/tribology/friction.md)
- [lubricant](/tribology/lubricant.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [strain rate hardening](/rate_temperature/strain-rate-hardening.md)
- [bending deformation force](/plasticity/bending-deformation-force.md)
- [strain-rate effects](/rate_temperature/strain-rate-effects.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 179, 181, 182, 184, 187, 188, 200, 203, 212
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 182, 183, 197, 198, 203, 212, 405, 413
