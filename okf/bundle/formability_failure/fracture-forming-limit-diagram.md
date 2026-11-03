---
type: Model
title: fracture forming limit diagram
description: A forming limit diagram built from major and minor strains at the onset of through-thickness fracture rather than at localized necking; needed when sheets split without prior necking.
tags: []
sources:
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A forming limit diagram built from major and minor strains at the onset of through-thickness fracture rather than at localized necking; needed when sheets split without prior necking.

# Key facts

- For IN718 sheet, most specimens failed by through-thickness shear fracture without visible localized necking, so a fracture forming limit diagram (FFLD) was needed in addition to the necking-based FLD.[^R0446]
- Fracture was found to propagate in plane strain, so the minor strain at fracture equals the minor strain at the last safe state in the measured data.[^R0446]
- Fracture forming limit strains of IN718 decreased continuously from tension-compression to tension-tension strain paths after bending correction.[^R0446]
- Bending correction lowered the FFLD major strain in plane strain by about 3.4% in the reference's study.[^R0446]

# Equations

- $e_1^f + e_2^f + e_3^f = 0$ — Volume constancy during plastic deformation; the true fracture major strain is obtained from the thickness strain and minor strain.[^R0446]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [bending correction](/formability_failure/bending-correction.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [limiting dome height test](/testing_characterisation/limiting-dome-height-test.md)

[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 10, 11, 12, 16
