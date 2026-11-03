---
type: Model
title: forming limit stress diagram
description: A stress-space forming limit diagram giving limiting principal in-plane stresses at necking or fracture, offered as a more path-robust alternative to the strain-based FLD.
tags:
- forming limit
- stress based
- FLSD
- necking
- yield surface
- hardening law
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The forming limit stress diagram (FLSD) is the stress-space counterpart of the forming limit diagram (FLD). It gives the principal in-plane stresses at which localized necking or failure occurs for different stress states. It was reported to be more robust against changes of strain path than the strain-based forming limit curve [^R0034]. Because stress limits cannot be measured directly, they are derived from experimental limit strains using plasticity theory [^R0034].

# Key facts

### Definition and derivation
- The stress-based limit is expressed through the principal in-plane stress components at which localized necking occurs [^R0034].
- Stress-based forming limits cannot be measured directly; they are computed from experimental limit strains using plasticity theory, a yield criterion and a hardening law [^R0034].

### Dependence on constitutive modelling
- The shape of the FLSD depends on the yield surface shape and the hardening law used to describe local plastic deformation [^R0034].
- For DP980 steel, stress-based limits predicted by the Marciniak-Kuczynski model were strongly affected by the choice of yield function, especially in the biaxial stress state [^R0034].

### Application examples
- For AA5052-O1, an FLSD was built from GTN-model simulations of Nakazima tests and used to predict crack initiation in two-step forming and hole expansion [^R0407].
- The GTN-based FLSD predicted failure with reasonable accuracy, whereas the experimental FLD failed to predict crack initiation in the same study [^R0407].

# Practical guidance
- Select the yield function and hardening law with care, since they control the FLSD shape, particularly in the biaxial region [^R0034].

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [strain path](/formability_failure/strain-path.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [hardening law](/hardening_microstructure/hardening-law.md)
- [gurson-tvergaard-needleman damage model](/formability_failure/gurson-tvergaard-needleman-damage-model.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 1, 2, 3
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 266, 267
