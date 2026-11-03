---
type: Equation
title: piercing tonnage rule of thumb
description: An old empirical rule for estimating hole-piercing tonnage from punch diameter and thickness, which is unreliable for AHSS.
tags:
- piercing
- tonnage
- rule of thumb
- AHSS
- shear strength
- press sizing
sources:
- id: R0483
  resource: /references/R0483.md
  title: Press Tonnage Predictions (AHSS Application Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The piercing tonnage rule of thumb is an older empirical estimate of hole-piercing force computed from punch diameter and material thickness. It assumes shear strength is a fixed fraction of tensile strength and that the full thickness is sheared. It ignores the fraction of cut edge actually sheared and grade-specific shear strength, so it is unreliable for advanced high-strength steel (AHSS). [^R0483]

# Key facts

### Historical use and over-prediction
- Historically, rules of thumb over-predicted tonnage. [^R0483]
- With low-strength steels, press size was usually limited by part size rather than tonnage. [^R0483]

### Assumptions
- The rule assumes shear strength is 60% of tensile strength. [^R0483]
- The rule assumes the full material thickness is sheared. [^R0483]

### Actual shearing in trim
- In a typical steel trim, only 20% to 50% of the thickness is trimmed; the remainder is fracture. [^R0483]
- The press therefore only needs to supply load for the trimmed portion. [^R0483]

### Material dependence
- Shear strength should be measured for each steel grade, because AHSS microstructure changes shear strength relative to tensile strength. [^R0483]

### Sensitivity to inputs
- Example: piercing a 1-inch hole in 1.5 mm mild steel gives 0.9 to 4.8 tons depending on assumptions, showing how input errors widen the estimate. [^R0483]

# Equations
- $T_{pierce} = d \cdot t \cdot 80$ gives the rule-of-thumb hole-piercing tonnage in tons, where $d$ is the punch diameter in inches and $t$ is the material thickness in inches. It is derived from $0.6 \times T \times \pi$ with mild steel tensile strength $T$ of about 43.5 ksi. [^R0483]

# Practical guidance
- Measure shear strength for each steel grade rather than relying on the tensile-based rule of thumb, especially for AHSS. [^R0483]

# Related concepts

- [trim tonnage](/process_design_simulation/trim-tonnage.md)
- [shear strength](/plasticity/shear-strength.md)
- [tensile strength](/plasticity/tensile-strength.md)
- [AHSS](/hardening_microstructure/ahss.md)

[^R0483]: Press Tonnage Predictions (AHSS Application Guidelines) (2021), p. 2, 3
