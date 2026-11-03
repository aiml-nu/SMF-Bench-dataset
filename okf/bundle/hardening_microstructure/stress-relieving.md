---
type: Operation
title: stress relieving
description: Stress relieving is a low-temperature heat treatment that reduces residual stress from forming and welding, with a trade-off against sensitization and precipitation risk.
tags:
- stress relieving
- residual stress
- heat treatment
- titanium
- sensitization
- annealing
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0426
  resource: /references/R0426.md
  title: Forming of Titanium and Titanium Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stress relieving is a heat treatment performed below solution annealing temperatures to reduce residual stress left by forming and welding. It is applied to cold-formed titanium to remove residual stress and restore compressive yield strength. The treatment does not dissolve precipitates and removes only part of the residual stress, and it trades stress relief against the risk of sensitization. [^R0138][^R0426]

# Key facts

### Nature of the treatment
- Stress relief is performed below solution annealing temperatures, does not dissolve precipitates, removes only part of the residual stress and takes hours rather than minutes. [^R0138]
- Stress relief is needed after cold forming to restore compressive yield strength. [^R0426]

### Temperature ranges and trade-offs
- Low temperature stress relief up to about 540 C has no sensitization risk but reduces stress by less than 40%. [^R0138]
- Intermediate treatments at 540 to 900 C remove more stress but risk carbide and intermetallic precipitation. [^R0138]
- Most HPASS form intermetallic phases in relatively short times, so only low temperature stress relief should be considered for them. [^R0138]

### Alloy-specific times and temperatures
- CP titanium is stress relieved at 480 to 595 C for 15 to 240 min. [^R0426]
- Ti-6Al-4V is stress relieved at 480 to 650 C for 60 to 240 min. [^R0426]

### Cooling
- Cooling after stress relief should be slow enough to avoid reintroducing stresses. [^R0138]

# Equations
No equations are given in the source notes.

# Practical guidance
- Consider only low temperature stress relief for HPASS because they form intermetallic phases in relatively short times. [^R0138]
- Where sensitization is possible, use a forced air cool to the bottom of the precipitation range followed by still air cooling. [^R0138]
- Select CP titanium at 480 to 595 C for 15 to 240 min, or Ti-6Al-4V at 480 to 650 C for 60 to 240 min, after cold forming. [^R0426]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [sensitization](/quality_defects/sensitization.md)
- [solution annealing](/hardening_microstructure/solution-annealing.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [hot sizing](/rate_temperature/hot-sizing.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 53, 54
[^R0426]: Forming of Titanium and Titanium Alloys (2006), p. 6
