---
type: Process
title: hot forming
description: Hot forming shapes metal at elevated temperature, above the recrystallization range for stainless steel, to improve formability and reduce springback and residual stress, at the cost of energy and tooling.
tags:
- hot forming
- stainless steel
- titanium
- nickel superalloy
- springback
- formability
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0426
  resource: /references/R0426.md
  title: Forming of Titanium and Titanium Alloys
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hot forming deforms a heated blank or stock, typically above the recrystallization temperature for austenitic stainless steel and within a defined temperature window for titanium and nickel superalloys. Heating increases ductility and lowers forming forces, residual stresses and springback. The process adds energy use, intermediate steps and tool maintenance costs.

# Key facts

### Temperature windows
- Austenitic stainless steels have an upper hot working limit of about 1175–1200°C; the lower limit depends strongly on grade and is considerably higher for highly alloyed steels, so the window shrinks with alloy content and is smallest for HPASS [^R0138]
- Standard grades such as 304 hot form at 870–1200°C; 6% Mo grades such as S31254 hot form at 980–1150°C [^R0138]
- Titanium is formed at 595 to 815 °C (1100 to 1500 F) to allow easier deformation, stress relieve the part and minimize springback [^R0426]
- Ti-6Al-4V is ordinarily hot formed at 730 °C (1350 F) [^R0426]
- Temperatures generally must be kept below 815 °C to avoid marked deterioration of mechanical properties [^R0426]
- Alpha-beta titanium alloys should not be formed above the beta transus temperature [^R0426]
- Alloy 718 is commonly formed at about 950 °C [^R0451]

### Heating and defects
- Cooler regions below the minimum forming temperature may tear or crack due to insufficient ductility, so the workpiece must be heated uniformly throughout [^R0138]
- Stainless steel scales quickly when heated, so holding time during preheating should be minimized; longer reheat times than carbon steel are needed due to lower thermal conductivity [^R0138]

### Post-forming treatment
- Hot formed stainless parts should be solution annealed and water quenched to remove sensitization, detrimental second phases and excessive residual stress [^R0138]

### Case example (alloy 718 turbine exhaust case)
- A double-curved component was crash-formed at a target temperature of 950 °C, held for 900 s with the tool closed, then air cooled [^R0451]
- In the validation test the blank was heated to 728.4 °C initially, averaged 872.6 °C during forming and holding, and reached 881.5 °C at the end of holding; stamping force was 1500 kN at 5 mm/s [^R0451]

### Disadvantages
- Hot forming has high energy consumption, more intermediate steps and extra tool maintenance, which increase product cost [^R0451]

# Practical guidance
- Heat the workpiece uniformly through its full thickness before forming, and keep it above the minimum forming temperature to avoid tearing or cracking [^R0138]
- Minimize holding time during preheating of stainless steel to limit scale formation [^R0138]
- Keep titanium below about 815 °C and below the beta transus for alpha-beta alloys [^R0426]
- Solution anneal and water quench hot formed stainless steel parts [^R0138]

# Related concepts

- [solution annealing](/hardening_microstructure/solution-annealing.md)
- [sensitization](/quality_defects/sensitization.md)
- [sigma phase](/quality_defects/sigma-phase.md)
- [residual stress](/springback_residual/residual-stress.md)
- [titanium springback](/springback_residual/titanium-springback.md)
- [alpha case](/quality_defects/alpha-case.md)
- [galling](/tribology/galling.md)
- [hot sizing](/rate_temperature/hot-sizing.md)
- [springback](/springback_residual/springback.md)
- [stress relaxation](/springback_residual/stress-relaxation.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)
- [heat transfer coefficient](/rate_temperature/heat-transfer-coefficient.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 35, 36
[^R0426]: Forming of Titanium and Titanium Alloys (2006), p. 4, 6
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 2, 8
