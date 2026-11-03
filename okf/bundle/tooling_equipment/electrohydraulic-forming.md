---
type: Process
title: electrohydraulic forming
description: Electrohydraulic forming (EHF) is a high-rate sheet and tube forming process in which capacitor-stored electrical energy discharged between electrodes in water produces a shock wave that drives the blank into a die.
tags:
- electrohydraulic forming
- high-rate forming
- shock wave
- capacitor bank
- sheet metal
- dual phase steel
aliases:
- electro-hydraulic forming
sources:
- id: R0139
  resource: /references/R0139.md
  title: 'Chapter 17: Cold Forming Metal Sheet (Modern Metalworking)'
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0362
  resource: /references/R0362.md
  title: First Results of SRF Cavity Fabrication by Electro-Hydraulic Forming at CERN
- id: R0420
  resource: /references/R0420.md
  title: 'Hyperplasticity: Increased forming limits at high workpiece velocity'
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
- id: R0433
  resource: /references/R0433.md
  title: Experimental characterization of sheet metal deformation during electro-hydraulic forming
- id: R0498
  resource: /references/R0498.md
  title: Application of Electrohydraulic Forming for low volume and prototype parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Electrohydraulic forming (EHF) stores electrical energy in a capacitor bank and discharges it across a gap between electrodes, or an exploding bridge wire, in water. The discharge forms a plasma channel and vaporises liquid, launching a shock wave that forces the blank into a die at high speed [^R0358][^R0362][^R0139]. It is a hybrid between explosive and electromagnetic forming, operating at lower energies than explosive forming [^R0428].

# Key facts

### Process mechanism
- A high voltage discharge creates a high pressure, high temperature plasma channel between electrode tips; the expanding plasma launches a shock wave in the liquid that forms the blank into the die [^R0358].
- Joule heating causes rapid bubble expansion that generates the shock wave deforming the workpiece against the die [^R0362].
- The shock wave is produced by an intense electrical current vaporizing a small volume of liquid in a spark gap, using capacitor bank equipment similar to electromagnetic forming, and resembles that of an explosive point or line charge [^R0428].
- In the PNNL setup the discharge vaporizes a copper bridge wire in water, producing a pressure pulse that deforms the sheet [^R0433].
- Discharging through the water itself, without a bridge wire, is more likely in industry because placing a new wire for each part is not cost-effective, though the bridge wire increases pressure by improving energy conversion efficiency [^R0433].
- About two thirds of the forming effect comes from reflected waves, so chamber (mould) geometry strongly influences process efficiency [^R0362].
- A fuse or initiating wire between the electrodes may affect the deformation [^R0422].

### Energy and equipment
- Discharge energy is released in tens of microseconds from capacitors charged to typically 2 kV to 50 kV, controlled by a programmable logic controller [^R0362].
- Stored energy is typically between 5 and 50 kJ, and most of it is discharged in less than 100 microseconds [^R0420].
- Typical capacitor banks range up to about 40 kJ, and commercial EHF machines have energy values from about 15 to 150 kJ [^R0422].
- The process is limited by the energy available from capacitor banks; physical bank size is the practical limit, so it is typically used for small and medium sized thin gauge tubes and sheets [^R0422].
- Only about 1% of discharge energy is used to accelerate the workpiece, with the rest lost to heat and other losses [^R0420].
- The die volume is evacuated with a mechanical vacuum pump before discharge [^R0420].
- Test charge voltages of 5000, 6500 and 7500 V corresponded to about 9.4, 15.8 and 21.1 kJ stored energy [^R0433].

### Speed and temperature
- EHF impact velocities are commonly 50 m/s to 200 m/s, much higher than conventional high velocity stamping (below 20 m/s) [^R0362].
- Forming is completed in less than a millisecond and is performed at room temperature [^R0362][^R0362].
- Free-forming conditions have moderate strain rates, while die-forming conditions have much higher strain rates with significant through-thickness compressive and shear stresses [^R0358].
- Warm EHF of 1000-series aluminium gave a 23.6% increase in failure strain compared with room temperature EHF, with an air gap preventing blank cooling by water [^R0358].

### Formability
- Plane strain formability of dual-phase steel under EHF conditions is reported 63% to 190% higher than in the quasi-static limiting dome height test [^R0358].
- High-velocity impact suppresses void nucleation and growth in dual-phase steel, delaying fracture [^R0358].
- EHF produces a shock wave that can achieve plane-strain extensions over 100% in aluminum [^R0428].
- EHF can form dual phase steel panels when the strain required to fill the shape exceeds the material's conventional formability limit [^R0498].

### Material and tooling
- EHF needs only one-sided dies, which reduces capital investment and manufacturing cost for low-volume aerospace parts of roughly 300–400 mm or less [^R0358].
- EHF removes the matching die needed in conventional forming, replacing it with an impulse force, which lowers tooling cost [^R0433].
- EHF can be applied to both high-conductivity (e.g. Al) and low-conductivity (e.g. steel, Mg) sheets, unlike electromagnetic forming [^R0433].
- EHF needs no specific grain structure or electrical conductivity of the blank, unlike superplastic forming and electromagnetic forming [^R0498].
- EHF requires roughly 30 times less clamping force than quasistatic hydroforming and has much better capability to form sharp corners [^R0498].
- A single sequence of discharges can fill complex shapes and calibrate springback without opening the chamber or removing water from the tool [^R0358].
- Pressure distribution can be tailored by sequential discharges from several electrode pairs [^R0498].
- In a 400 mm aluminium EN AW-6061 oil deflector example, EHF replaced a 7-step conventional process with 2 thermal treatments by a single operation on a blank in T4 temper, with no heat treatment [^R0362].

### Comparison with other processes
- EHF is better controlled than explosive forming and more suited to factory conditions, but it is harder to access the same forming energy quantities as explosive forming [^R0428].
- EHF operates similarly to explosive forming but is limited to lower energies [^R0428].

# Equations
- No equations are given in the source notes.

# Practical guidance
- Use chamber (mould) geometry deliberately, since reflected waves supply about two thirds of the forming effect [^R0362].
- Consider a bridge wire to improve energy conversion efficiency and raise pressure, although discharge through water alone is more economical in industry [^R0433].
- Account for the effect of any fuse or initiating wire between the electrodes on the deformation [^R0422].

# Related concepts

- [explosive forming](/process_design_simulation/explosive-forming.md)
- [high strain rate forming](/rate_temperature/high-strain-rate-forming.md)
- [formability](/formability_failure/formability.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [springback](/springback_residual/springback.md)
- [electromagnetic forming](/tooling_equipment/electromagnetic-forming.md)
- [capacitor bank](/tooling_equipment/capacitor-bank.md)
- [high energy rate forming](/rate_temperature/high-energy-rate-forming.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [warm forming](/rate_temperature/warm-forming.md)
- [hyperplasticity](/formability_failure/hyperplasticity.md)
- [workpiece velocity](/rate_temperature/workpiece-velocity.md)

[^R0139]: Chapter 17: Cold Forming Metal Sheet (Modern Metalworking) (), p. 13
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 26, 27
[^R0362]: First Results of SRF Cavity Fabrication by Electro-Hydraulic Forming at CERN (2015), p. 2, 3, 5
[^R0420]: Hyperplasticity: Increased forming limits at high workpiece velocity (1994), p. 1, 5
[^R0422]: Applications and capabilities of explosive forming (2002), p. 5
[^R0428]: High-Velocity Metal Forming (2006), p. 2, 3, 9, 10
[^R0433]: Experimental characterization of sheet metal deformation during electro-hydraulic forming (2011), p. 1, 2, 4, 9, 10
[^R0498]: Application of Electrohydraulic Forming for low volume and prototype parts (2018), p. 1, 3, 4, 5
