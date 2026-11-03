---
type: Property
title: thickness distribution
description: Variation of sheet thickness across a formed part, a key measure of incremental forming quality and a check on simulation accuracy.
tags:
- thickness
- incremental forming
- thinning
- uniformity
- simulation validation
- SPIF
sources:
- id: R0326
  resource: /references/R0326.md
  title: The Application of Flow Stress Model to Sheet Metal Forming Simulation
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Thickness distribution describes how sheet thickness varies across a formed part. In incremental forming, thinning is a major bottleneck, and uniformity is a central quality concern. Thickness profiles along a formed section are also used to check simulated results against experiment.

# Key facts

### Uniformity and thinning
- Achieving uniform thickness is difficult; multipoint, multi-pass and hybrid incremental forming have been shown to reach the maximum thinning limit and more consistent thickness [^R0405]
- Uneven thickness distribution is a drawback of SPIF and is addressed by TPIF and hybrid stretch-SPIF [^R0405]
- Local thinning occurs at steep walls and a central bulge forms; uniformity is improved by parameter optimisation and multistage or double-pass strategies [^R0405]
- SPIF gives uneven distribution while TPIF, MPIF and hybrid ISF give more uniform results [^R0405]

### Formation mechanisms
- Successive laps push surface material toward the centre, which causes a central bulge and higher centre thickness than the blank [^R0405]
- In the zone near the blank holder, bending dominates and thickness is larger and non-uniform; in the later stretching zone thickness is more uniform but lower [^R0405]

### Process influences
- Double-pass forming gives more uniform thickness and avoids excessive thinning compared with single-pass forming [^R0405]
- A softer cushion material gives more uniform thickness and lower variation than a hard cushion in micro multipoint forming [^R0405]

### Simulation validation
- Simulated thickness distributions for the flow stress models were compared with measured thickness along section A-A of the formed hemisphere [^R0326]
- The point list model showed a large deviation from experiment at about 20 to 40 mm from the centre, where the constant stress extrapolation is inadequate [^R0326]

# Practical guidance
- Use double-pass or multistage strategies, and optimise process parameters, to improve thickness uniformity [^R0405]
- Consider multipoint, multi-pass or hybrid incremental forming to achieve more consistent thickness [^R0405]
- Use a softer cushion material in micro multipoint forming to obtain more uniform thickness [^R0405]

# Related concepts

- [wall angle](/formability_failure/wall-angle.md)
- [formability](/formability_failure/formability.md)
- [flow stress model](/plasticity/flow-stress-model.md)
- [hemisphere forming](/process_design_simulation/hemisphere-forming.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [sine law of thickness](/formability_failure/sine-law-of-thickness.md)
- [step size](/process_design_simulation/step-size.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)
- [thinning](/formability_failure/sheet-thinning.md)

[^R0326]: The Application of Flow Stress Model to Sheet Metal Forming Simulation (2010), p. 4, 5
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 45, 61, 62, 63, 71
