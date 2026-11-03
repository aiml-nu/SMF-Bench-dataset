---
type: Equipment
title: drawbead
description: A raised or stepped restraining feature on the die or blank holder that controls sheet metal flow by bending, unbending and friction.
tags:
- drawbead
- blankholder
- metal flow
- restraining force
- deep drawing
- stamping die
sources:
- id: R0140
  resource: /references/R0140.md
  title: Analysis of the risk of galling in sheet metal stamping dies with drawbeads
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0379
  resource: /references/R0379.md
  title: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design
- id: R0430
  resource: /references/R0430.md
  title: Review of warm forming of aluminum-magnesium alloys
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A drawbead is a raised or stepped feature on the die or blank holder, typically around the die opening, that restrains sheet metal flow. It is built from a semi-cylindrical bead on one binder face fitting a grooved shoulder on the opposing face, and it resists draw-in by bending, unbending and friction. Drawbeads are often the most tribologically severe region of a stamping die.[^R0140][^R0456][^R0147]

# Key facts

### Purpose and use
- Drawbeads control metal flow in complex stamping dies and reduce the blank holder force and blank size needed for stretch forming of large panels.[^R0140][^R0430]
- Drawbeads are added to the binder where friction on flat binder areas alone cannot control metal flow into the die.[^R0455][^R0456]
- A drawbead clamps the blank before punch movement and prevents draw-in of material into the die.[^R0509]
- Omitting drawbeads caused excessive draw-in and wrinkling risk in one study.[^R0140]
- In one production deep drawing of a stepped rectangular cup, no drawbead was used to facilitate metal flow.[^R0379]
- A drawbead is used as a restraint in the hole expansion test to prevent draw-in.[^R0509]

### Restraining mechanism
- Restraining force has two components: bending deformation as metal passes the bead and shoulders, and sliding friction against the bead surfaces.[^R0455][^R0456]
- Restraining force comes from energy dissipated in bending and unbending cycles as the blank passes the inserts.[^R0321]
- Each bend-unbend cycle adds a net tensile strain, so drawing force increases with each bend and friction contribution.[^R0455]
- The restraining force is mainly due to friction, bending and unbending in the bead region rather than sheet-tool friction alone.[^R0578]
- A drawbead forces the blank to bend and unbend several times, restraining the blank and increasing plastic deformation of the part.[^R0147]
- Drawbeads increase sheet flow resistance during stretching.[^R0514]

### Geometry effects
- Small rounding radii equal to sheet thickness restrict material flow heavily, leaving a large flange and substantial thinning; larger radii reduce restraint.[^R0140]
- Smaller shoulder or bead radii impose greater surface strain on the sheet; oversized clearances or incomplete bead penetration reduce the actual bending strain.[^R0455]
- Square female drawbeads give higher restraining force and blank holder force than rounded female beads because of their sharp corners.[^R0430]
- The standard DIN drawbead used by SIMEX has radii R1=3 mm, R2=6 mm and R3=3 mm.[^R0321]
- Convex part is usually on the blank holder and the groove on the female die.[^R0514]
- Drawbead height affects skid line severity.[^R0514]
- Increasing drawbead height from 0 mm to 2.5 mm raised surface roughness from 0.57 µm to 0.79 µm, because repeated bending and reverse bending raise inflow resistance and contact pressure.[^R0514]
- Simulated reverse bending strain at the skid line rose from 0.411 to 0.458 as drawbead height increased from 1.5 mm to 2.5 mm.[^R0514]
- A 5 mm high drawbead was used in one hole expansion study.[^R0509]

### Tooling and tribology
- Drawbead geometry is commonly adjusted by manual grinding during die tryout, producing a wide range of geometries in industrial dies.[^R0140]
- Drawbead radii can be changed during try-out, allowing fine control of material flow under any press conditions.[^R0321]

### Modelling
- In simulation, drawbeads can be modelled as analytic lines of node points on the die surface where lifting and friction forces are applied.[^R0147]
- In 2D simulation a drawbead is modeled by raising the thickness or strength of elements outside it, so they barely deform under the given restraining force.[^R0578]

# Equations
No equations are given in the source notes.

# Practical guidance
- Use a drawbead geometry with variable restraining force along the blank perimeter to obtain uniform thickness in the formed part and a remaining flange for trimming.[^R0140]
- Choose bead and shoulder radii with awareness that small radii increase surface strain and thinning, while larger radii reduce restraint.[^R0140][^R0455]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [drawbead force](/tooling_equipment/drawbead-force.md)
- [galling](/tribology/galling.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [sheet metal forming](/plasticity/sheet-metal-forming.md)
- [draw-wall wrinkling](/quality_defects/draw-wall-wrinkling.md)
- [splitting](/formability_failure/splitting.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [bending deformation force](/plasticity/bending-deformation-force.md)

[^R0140]: Analysis of the risk of galling in sheet metal stamping dies with drawbeads (2020), p. 2, 4, 5
[^R0147]: Topology Optimization of a Stamping Die (2006), p. 11, 49
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 30, 40
[^R0379]: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design (2002), p. 4
[^R0430]: Review of warm forming of aluminum-magnesium alloys (2008), p. 6
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 181, 182, 183, 184
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 181
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 3, 13
[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 4, 10, 16
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 35, 37
