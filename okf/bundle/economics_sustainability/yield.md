---
type: Property
title: yield
description: Yield is the fraction of input material or metal that leaves a process as good output, with the complement being loss or scrap.
tags:
- yield
- material utilization
- scrap
- process efficiency
- sheet metal
- embodied energy
sources:
- id: R0532
  resource: /references/R0532.md
  title: Creating a Process-based Cost Model (3.080 Economic & Environmental Issues in Materials Selection, lecture slides)
- id: R0535
  resource: /references/R0535.md
  title: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors
- id: R0543
  resource: /references/R0543.md
  title: Scrap, carbon and cost savings from the adoption of flexible nested blanking
- id: R0548
  resource: /references/R0548.md
  title: 'Lec 18 : Sheet metal forming: Stock Layout-Nesting'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Yield is the fraction of material entering a process that leaves as good output. Across sources it is expressed as metal passed downstream divided by all inputs, goods mass divided by raw material mass, or blank area divided by stock area. The complement of yield is yield loss or scrap, and in sheet blanking yield is also called material utilization.

# Key facts

### Definition and calculation
- Yield is metal passed to the downstream process divided by all process inputs, with yield loss equal to one minus yield; internal reprocessing is included in the inputs because it drives energy use. [^R0535]
- Process yield is the goods mass divided by raw material mass, with scrap mass equal to input minus output. [^R0543]
- For blanking, material utilization (yield) equals blank area divided by stock area times 100 percent, and the remainder is scrap, so the two sum to 100 percent. [^R0548]
- For complex blank shapes where blank area is hard to compute, utilization is estimated from progression times strip width divided by the number of blanks made per progression. [^R0548]

### Cumulative and supply-chain effects
- Cumulative yield is the product of individual process yields along the supply chain, starting from 1 t of liquid metal. [^R0535]
- Yield losses in forming and fabrication multiply along the supply chain, so the embodied energy of a finished product can be up to 15 times the embodied energy of the original liquid metal. [^R0535][^R0535]
- A 1 percentage point yield improvement in steelmaking reduces carbon emissions by about 0.8%, while the same improvement at stamping reduces them by about 1.4%. [^R0543]
- Ratio of good output mass to raw material input mass; improving downstream yield gives greater CO2 savings than upstream improvements. [^R0543]

### Testing yield in optoelectronics
- Final test yield strongly affects unit cost of monolithically integrated laser-modulator devices; cost sensitivity was evaluated over test yields from 0.3 to 0.9 across volumes of 2,000 to 50,000 units. [^R0532]
- A process-based model captures the effect of process-derived yields at testing. [^R0532]

# Equations
- $Y = \frac{\text{Metal to downstream process}}{\text{All process inputs}}$, $Y_{loss} = 1 - Y$: yield and yield loss for a process, with inputs including internally reprocessed metal. [^R0535]
- $Y_{cum,i} = Y_{cum,i-1} \times Y_i$, $Y_{cum,0}=1$: cumulative yield after process $i$, where $Y_i$ is the process yield of step $i$. [^R0535]
- $m_g = \eta m_m$, $m_s = (1-\eta) m_m$: goods mass $m_g$ and scrap mass $m_s$ from raw material mass $m_m$ at process yield $\eta$. [^R0543]
- $\eta = \frac{B}{A}\times 100$: utilization (yield) percentage, where $B$ is blank area produced and $A$ is area of uncut sheet. [^R0548]
- $S = \frac{A-B}{A}\times 100$: scrap percentage, where $A$ is area of uncut sheet and $B$ is blank area. [^R0548]
- $A_{blank}=\frac{p\,w}{n}$: sheet area used per blank by the indirect method, where $p$ is progression (feed step), $w$ is strip width, and $n$ is number of blanks in one progression. [^R0548]

# Practical guidance
- Improving downstream yield gives greater CO2 savings than upstream improvements. [^R0543]

# Related concepts

- [scrap](/economics_sustainability/scrap.md)
- [cost elasticity to yield](/economics_sustainability/cost-elasticity-to-yield.md)
- [unit cost](/economics_sustainability/unit-cost.md)
- [process scrap](/economics_sustainability/process-scrap.md)
- [cumulative energy](/economics_sustainability/cumulative-energy.md)
- [embodied energy](/economics_sustainability/embodied-energy.md)
- [material efficiency](/economics_sustainability/material-efficiency.md)
- [blanking](/tooling_equipment/blanking.md)
- [stamping](/tooling_equipment/stamping.md)
- [stock layout](/process_design_simulation/stock-layout.md)
- [nesting](/process_design_simulation/nesting.md)
- [pitch](/process_design_simulation/progression.md)

[^R0532]: Creating a Process-based Cost Model (3.080 Economic & Environmental Issues in Materials Selection, lecture slides) (2005), p. 9, 13
[^R0535]: Assessing the potential of yield improvements, through process scrap reduction, for energy and CO2 abatement in the steel and aluminium sectors (2011), p. 1, 2, 3, 7
[^R0543]: Scrap, carbon and cost savings from the adoption of flexible nested blanking (2019), p. 2, 3
[^R0548]: Lec 18 : Sheet metal forming: Stock Layout-Nesting (2025), p. 3, 4, 6
