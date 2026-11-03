---
type: Material
title: aluminium alloy
description: Aluminium alloys as lightweight sheet materials for automotive body parts, covering their production energy, recyclability, formability limits, strength and cost trade-offs.
tags:
- aluminium
- lightweight
- automotive
- formability
- recycling
- alloys
sources:
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
- id: R0440
  resource: /references/R0440.md
  title: A data-informed review of scientific and technological developments and future trends in hot stamping
- id: R0534
  resource: /references/R0534.md
  title: 'Sustainability issues in sheet metal forming processes: an overview'
- id: R0547
  resource: /references/R0547.md
  title: 'Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Aluminium alloys are lightweight, low-density metals used in automotive body parts and considered as alternatives to steel for hot stamping. Their primary production is energy intensive, but the metal is highly recyclable. Their formability is poorer than that of conventional deep drawing steels, and their high cost limits wider use. Specific alloys (AA3103-0, AA5251-H22, AA6082-T6) are discussed in the notes.

# Key facts

### Production and recycling
- Primary aluminium is produced by the Hall-Heroult electrolysis process at about 950 C, consuming roughly 13,000 to 18,000 kWh per ton and 31.1 GJ per ton from alumina.[^R0534]
- Aluminium is 100% recyclable; recycling yields about 5% of the CO2 of primary production, and recycled metal is indistinguishable from virgin metal.[^R0534]

### Formability and strength
- Aluminium has poorer forming capability than conventional deep drawing steels; warming below the recrystallisation temperature lowers the yield point and increases achievable expansion.[^R0534]
- AA5251-H22 has a minimum tensile strength of 190 MPa, while AA6082-T6 has a minimum of 310 MPa.[^R0547]
- AA3103-0 1.2 mm sheet, used as a test material for yield criteria, has uniaxial yield stresses of 55 MPa at 0 degrees, 56 MPa at 30 degrees, 58 MPa at 45 degrees, and 61 MPa at 75 and 90 degrees, with an equibiaxial yield stress of 60 MPa.[^R0041]

### Weight, cost and market
- Aluminium alloys can achieve 40-60 % weight reduction versus mild steel, but high processing cost and limited formability restrict their use.[^R0440]
- Projections assume aluminium cost in 2035 remains 80 % higher than UHSS, and aluminium may make up 26 % of BiW components by 2040.[^R0440]

### Carbon footprint
- Aluminium alloy AA6082 was the main contributor to the hot stamping footprint, and AA5251 was the largest factor in the cold stamping footprint.[^R0547]
- Material use was 400 g of AA6082-T6 for hot forming versus 670 g of AA5251-H22 for cold forming, a 40.3% reduction in material use.[^R0547]
- Material production dominated the carbon footprint of both the AA6082-T6 and AA5251-H22 routes.[^R0547]

# Equations
- Yield stress variation with direction for AA3103-0 is described by the measured uniaxial values listed above (sigma_0 = 55 MPa, sigma_45 = 58 MPa, sigma_90 = 61 MPa) and equibiaxial sigma_b = 60 MPa.[^R0041]

# Practical guidance
- Warming the sheet below the recrystallisation temperature lowers the yield point and increases achievable expansion, which can offset poorer forming capability.[^R0534]
- Recycling aluminium is a highly efficient route to reduce carbon footprint, since recycled metal yields about 5% of primary CO2.[^R0534]

# Related concepts

- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [HFQ process](/hardening_microstructure/hfq-process.md)
- [temperature effects in forming](/rate_temperature/temperature-effects-in-forming.md)
- [recycling of light alloy scrap](/economics_sustainability/recycling-of-light-alloy-scrap.md)
- [thickness ratio for material substitution](/economics_sustainability/thickness-ratio-for-material-substitution.md)
- [life cycle assessment](/economics_sustainability/life-cycle-assessment.md)
- [material efficiency](/economics_sustainability/material-efficiency.md)
- [cold stamping](/plasticity/cold-stamping.md)

[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 7
[^R0440]: A data-informed review of scientific and technological developments and future trends in hot stamping (2024), p. 11
[^R0534]: Sustainability issues in sheet metal forming processes: an overview (2011), p. 3, 4, 5, 7
[^R0547]: Environmental impact assessment and comparative analysis of hot stamping and cold stamping processes: a cradle-to-gate lifecycle assessment study (2024), p. 4, 8, 9
