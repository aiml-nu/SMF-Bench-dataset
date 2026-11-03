---
type: Property
title: material utilisation
description: Material utilisation is the fraction of strip or coil material that ends up as useful blank or final component area or mass, equal to one minus process yield loss.
tags:
- material utilisation
- yield loss
- blanking
- coil
- scrap
- sheet metal
aliases:
- material utilization
sources:
- id: R0530
  resource: /references/R0530.md
  title: Stamping strip layout for optimal raw material utilization
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Material utilisation is the fraction of purchased strip or coil material that is converted into blank area or retained in the final component. It is computed as blank area divided by the strip area consumed per blank (pitch times strip width), and at process level as one minus the process yield loss [^R0530][^R0540]. Blanking layout and orientation strongly influence the achieved value [^R0530].

# Key facts

### Definition and calculation
- Material utilisation equals one minus the process yield loss, where yield loss is total scrap generated divided by total coil mass consumed [^R0540][^R0540].
- Material utilization is the blank area divided by the strip area consumed per blank (pitch times strip width) [^R0530].

### Layout and orientation effects
- Selecting the orientation with minimum pitch does not necessarily maximise material utilization, because strip width also changes with orientation [^R0530].
- In a T-shaped blank example, utilization varied from about 33% to 53% with orientation, with an optimum of 53.3% at 18.43 degrees [^R0530][^R0530].
- Utilization versus orientation can have steep slopes, so blanking die efficiency is very sensitive to small orientation changes [^R0530].

### Industry benchmarks
- Across 46 models, material utilisation varied by a 34% range, showing large variation between organisations and vehicles [^R0540][^R0540].
- Material utilisation falls as yield loss per car rises, though the trend is not exact because of variation in car size [^R0540].
- Material utilisation showed no relationship with vehicle attributes such as number of BIW components, region, volume or segment, suggesting it results from business decisions [^R0540].
- Best practice material utilisation of 70% (scrapping only 30% of coil) would reduce the volume adjusted average yield loss by 57% [^R0540][^R0540].
- The 70% best-practice case is stated to save about 25 million tonnes CO2 and £8 billion annually [^R0540][^R0540].

# Equations
- $\eta = \frac{A_B}{p\,w_S}$, where $\eta$ is material utilization, $A_B$ is blank area, $p$ is strip pitch, and $w_S$ is strip width [^R0530].
- $\text{Material Utilisation} = 1 - \text{Process Yield Loss}$, where utilisation is the share of coil mass retained in the final part and yield loss is the share scrapped [^R0540][^R0540].
- $\text{Process Yield Loss} = \frac{\sum \text{Scrap Generated in Manufacturing Process}}{\sum \text{Coil Mass}}$, where the numerator is total scrap mass and the denominator is total coil mass consumed [^R0540][^R0540].

# Practical guidance
- Evaluate orientation with both pitch and strip width, not pitch alone, when choosing blank layout [^R0530].
- Because utilization is sensitive to small orientation changes, optimise orientation carefully in blanking die design [^R0530].

# Related concepts

- [yield loss](/economics_sustainability/yield-loss.md)
- [strip layout](/process_design_simulation/strip-layout.md)
- [blank orientation](/process_design_simulation/blank-orientation.md)
- [pitch](/process_design_simulation/progression.md)
- [strip width](/process_design_simulation/strip-width.md)
- [yield improvement](/economics_sustainability/yield-improvement.md)
- [nesting](/process_design_simulation/nesting.md)
- [blank holder](/tooling_equipment/blank-holder.md)
- [addendum surface](/process_design_simulation/addendum-surface.md)

[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 1, 4, 6, 7, 8
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 12, 15, 17, 34, 38, 41, 42, 43
