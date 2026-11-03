---
type: Operation
title: accumulative roll bonding
description: Accumulative roll bonding (ARB) is a sheet severe plastic deformation process in which stacked sheets are repeatedly rolled, cut and restacked to build ultrafine-grained or nanoscale multilayer sheets.
tags:
- accumulative roll bonding
- arb
- severe plastic deformation
- multilayer sheet
- interface morphology
- sheet metal
sources:
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Accumulative roll bonding (ARB) is a sheet-based severe plastic deformation bonding process. Two sheets are stacked, rolled to bond them, cut in halves and restacked, with the cycle repeated. It is used to produce ultrafine-grained or nanoscale multilayer sheets and composites. It serves as the reference point for accumulative extrusion bonding (AEB).[^R0517][^R0550]

# Key facts
- Process cycle: two sheets are stacked, rolled to 50% reduction per cycle with bonding, cut in halves and restacked; sheet thickness stays constant while the interface count grows exponentially with cycles.[^R0517]
- Bonding threshold: most ARB literature reports 50% as the low-end deformation needed to achieve bonding, which is lower than the strain required in AEB.[^R0550]
- Surface preparation: interfacial surfaces are typically degreased with acetone and scratch-brushed with stainless steel bristles before stacking.[^R0550]

### Interface morphology
- Interfaces remain straight at low cycle numbers or for similar materials, and become wavy at higher cycles or for dissimilar materials.[^R0517]
- Interface roughening develops faster and more severely with more rolling cycles when the starting materials differ strongly.[^R0517]
- Interfaces become discontinuous through necking and fracture of the harder or less ductile layer.[^R0517]
- Cutting and stacking makes the layers discontinuous, so finite element modelling is difficult beyond a few cycles.[^R0517]

### Layer continuity and limits
- Intermediate annealing between passes restores work hardening and keeps layers continuous; Cu/Nb layers down to about 10 nm were reached with reductions under 10% per pass.[^R0517]
- Premature layer fracture limits fabrication of nanosized Al/Ni multilayers; intermediate heat treatment or cross rolling can reduce it.[^R0517]

# Equations
- Interface count after $n$ cycles grows exponentially with $n$ while sheet thickness remains constant (qualitative relation as stated in the source notes; no explicit formula given).[^R0517]

# Practical guidance
- Use intermediate annealing between passes to restore work hardening and keep layers continuous, especially when targeting thin layers.[^R0517]
- Use reductions under 10% per pass when aiming for very thin layers such as about 10 nm in Cu/Nb.[^R0517]
- Apply intermediate heat treatment or cross rolling to reduce premature layer fracture when fabricating nanosized Al/Ni multilayers.[^R0517]
- Degrease with acetone and scratch-brush with stainless steel bristles before stacking.[^R0550]

# Related concepts

- [clad rolling](/formability_failure/clad-rolling.md)
- [cross accumulative roll bonding](/formability_failure/cross-accumulative-roll-bonding.md)
- [intermediate annealing](/hardening_microstructure/intermediate-annealing.md)
- [plastic instability in multilayer sheets](/formability_failure/plastic-instability-in-multilayer-sheets.md)
- [interface roughening](/formability_failure/interface-roughening.md)
- [necking degree](/springback_residual/necking-degree.md)
- [accumulative extrusion bonding](/tooling_equipment/accumulative-extrusion-bonding.md)
- [surface preparation](/quality_defects/surface-preparation.md)
- [bonding interface](/quality_defects/bonding-interface.md)

[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 3, 4, 17, 20, 25, 26
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 137, 148, 154
