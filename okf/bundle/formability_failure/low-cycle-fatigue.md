---
type: Phenomenon
title: low cycle fatigue
description: Low cycle fatigue is material degradation and failure under large plastic strain cycles occurring over relatively few cycles, often below about 10 000.
tags:
- fatigue
- low cycle fatigue
- plastic strain
- ratcheting
- residual stress
- magnesium alloy
aliases:
- low-cycle fatigue
sources:
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Low cycle fatigue is the degradation and failure of a material under cyclic loading with large plastic strains, occurring at relatively few cycles. It is driven by cyclic plastic strain and can be accelerated by strain ratcheting. Its behaviour is studied with finite element simulation coupled with the Chaboche model [^R0099][^R0301].

# Key facts

### Scope and control
- Low cycle fatigue involves fewer than about 10 000 cycles and occurs at stresses above yield [^R0311].
- It is controlled by imposed total strain [^R0311].
- Residual stress often has little effect on low cycle fatigue life [^R0311].
- Deep rolled 304 stainless steel lost about 70% of its compressive residual stress after half its low cycle fatigue life [^R0311].

### Mechanisms
- Strain ratcheting may lead to crack initiation and failure at a relatively low number of cycles [^R0301].
- Accurate prediction of ratcheting is needed to avoid low cycle fatigue failure [^R0301].
- Deformation mechanisms and degradation processes are modelled using the local stress-strain evolution [^R0099].

### Magnesium alloys
- Pre-strained AZ31 at 10% showed cyclic strain softening in the first 50 cycles, whereas undeformed samples cyclically hardened [^R0100].
- Differences between pre-strain levels largely disappeared after 100 cycles [^R0100].

# Equations
- Coffin-Manson relation: the local maximum equivalent plastic strain values can be used in low cycle fatigue life calculations such as this relation [^R0301]. The symbols are not defined in the notes.

# Practical guidance
- Accurately predict strain ratcheting to avoid low cycle fatigue failure [^R0301].
- Use local maximum equivalent plastic strain values in low cycle fatigue life calculations [^R0301].

# Related concepts

- [chaboche model](/hardening_microstructure/chaboche-model.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [pre-straining](/hardening_microstructure/pre-straining.md)
- [twinning](/hardening_microstructure/twinning.md)
- [cyclic loading](/hardening_microstructure/cyclic-loading.md)
- [strain ratcheting](/hardening_microstructure/strain-ratcheting.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [high cycle fatigue](/formability_failure/high-cycle-fatigue.md)
- [residual stress](/springback_residual/residual-stress.md)

[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 61
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 1, 13
[^R0311]: Residual stress and its role in failure (2007), p. 38
