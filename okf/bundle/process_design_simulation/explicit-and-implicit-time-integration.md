---
type: Model
title: explicit and implicit time integration
description: Explicit and implicit schemes both have been used for SPIF simulation; explicit runs are faster for toolpath optimisation but implicit runs are costly, and the largest thickness discrepancy occurs at vertical step-downs.
tags: []
sources:
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Explicit and implicit schemes both have been used for SPIF simulation; explicit runs are faster for toolpath optimisation but implicit runs are costly, and the largest thickness discrepancy occurs at vertical step-downs.

# Key facts

- Switching from explicit to implicit integration with mass scaling did not considerably deteriorate results but increased calculation time from 30 minutes to more than three hours for a conical shape.[^R0497]
- The largest difference between explicit and implicit thickness predictions occurred at the vertical step down, due to high kinetic energy transmitted through the tool during the sudden change from in-plane to vertical movement.[^R0497]
- Tool travel speed and sheet density cause inertial effects; explicit schemes were concluded to be usable for SPIF toolpath optimisation.[^R0497]

# Related concepts

- [finite element simulation of single point incremental forming](/process_design_simulation/finite-element-simulation-of-single-point-incremental-forming.md)
- [step down](/process_design_simulation/step-down.md)
- [tool path](/process_design_simulation/tool-path.md)

[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 20
