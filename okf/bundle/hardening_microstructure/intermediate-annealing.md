---
type: Practice
title: intermediate annealing
description: Heat treatment applied between cold working passes to restore ductility so that repeated deformation can continue.
tags:
- annealing
- heat treatment
- cold working
- ductility
- wire drawing
- multilayer sheet
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Intermediate annealing is a heat treatment applied between successive cold working passes, such as drawing or rolling passes. It restores ductility lost to work hardening, allowing deformation to continue. It is used so that drawing can proceed without wire breaks or excessive die wear.

# Key facts

### Drawing
- Cold working raises hardness and reduces ductility, so multi-die drawing requires soft annealing at intermediate stages [^R0317]
- Repeated drawing and soft annealing can produce wires finer than a human hair at a reasonable cost [^R0317]
- Soft annealing between drawing passes allows drawing to continue without wire breaks or excessive die wear [^R0317]

### Multilayer sheet rolling
- Intermediate annealing leads to recovery or recrystallisation, enabling repeated work hardening that suppresses necking and fracture after severe deformation [^R0517]
- Its layer-continuity benefit holds until layer thickness falls to about 1 micrometre, below which grain size is comparable to layer thickness [^R0517]

# Practical guidance
- Apply soft annealing at intermediate stages of multi-die drawing to restore ductility [^R0317]

# Related concepts

- [wiredrawing](/plasticity/wiredrawing.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [accumulative roll bonding](/plasticity/accumulative-roll-bonding.md)
- [plastic instability in multilayer sheets](/formability_failure/plastic-instability-in-multilayer-sheets.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 39
[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 20
