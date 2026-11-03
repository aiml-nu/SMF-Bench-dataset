---
type: Model
title: homogenization scheme
description: Polycrystal interaction model (Full-Constraint FC or self-consistent SC/VPSC) used to link grain behaviour to bulk response; choice strongly changes predicted FLDs.
tags: []
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Polycrystal interaction model (Full-Constraint FC or self-consistent SC/VPSC) used to link grain behaviour to bulk response; choice strongly changes predicted FLDs.

# Key facts

- The FC model is less accurate than VPSC for FLD prediction near equi-biaxial stretching, giving unrealistically high limit strains as the biaxial ratio rho approaches 1 for textured materials.[^R0406]
- VPSC yield loci are blunter than FC loci for random texture, which explains higher VPSC limit strains.[^R0406]
- For DQ-type steel, the VPSC MK model separates safe and unsafe regions over the whole biaxial range, while FC is accurate only up to rho of about 0.3.[^R0406]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [yield locus shape](/plasticity/yield-locus-shape.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 211, 219, 220
