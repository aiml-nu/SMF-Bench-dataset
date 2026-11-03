---
type: Process
title: vacuum forming
description: Vacuum forming presses a sheet onto a negative mould using vacuum or atmospheric pressure, producing a uniform load without a punch contact region.
tags:
- vacuum forming
- sheet metal forming
- titanium alloy
- die forming
- uniform pressure
- wrinkling
sources:
- id: R0388
  resource: /references/R0388.md
  title: Analytical model for the prediction of wrinkling of rear pressure bulkheads
- id: R0426
  resource: /references/R0426.md
  title: Forming of Titanium and Titanium Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Vacuum forming presses a sheet onto a negative mould by vacuum, so the sheet is loaded by an approximately uniform pressure with no punch contact region. For large titanium alloy panels, the blank is heated on a die, the space between blank and die is evacuated, and atmospheric pressure forms the blank. [^R0388][^R0426]

# Key facts

### Load and deflection
- Under vacuum forming the pressure over the surface is constant and there is no contact region like a punch, so the plate deflects under uniform load. [^R0388]
- Without a punch mechanically blocking wrinkle formation, wrinkling starts earlier than with a spherical punch. [^R0388]

### Application to titanium panels
- Large aircraft panels up to about 18 m (60 ft) long are sometimes vacuum formed from titanium alloy sheet. [^R0426]
- Limitation: the method cannot bend the work to sharp radii. [^R0426]

### Set-up
- The blank is laid on a heated concrete, ceramic or metal die, with a larger flexible diaphragm sealing its edges. [^R0426]
- Insulation between part and diaphragm holds heat and protects the diaphragm. [^R0426]
- Atmospheric pressure forms the blank after air is pumped out from between blank and die. [^R0426]

### Die material
- Ceramic dies are preferred over concrete because they have a very low coefficient of expansion and do not flake under temperature gradients. [^R0426]
- Concrete must be properly cured to remove water before heating. [^R0426]

### Stopping the process
- Vacuum forming can be stopped only when the sheet fully covers the negative mould, or when the sheet edges lose contact with the mould and air flows in. [^R0388]

# Practical guidance
- Use ceramic dies in preference to concrete dies, and cure concrete fully to remove water before heating. [^R0426]
- Insulate between part and diaphragm to hold heat and protect the diaphragm. [^R0426]
- Do not expect sharp radii from this method. [^R0426]

# Related concepts

- [creep age forming](/hardening_microstructure/creep-age-forming.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [snapthrough](/formability_failure/snapthrough.md)
- [creep forming](/hardening_microstructure/creep-forming.md)
- [superplastic forming](/process_design_simulation/superplastic-forming.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0388]: Analytical model for the prediction of wrinkling of rear pressure bulkheads (2014), p. 30, 36, 38
[^R0426]: Forming of Titanium and Titanium Alloys (2006), p. 12
