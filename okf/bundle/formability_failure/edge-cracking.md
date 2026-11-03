---
type: Defect
title: edge cracking
description: Edge cracking is crack nucleation and growth from edge irregularities, burrs, notches or sheared, punched and trimmed regions in high-strength steel parts during forming, bending or crash.
tags:
- edge cracking
- sheared edge
- burr
- high strength steel
- damage parameter
- formability
sources:
- id: R0056
  resource: /references/R0056.md
  title: Fracture mechanics based modelling of failure in advanced high strength steels
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Edge cracking refers to cracks that nucleate and grow from edge irregularities, notches, and punched or trimmed regions in high-strength steel parts during forming or crash testing [^R0056][^R0056]. It occurs at sheared edges and at die edges during compression, where a damage parameter driven by tensile stress in the outer surface layers predicts it [^R0317]. Cracking at sheared edges is strongly aggravated by burrs and elongated inclusions [^R0327][^R0490].

# Key facts

### Occurrence
- Unexpected cracks may appear in AHSS components with strength above 800 MPa during forming or crash testing [^R0056].
- Cracks nucleate and propagate from edge irregularities, typically in notched areas around punched and trimmed regions [^R0056].

### Die edge cracking
- The damage parameter is highest in the most intense shear band under the die edge, where cracks developed in the test specimens [^R0317].
- The outer surface layers are in tension, so the damage parameter is high there, while compressive stress builds up toward the interior [^R0317].

### Sheared edge mechanisms
- The sheared edge contains microbreaks that act as crack initiation sites, and the edge is work hardened with lower formability than the parent metal [^R0490].
- Edge cracking susceptibility rises when shearing leaves a burr, and it is worse in high-strength steels with elongated inclusions [^R0327].

# Practical guidance
- Cutting to length after roll forming avoids edge cracking; cracking is more likely when brake forming thicker metals with rough sheared edges [^R0490].
- Sharp, aligned tools eliminate edge cracking caused by burrs [^R0327].

# Related concepts

- [fracture toughness](/formability_failure/fracture-toughness.md)
- [advanced high strength steel](/hardening_microstructure/advanced-high-strength-steel.md)
- [stretch flangeability](/formability_failure/stretch-flangeability.md)
- [plane strain compression test](/testing_characterisation/plane-strain-compression-test.md)
- [burr](/quality_defects/burr.md)
- [hole expansion test](/testing_characterisation/hole-expansion-test.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [work hardening](/hardening_microstructure/work-hardening.md)

[^R0056]: Fracture mechanics based modelling of failure in advanced high strength steels (2017), p. 2
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 60
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 30
[^R0490]: Roll Forming Handbook (2005), p. 173
