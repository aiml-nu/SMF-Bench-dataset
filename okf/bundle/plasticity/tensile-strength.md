---
type: Property
title: tensile strength
description: Tensile strength is the maximum engineering stress a material sustains in a tensile test, used with yield strength to characterise sheet materials and select forming operations.
tags:
- tensile strength
- material properties
- tensile test
- ultimate tensile strength
- sheet metal
- forming
sources:
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0483
  resource: /references/R0483.md
  title: Press Tonnage Predictions (AHSS Application Guidelines)
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tensile strength is the maximum engineering stress a material reaches in a tensile test, computed from the maximum load divided by the original cross-sectional area. It is the highest stress the test piece carries before breaking and is used together with yield strength to characterise sheet materials. It is a strength of the material under tension, distinct from compressive strength in brittle and anisotropic materials.[^R0327][^R0490][^R0504][^R0061]

# Key facts

### Definition and measurement
- Tensile strength is measured in psi and equals the load in pounds needed to pull the material apart divided by its cross-sectional area in square inches.[^R0192]
- Tensile strength (ultimate tensile strength) is the maximum on the engineering stress-strain curve and reflects defects and harmful inclusions, so flaws and inclusions reduce it.[^R0327]
- Rm is the stress corresponding to the maximum force; for materials with discontinuous yielding it is defined after the start of work-hardening.[^R0504]
- Necking begins after uniform elongation, the cross-section reduces locally, and the specimen then breaks; lower-strength high-elongation materials show different stress-strain curves than higher-strength less ductile ones.[^R0490]
- Tension strength of a member is based on gross area, but bearing and tension calculations must use net area after holes are removed.[^R0192]

### Typical values
- Tensile strength was 316.6 MPa for DX54D at 0.8 mm, 303.1 MPa for DX54D at 2.0 mm, 872.4 MPa for DP800 and 261.1 MPa for AA6016.[^R0052]
- Mild steel tensile strength ranges from about 280 to 380 MPa, while DP and third generation steels reach up to 1180 MPa and new 1500 MPa grades are emerging.[^R0483]

### Relation to other properties and forming behaviour
- For steels without yield point elongation, the ratio of ultimate tensile strength to yield strength is related to the n value.[^R0327]
- Tensile strength of the material is important in determining which forming operations are appropriate.[^R0152]
- Angular change increases approximately linearly with tensile strength.[^R0452]
- Sidewall curl increases with tensile strength; comparing grades at equal yield strength, AHSS shows more springback than HSLA.[^R0452]
- Tonnage rules of thumb using tensile strength tend to over-predict drawing load because they assume the material is stretched to the point of splitting.[^R0483]
- Christensen, Tsai-Hill and Tsai-Wu use separate tensile and compressive strengths so that tension and compression are treated differently.[^R0061]

# Equations
- $\sigma_t = \frac{F}{A}$, where $\sigma_t$ is tensile strength (psi), $F$ is the pulling load (lb), and $A$ is the cross-sectional area (in²).[^R0192]

# Practical guidance
- Use tensile strength together with yield strength when selecting sheet materials and forming operations.[^R0152][^R0327]
- Be aware that tonnage rules based on tensile strength tend to over-predict drawing load, and that the error grows with strength because AHSS grades reach 1180 MPa or more compared with about 280 to 380 MPa for mild steel.[^R0483]

# Related concepts

- [yield strength](/plasticity/yield-strength.md)
- [shear strength](/plasticity/shear-strength.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [compressive strength](/plasticity/compressive-strength.md)
- [christensen criterion](/formability_failure/christensen-criterion.md)
- [tsai-hill criterion](/formability_failure/tsai-hill-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)
- [net area](/plasticity/net-area.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [angular change](/springback_residual/angular-change.md)
- [sidewall curl](/springback_residual/sidewall-curl.md)
- [AHSS](/hardening_microstructure/ahss.md)

[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 3
[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 8, 9
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 43
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 2, 3
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 40
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 5, 6
[^R0483]: Press Tonnage Predictions (AHSS Application Guidelines) (2021), p. 3
[^R0490]: Roll Forming Handbook (2005), p. 168
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 5, 6
