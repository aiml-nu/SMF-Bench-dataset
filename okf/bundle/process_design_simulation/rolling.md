---
type: Process
title: rolling
description: Rolling is a continuous plastic deformation process that reduces the thickness of long constant-section workpieces by compressing them between rotating rolls, producing sheet, plate, shapes or tubes.
tags:
- rolling
- metal forming
- sheet metal
- hot rolling
- cold rolling
- friction
aliases:
- metal rolling
sources:
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
- id: R0580
  resource: /references/R0580.md
  title: 'Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rolling is a continuous plastic deformation process in which a workpiece is squeezed between rotating rolls to reduce its thickness or change its section. It is the most common and economical metal forming process and is used for flat, shape and tube rolling, hot or cold. Sheet or plate is passed through rolls, and a three-roll machine can also be used to bend it into a curve or cylinder.[^R0325][^R0403][^R0580][^R0173]

# Key facts

### Temperature and product
- Hot rolling is performed above roughly half the absolute melting temperature, while cold rolling occurs near room temperature, possibly slightly higher due to plastic work heating.[^R0580]
- During hot rolling, new grains form and grow, and recrystallization completes to give a product with small uniform grains.[^R0485]
- Cold rolled sheet is stronger, has tighter thickness tolerance and a scale-free surface compared with hot rolled sheet.[^R0325]

### Process types
- Flat rolling produces plates and sheets from slabs, while shape rolling uses grooved rolls to form I-beams, rails and bars; shape rolling can form I-beams and L-beams.[^R0403][^R0325]
- Tube rolling uses a mandrel placed inside the tube to prevent collapse caused by rolling pressure.[^R0580]
- Rollers handle about 1 to 5+ m widths and materials from 1 mm to 50 mm+ thickness.[^R0173]

### Deformation behaviour
- Strip thickness reduces from h_o to h_f and width changes from w_o to w_f, while the strip exits at a higher speed than the entry.[^R0485]
- Large total reductions are applied progressively in several stands, which create interstand tensions in the rolling or opposite direction.[^R0580]

### Friction
- Friction must be controlled in rolling; the coefficient of friction is 0.05-0.10 for cold rolling with lubricant and about 0.2 for hot rolling.[^R0403]

### Roll geometry
- Small-diameter work rolls limit the width of the deforming region and thus the roll separating force, while larger backup rolls prevent excessive bending of the work rolls.[^R0580]

### Springback and bending
- Rolled parts are made slightly tighter than the required radius to compensate for springback.[^R0173]
- Producing a cylinder may need a pre-bend so the two ends meet after rolling.[^R0173]

# Equations
- $h_o$ = entry strip thickness; $h_f$ = exit strip thickness; reduction in thickness is $h_o - h_f$.[^R0485]
- $w_o$ = entry strip width; $w_f$ = exit strip width.[^R0485]

# Practical guidance
- Control friction with lubricant in cold rolling, since the coefficient of friction is 0.05-0.10 with lubricant versus about 0.2 in hot rolling.[^R0403]
- Over-bend rolled parts slightly tighter than the required radius to compensate for springback.[^R0173]
- Use a mandrel inside tubes to prevent collapse during tube rolling.[^R0580]

# Related concepts

- [draft](/process_design_simulation/draft.md)
- [springback](/springback_residual/springback.md)
- [sheet metal bending](/plasticity/sheet-metal-bending.md)
- [friction](/tribology/friction.md)
- [forward slip](/plasticity/forward-slip.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [rolling force](/plasticity/rolling-force.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [hot working](/hardening_microstructure/hot-working.md)
- [slab method](/process_design_simulation/slab-method.md)

[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 6, 7
[^R0325]: Metal forming processes (lecture slides) (), p. 51, 53
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 88, 89
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 18, 19
[^R0580]: Chapter 9: steadystate forming problems - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 4, 5
