---
type: Process
title: roll forming
description: Roll forming is a continuous cold process that progressively bends a metal strip through successive roll stations into a constant cross-section profile.
tags:
- roll forming
- sheet metal
- continuous forming
- rollers
- profile
- cold forming
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0227
  resource: /references/R0227.md
  title: 'Sheet Metal Forming Explained: An Introduction To The Basics'
- id: R0228
  resource: /references/R0228.md
  title: 'Sheet Metal Forming: Process & Application'
- id: R0352
  resource: /references/R0352.md
  title: Understanding and Controlling End-Flare Error in Rollforming
- id: R0395
  resource: /references/R0395.md
  title: Optimization of the Spring-Back in Roll Forming Process with Finite Element Simulation
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0489
  resource: /references/R0489.md
  title: Roll Forming Handbook
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0524
  resource: /references/R0524.md
  title: Safeguarding Equipment and Protecting Employees from Amputations (OSHA 3170-02R)
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Roll forming is a continuous process in which a flat strip or sheet is passed through successive pairs of contoured rolls that progressively bend it into a predetermined profile. The bends are straight, longitudinal and parallel, and the process is generally carried out cold without intended thickness change. It is suited to long, uniform parts with complex cross sections.[^R0489][^R0352][^R0152][^R0573]

# Key facts

### Process and capability
- Roll forming bends the sheet gradually through a set of rollers rather than stretching and drawing a blank.[^R0212]
- Only bending occurs in the process, and all bends are parallel.[^R0152]
- The process can need up to 35 roll stands depending on cross-section complexity.[^R0212]
- Roll forming distorts only a small area of the blank at a time, giving energy efficiency relative to stamping.[^R0212]
- Roll forming suits long parts from meters to tens of meters and sheet thickness of about 0.5 mm to 4 mm.[^R0228]
- Wide panels such as roofing sheet or complicated channel sections can be made by roll forming.[^R0573]
- Roll forming produces continuous shapes such as rails, supports and channels.[^R0227]
- Roll-forming is extremely rapid and almost any shape is possible.[^R0139]

### Thickness and properties
- Roll forming is described as preserving material thickness to a nearly uniform degree, so mechanical properties, mass distribution and surface quality are largely maintained.[^R0352][^R0352]
- In practice the thickness is almost always reduced at bend lines, and outside fibers of thin curved products are thinner than inside fibers.[^R0489]
- The baseline definition of no thickness change is therefore described as having exceptions; the notes disagree on whether thickness is preserved or almost always reduced at bend lines.[^R0489][^R0352]

### Economics and volume
- Roll forming is preferred for high-volume production due to high production rates and low labor needs.[^R0352]
- Lengthy setup times restrict use in low-volume production.[^R0352]
- Changeover, setup and adjustment may take several hours.[^R0152]
- After the Second World War roll forming became a significant share of sheet metal fabrication; by the 1970s about 35 to 40 percent of sheet products from North American steel mills were processed through roll formers.[^R0489]

### Exceptions and limits
- Exceptions to the baseline definition include products exiting curved or spiral, bend lines at 90 degrees to the longitudinal bend line, non-parallel or non-straight bend lines, and rolling at elevated temperature.[^R0489]
- Roll forming relies on well-designed tooling and consistent material properties.[^R0228]

# Equations
No equations are given in the source notes. The minimum bend guidance is expressed as a ratio $R/t$, where $R$ is the bend radius and $t$ is the sheet thickness; $R/t > 3$ is generally considered safe.[^R0486][^R0486]

# Practical guidance
- Roll design should form the required shape within tolerances with the fewest incremental passes; too few passes distort the product from excessive stress, while too many make tooling and the process uneconomical.[^R0490]
- Keep $R/t$ greater than 3 where possible; use relaxed tolerances on large radii and add local bendlines to stiffen wide sections.[^R0486]
- Avoid narrow high rolls to prevent breaking, and note that short legs are difficult to roll form.[^R0486]

# Related concepts

- [bending](/plasticity/bending.md)
- [springback](/springback_residual/springback.md)
- [roll design](/tooling_equipment/roll-design.md)
- [forming](/formability_failure/forming.md)
- [ultra-high-strength steel](/hardening_microstructure/ultra-high-strength-steel.md)
- [sheet metal forming](/plasticity/sheet-metal-forming.md)
- [end flare](/springback_residual/end-flare.md)
- [residual stress](/springback_residual/residual-stress.md)
- [forming station](/tooling_equipment/forming-station.md)
- [u bending](/plasticity/u-bending.md)
- [bend line](/tooling_equipment/bend-line.md)
- [number of passes](/process_design_simulation/number-of-passes.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 9
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 29
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 19, 20
[^R0227]: Sheet Metal Forming Explained: An Introduction To The Basics (2025), p. 4
[^R0228]: Sheet Metal Forming: Process & Application (), p. 5
[^R0352]: Understanding and Controlling End-Flare Error in Rollforming (2025), p. 1, 2
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 15
[^R0489]: Roll Forming Handbook (2005), p. 21, 22, 23
[^R0490]: Roll Forming Handbook (2005), p. 52, 53
[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
