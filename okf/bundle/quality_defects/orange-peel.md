---
type: Defect
title: orange peel
description: Orange peel is a rough, ridged surface texture defect that forms on formed sheet or tube surfaces under heavy plastic deformation, spoiling appearance and paintability.
tags:
- orange peel
- surface roughness
- grain size
- sheet forming
- tube hydroforming
- critical strain
sources:
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0486
  resource: /references/R0486.md
  title: 'Aluminium Automotive Manual - Manufacturing: 3 Forming'
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0495
  resource: /references/R0495.md
  title: Process design for multi-stage stretch forming of aluminium alloy aircraft skin
- id: R0517
  resource: /references/R0517.md
  title: A review on plastic deformation induced surface/interface roughening of sheet metallic materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Orange peel is a rough, grainy surface texture of ridges and valleys that develops on sheet or tube surfaces during forming, particularly under heavy cold working or large plastic strain. It is most pronounced in aluminum and coarse-grained steel and impairs reflectivity, paint finish and surface quality. It is also linked to proximity to the material's ductility limit.[^R0413][^R0213][^R0517]

# Key facts

### Causes and grain size
- Orange peel develops during forming and makes the surface unsatisfactory when grain size is too large.[^R0413]
- Coarse grain size (coarser than ASTM No. 7) in heavily deformed steel causes orange peel; finer grain gives smoother surfaces after forming.[^R0327]
- Above a grain size of about 45 um the orange peel problem can become visually unacceptable, and formability can degrade through early incipient neck formation.[^R0413]
- Reducing grain size from 49 x 17 um to 31 x 14 um visibly reduces orange peel after 20% strain.[^R0413]

### Strain and critical value
- For 2B06 sheet, orange peel appears when the first-stage strain exceeds a critical value of 0.077.[^R0495]
- Above the critical strain, surface roughness Ra rose from about 1 micrometre to 2-3 micrometres and Rz rose from 8-10 micrometres to 10-14 micrometres.[^R0495]
- At high draw angles an orange peel effect occurs on free surfaces with very large plastic strains, driven by texture and microstructure.[^R0492]
- Roughening can arise from deformation at earlier stages combined with an intermediate heat treatment, appearing in the next stage.[^R0495]

### Process and material context
- A smooth AA6063 tube surface develops pronounced ridges and valleys, known as orange peel, after tube hydroforming.[^R0517]
- Orange peel appears on heavily cold-worked metals such as aluminum and indicates the material is near its ductility limit.[^R0213]
- Bending along the rolling direction increases orange peel.[^R0486]

### Consequences
- Orange peel produces thickness variation and deteriorates the surface finish of the workpiece.[^R0517]
- It spoils paint finish and reduces reflectivity on steel surfaces.[^R0327]

# Equations
- $\varepsilon_{crit} = 0.077$: critical first-stage strain above which orange peel appears in 2B06 sheet (dimensionless).[^R0495]
- $Ra$: arithmetic mean surface roughness, rising from about 1 um to 2-3 um above the critical strain.[^R0495]
- $Rz$: maximum height roughness, rising from 8-10 um to 10-14 um above the critical strain.[^R0495]

# Practical guidance
- Keep grain size finer than ASTM No. 7 in heavily deformed steel to avoid orange peel.[^R0327]
- Keep stage strain below a safety-margin-reduced critical strain; a rule-of-thumb safety margin coefficient of 0.1 to 0.3 is suggested.[^R0495]
- Reduce grain size (for example from 49 x 17 um to 31 x 14 um) to visibly reduce orange peel.[^R0413]
- Avoid bending along the rolling direction where surface finish matters.[^R0486]

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [ductility](/formability_failure/ductility.md)
- [ridging](/quality_defects/ridging.md)
- [luders elongation](/formability_failure/luders-elongation.md)
- [bending](/plasticity/bending.md)
- [draw angle](/formability_failure/draw-angle.md)
- [intermediate heat treatment](/hardening_microstructure/intermediate-heat-treatment.md)
- [safety margin coefficient](/formability_failure/safety-margin-coefficient.md)
- [surface roughening](/formability_failure/surface-roughening.md)
- [shear band](/formability_failure/shear-band.md)

[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 41
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 34
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 13
[^R0486]: Aluminium Automotive Manual - Manufacturing: 3 Forming (2002), p. 8
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 11
[^R0495]: Process design for multi-stage stretch forming of aluminium alloy aircraft skin (2010), p. 2, 3, 4
[^R0517]: A review on plastic deformation induced surface/interface roughening of sheet metallic materials (2021), p. 2, 5
