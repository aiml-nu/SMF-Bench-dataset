---
type: Phenomenon
title: cyclic strain hardening
description: Hardening behaviour of sheet under reversing tension and compression strain, as occurs in drawbeads, which differs from monotonic tensile hardening and is not captured by isotropic hardening models.
tags:
- cyclic hardening
- drawbead
- isotropic hardening
- bauschinger
- sheet forming
- springback
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Cyclic strain hardening describes how sheet metal hardens when it is strained in reversing tension and compression, as happens when the sheet bends over and back through a drawbead. It differs from the hardening seen in a unidirectional tensile test. Isotropic hardening models do not capture it and therefore overpredict drawbead forces.

# Key facts

### Loading path
- Drawbead deformation is cyclic, running from tension to compression, so hardening from a unidirectional tensile test does not directly apply [^R0456]

### Model accuracy
- Isotropic hardening overpredicted the drawing load by about 16% for rimmed steel, about 20% for A-K steel and about 30% for 2036-T4 aluminum compared with measured quasi-static forces [^R0456][^R0455]
- The same overprediction was reported in the companion study as about 16% (rimmed steel), about 20% (A-K steel) and about 30% (aluminum) relative to measurements [^R0455]

### Strain evidence
- Accumulated strain in 1.0 mm A-K steel drawbeads (46% and 53% on the two surfaces) exceeded the typical tensile strain-to-fracture of about 40%, showing that cyclic hardening differs from monotonic hardening [^R0456]
- Total accumulated strain in drawbead bending (about 46-53%) exceeded the tensile fracture strain of A-K steel (about 40%), yet residual tensile elongation after drawing was only about 15%, implying cyclic hardening differs from monotonic hardening [^R0455]

### Testing requirements
- Cyclic stress-strain curves at drawbead strain amplitudes are needed but difficult to measure because the sheet buckles under compression [^R0456]

# Practical guidance
- Deformation modelling of drawbeads must include cyclic strain hardening rather than isotropic hardening alone [^R0456]
- Obtain cyclic stress-strain curves at drawbead strain amplitudes for modelling, recognising that compression testing is hampered by sheet buckling [^R0456]

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [drawbead force](/tooling_equipment/drawbead-force.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 190, 191
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 193, 194, 195, 212
