---
type: Model
title: stamping cost model
description: A spreadsheet-style cost model that estimates per-part stamping fabrication cost from part geometry, forming complexity, press and tooling costs, labour, energy, overhead and production volume.
tags:
- stamping
- cost model
- tooling
- press cost
- fabrication cost
- scrap
sources:
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The stamping cost model is a cost estimation tool developed at the Materials Systems Lab. It estimates the manufacturing cost of stamped parts from part geometry, forming complexity, press and tooling costs, and production inputs. It splits cost into variable and fixed components and reports fabrication cost per piece. [^R0531]

# Key facts

### Scope and outputs
- The model calculates material required and scrap that can be recycled and credited against material cost. [^R0531]
- It determines tooling and press cost, number of presses and forming time from part geometry and complexity. [^R0531]
- It handles steel and aluminum stampings, offers transfer, tandem and progressive die technologies, and three automation levels within tandem stamping that alter labour cost and production rate. [^R0531]

### Forming and hits
- Forming ratios of the blank from part geometry, used with forming limit diagrams of the metal, determine the number of stamping hits needed to form the part without tearing. [^R0531]
- Number of stamping hits is estimated from draw operations: box draw hits, and cylindrical draw hits based on reduction ratio and H/D and T/D ratios, plus other hits for trimming, flanging and piercing. [^R0531]
- Tooling cost is computed from the number of stamping hits and the stamping tool set cost. [^R0531]

### Press and machine cost
- Press cost is assumed to be a function of tonnage rating and bed size, fitted by regression on manufacturer price data; cost rises as either increases. [^R0531]
- Dedicated machines carry their full cost for the part, while non-dedicated machines are assumed fully utilized. Steel stamping machines are modeled as non-dedicated, and tooling is always dedicated. [^R0531]

### Cost structure
- The model splits costs into variable costs (material, labour, energy) and fixed costs (main machine, tooling, overhead, building, maintenance). Fixed costs dominate fabrication cost in the stamping and tooling results. [^R0531]
- Annual scrap is assigned a scrap recovery value of $0.10/kg. [^R0531]

### Exogenous inputs (example case)
- Annual production volume of 200,000 parts/yr, 240 days per year, wage of $35.00/hr including benefits, energy cost of $0.10/kWh, interest rate of 12%, equipment life of 30 yr, fixed overhead rate of 35%, and building cost of $1,500/sqm. [^R0531]

### Reported results
- In the example stamping case the total fabrication cost is about $1.47 per piece, of which tooling is about $0.56 per piece. [^R0531]
- The cost summary for the full line gives about $1.68 per piece with tooling at $0.64 per piece. These two figures are reported from different views of the model and are not reconciled in the notes. [^R0531]

# Equations
- Press cost is treated as a regression function of tonnage rating and bed size: $C_{press} = f(T, B)$, where $C_{press}$ is press cost, $T$ is tonnage rating and $B$ is bed size; cost increases with either $T$ or $B$.
- Hit count depends on the reduction ratio and the ratios $H/D$ (cup height to diameter) and $T/D$ (thickness to diameter) for cylindrical draws.

# Practical guidance
- Use forming ratios with forming limit diagrams of the metal to check the number of stamping hits needed to avoid tearing. [^R0531]

# Related concepts

- [tailor welded blank](/hardening_microstructure/tailored-welded-blank.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [springback](/springback_residual/springback.md)
- [stamping](/tooling_equipment/stamping.md)
- [tooling cost](/economics_sustainability/tooling-cost.md)
- [blanking](/tooling_equipment/blanking.md)

[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 38, 39, 40, 41, 42, 70, 72, 73, 76, 77, 78
