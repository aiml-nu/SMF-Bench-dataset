---
type: Defect
title: hydrogen embrittlement
description: Loss of crack resistance and delayed fracture in metals, especially hardened martensitic steel, caused by diffusible hydrogen that accumulates at highly stressed crack tips.
tags:
- hydrogen embrittlement
- delayed fracture
- martensitic steel
- hot stamping
- hydrogen trapping
- microalloying
sources:
- id: R0018
  resource: /references/R0018.md
  title: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0440
  resource: /references/R0440.md
  title: A data-informed review of scientific and technological developments and future trends in hot stamping
- id: R0516
  resource: /references/R0516.md
  title: Review of Shearing Processes of High Strength Steel Sheets
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hydrogen embrittlement is the loss of crack resistance and ductility in metals caused by dissolved or absorbed hydrogen. The hydrogen diffuses and accumulates at crack tips under high local stress, and can lead to delayed fracture of hardened steel. Hot-stamped martensitic steel is highly susceptible.[^R0440][^R0018][^R0437][^R0516]

# Key facts

### Susceptibility and trapping
- Hot-stamped steels are more susceptible because tetragonal martensite with high dislocation density traps more hydrogen atoms.[^R0440]
- Hydrogen accumulates at crack tips because of locally large stresses, as shown by phase-field damage simulations coupled with stress-assisted hydrogen diffusion.[^R0018]

### Sources and failure onset
- Hydrogen can enter during austenitising, production, painting or in-service corrosion, and can cause delayed fracture once a small critical concentration is exceeded.[^R0440]
- In hydrogen-induced delayed fracture, steel fractures without plastic deformation as hydrogen diffuses over time.[^R0516]

### Effects on strength and fracture
- Increasing hydrogen content significantly decreases the mechanical response of a notched plate because hydrogen lowers crack resistance.[^R0018]
- A hydrogen concentration of about 7 wppm can reduce the tensile strength of hot stamping steels by up to 75%.[^R0437]

### Mitigation by microalloying
- Microalloying with Nb, Ti, V, Mo or Ta mitigates embrittlement by refining austenite grain size and trapping hydrogen.[^R0440]
- Adding 0.05 wt.% Nb raises the critical fracture stress more than double; additions above 0.08 wt.% give no further gain, attributed to hydrogen trapping and grain refinement.[^R0437]

# Practical guidance
- Control hydrogen ingress during austenitising, production, painting and in-service corrosion, since a small critical concentration can trigger delayed fracture.[^R0440]
- Consider microalloying with Nb, Ti, V, Mo or Ta to refine grain size and trap hydrogen; for Nb, about 0.05 wt.% gave a large gain and additions above 0.08 wt.% gave no further benefit.[^R0440][^R0437]

# Related concepts

- [phase-field method](/process_design_simulation/phase-field-method.md)
- [martensitic transformation](/hardening_microstructure/martensitic-transformation.md)
- [22MnB5 steel](/hardening_microstructure/22mnb5-steel.md)
- [boron steel](/hardening_microstructure/boron-steel.md)
- [martensite](/hardening_microstructure/martensite.md)
- [delayed fracture](/quality_defects/delayed-fracture.md)

[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 9
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 6
[^R0440]: A data-informed review of scientific and technological developments and future trends in hot stamping (2024), p. 7, 8
[^R0516]: Review of Shearing Processes of High Strength Steel Sheets (2020), p. 9
