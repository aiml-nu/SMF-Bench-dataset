---
type: Phenomenon
title: work hardening
description: Increase of flow stress and hardness of metal with plastic strain, caused by dislocation accumulation and interaction, which reduces ductility and makes further forming harder.
tags:
- strain hardening
- flow stress
- dislocations
- springback
- forming
- work hardening exponent
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0164
  resource: /references/R0164.md
  title: 'Eastwood English Wheel Assembly Instructions (Part #28116EW)'
- id: R0170
  resource: /references/R0170.md
  title: 'Elite Large Frame English Wheel Assembly and Operating Instructions (Item #64646)'
- id: R0174
  resource: /references/R0174.md
  title: 'Automotive Bodywork: How to Form, Fit and Smooth Sheetmetal'
- id: R0175
  resource: /references/R0175.md
  title: 'Automotive Welding: Sheetmetal Guide'
- id: R0177
  resource: /references/R0177.md
  title: 'Bead rolling: Tips and Tricks'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0214
  resource: /references/R0214.md
  title: Metal Shaping Fundamentals
- id: R0257
  resource: /references/R0257.md
  title: Metal shrinker/stretcher (forum thread)
- id: R0261
  resource: /references/R0261.md
  title: 'Elite Mini English Wheel Instructions (Item #54830)'
- id: R0284
  resource: /references/R0284.md
  title: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
- id: R0335
  resource: /references/R0335.md
  title: Condition for transition to an unstable state (necking) of a specimen in tension
- id: R0348
  resource: /references/R0348.md
  title: Residual Stresses and the Bauschinger Effect
- id: R0367
  resource: /references/R0367.md
  title: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577)
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Work hardening is the increase in flow stress, strength and hardness of a metal caused by plastic deformation, mainly through dislocation accumulation and interaction. It is also called strain hardening or cold working. The effect typically reduces ductility and makes further forming, drilling or machining harder, and it can be removed by annealing. [^R0212][^R0011][^R0490]

# Key facts

### Mechanism and effect on properties
- Work hardening is defined as an increase in a material's strength and hardness resulting from deformation. [^R0212]
- Cold work reduces ductility by increasing dislocation density. [^R0138]
- During cold working, yield and tensile strength increase because of accumulated plastic strain, while ductility decreases. [^R0317]
- Dislocation interactions among BCC slip systems increase the energy needed for dislocation activation per increment, producing strain hardening. [^R0003]
- Repeated cold deformation reduces elongation until the metal cannot take more cold work and cracks; cold reduction in rolling is limited by this effect. [^R0490]
- Work hardening can be removed by annealing, which recrystallizes the deformed grains and restores softness and ductility. [^R0490]
- Strength from cold work is retained at moderate temperatures but lost during annealing or welding at high temperatures. [^R0138]
- The degree of work hardening depends on deformation temperature: it is higher at high temperature and lower at lower temperature. [^R0212]
- Work hardening causes the next yield point in tension to occur at a higher stress than the previous one. [^R0348]
- Work hardening continues in the neck, so true stress keeps rising until fracture. [^R0335]
- A material is strain hardening when the slope of the true stress-strain curve increases and strain softening when it decreases. [^R0367]
- Maraging steels of 18 and 12 percent nickel exhibit strain softening, while austenitic stainless steels exhibit strain hardening. [^R0367]
- Precipitation hardenable aluminium alloys show almost identical hardness after static or dynamic straining, indicating hardness is insensitive to strain rate when dislocation substructure contributes little. [^R0422]

### Strain path and strain rate
- The rate depends on strain path: work hardening is rapid in equal biaxial stretching and gradual in drawing, because effective strain grows faster per unit major strain in biaxial stretching. [^R0132]
- After aging with a strain path change, the initial work hardening rate increases and drops faster than in unaged material. [^R0284]
- High work hardening rate aids stretching but increases springback and limits drawing and spinning. [^R0348][^R0452]

### Alloy-specific behaviour
- Austenitic stainless steels have a high work hardening rate, so cold work significantly raises their strength and can exceed available forming machine power. [^R0138]
- Standard grades with low austenite stability (e.g. 301) and nitrogen-alloyed grades have higher yield strength and work hardening rates, giving larger springback. [^R0138]
- Nickel reduces the work hardening rate, so higher nickel is used in alloys for deep drawing, spin forming and cold heading. [^R0138]
- Compositions balanced to promote deformation induced martensite increase work hardening and augment stretching. [^R0138]
- High nitrogen steels combine high initial strength with strong room temperature work hardening. [^R0439]
- Dual-phase steel shows a higher work hardening rate than expected from martensite strength alone, because constrained elastic interaction between martensite and ferrite raises flow stress. [^R0003]
- In medium Mn steel, work hardening rate is highly dependent on matrix: an as-quenched martensite matrix gives a sustained high rate, while tempered martensite gives a much lower rate. [^R0137]
- The good formability of Al-Mg alloys is attributed to a high work hardening rate maintained to high forming strains. [^R0413]
- Work hardening index is larger in AA5182 than AA5754 because of higher Mg, and AA5182 shows a weaker grain size dependence. [^R0413]
- Low carbon mild steel with 35,000 psi yield and over 30% elongation springs back 1 to 2 degrees after a 90 degree bend, while a zirconium alloy of the same strength work hardens faster and springs back about 25 degrees. [^R0490]
- Work hardening of hot stamping steel decreases as temperature rises, levelling off near 850 degrees C where annealing removes nearly all hardening. [^R0439]
- Work hardening of the draw-bent side wall is smaller in NSSC 2120 than in SUS304, as shown by smaller hardness increase after draw-bending. [^R0401]
- Mild steel free formed explosively to 10 and 40 percent thickness reduction was 8 and 4 percent lower in hardness than hydraulically formed equivalents. [^R0422]

### Forming and machining consequences
- Austenitic stainless steels harden rapidly during deformation, which drives the need for positive feeds, sharp tools and rigid high-power machines. [^R0138][^R0328]
- Intermediate annealing may be needed to soften the steel enough for further forming. [^R0138]
- Austenitic stainless steels require the cutting tool or saw to cut beneath the previously hardened layer to avoid smearing and rapid wear. [^R0138]
- A dull edge produces a thicker work hardened layer; cutting speed should be well below the rigidity and vibration limit. [^R0138]
- Climb milling minimizes work hardening compared with conventional milling. [^R0328]
- Stainless steel needs fluids with extreme pressure additives to minimize work hardening and tool wear. [^R0328]
- Excessive hammering and dull drill bits rubbing rather than cutting cause work hardening, which makes further forming or drilling difficult. [^R0192]
- A rivet driven too slowly or with too light a gun can work harden before the head is fully formed. [^R0192]
- Driving a rivet while flush or too deep work hardens the surrounding skin. [^R0192]
- Work hardening makes damaged sheet stiffer, so welding worked panels is not ideal. [^R0175]
- If work hardening becomes severe, metal may fracture rather than yield to hammering, and must be annealed to restore workability. [^R0174]
- Repeatedly passing over the same point during wheeling work hardens the metal, so the wheel should keep moving across the panel. [^R0170][^R0261]
- Excess anvil or jackscrew pressure quickly creases and hardens the metal. [^R0170][^R0261][^R0164]
- Overworking sheet metal by repeated shrinking or stretching work hardens it and can cause cracks. [^R0257]
- In multi-pass neck-spinning, work hardening reduces ductility and can cause axial cracks. [^R0496]
- During coining, the hammered area of the bead hardens into a firmer edge. [^R0177]

### Modelling
- Work hardening must be described accurately, and several laws have been proposed for sheet materials, for FEA of sheet forming. [^R0047]
- Work hardening rate is computed from true stress-true strain data smoothed with a cubic B-spline. [^R0284]
- The work hardening index equals ultimate tensile strength minus yield strength. [^R0413]
- Repeated plastic straining in one direction raises the yield point via residual stresses, but according to the thesis this alone is insufficient to explain work hardening. [^R0348]
- Work per unit volume is used as the parameter identifying each yield locus. [^R0286]
- For AK steel, the static work hardening exponent n was 0.22. [^R0456]
- In inviscid elastic-plastic plane strain stretching, loss of uniqueness occurs at strain equal to the work hardening exponent n, where the load is a maximum. [^R0456]
- The strength of deformed metal depends on both as-received yield strength and work hardening capacity; both determine the springback difference between conventional HSLA and AHSS. [^R0452]

# Equations
- Ludwig hardening law: $\sigma = \sigma_T + b\varepsilon^m$ [^R0335][^R0335], where $\sigma$ is flow stress, $\sigma_T$ is yield stress, $b$ and $m$ are material constants, and $\varepsilon$ is plastic strain. [^R0335]
- Power law: $\sigma = K\varepsilon^n$ [^R0413], where $\sigma$ is true stress, $K$ is the strength coefficient, $\varepsilon$ is true strain and $n$ is the work hardening exponent; it applies beyond the Luders region. [^R0413]
- Static hardening law: $\bar{\sigma} = K(\bar{\epsilon}_0 + \bar{\epsilon})^n$ [^R0456], where $K$ is the strength coefficient, $\bar{\epsilon}_0$ is a pre-strain offset and $n$ is the work hardening exponent. [^R0456]
- Work hardening index: $WHI = UTS - YS$ [^R0413], where UTS and YS are ultimate tensile and yield strength in MPa. [^R0413]

# Practical guidance
- Keep the wheel moving across the panel in a sweeping or tightly spaced pattern rather than repeatedly passing over one point. [^R0170][^R0261]
- Avoid excessive pressure during forming, since it hardens the metal and creates unnecessary effort. [^R0164][^R0170]
- Use climb milling, extreme pressure fluids and sharp tools with positive feeds when machining austenitic stainless steel. [^R0328][^R0138]
- Keep the rivet high before driving and drive it at adequate speed and gun power. [^R0192]
- Anneal the metal when work hardening becomes severe to restore workability. [^R0174][^R0490]

# Related concepts

- [springback](/springback_residual/springback.md)
- [flow stress](/plasticity/flow-stress.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [intermediate annealing](/hardening_microstructure/intermediate-annealing.md)
- [english wheel](/tooling_equipment/english-wheel.md)
- [annealing](/hardening_microstructure/annealing.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [true stress](/plasticity/true-stress.md)
- [necking](/formability_failure/necking.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [yield strength](/plasticity/yield-strength.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 103, 104
[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 8
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 1, 2
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 8, 9
[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 10
[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 15, 17, 18, 20, 37, 39, 41, 46
[^R0164]: Eastwood English Wheel Assembly Instructions (Part #28116EW) (2008), p. 3
[^R0170]: Elite Large Frame English Wheel Assembly and Operating Instructions (Item #64646) (), p. 11, 12
[^R0174]: Automotive Bodywork: How to Form, Fit and Smooth Sheetmetal (), p. 5, 10
[^R0175]: Automotive Welding: Sheetmetal Guide (), p. 29
[^R0177]: Bead rolling: Tips and Tricks (), p. 4
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 32, 35, 63, 73
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 10, 23
[^R0257]: Metal shrinker/stretcher (forum thread) (2011), p. 8
[^R0261]: Elite Mini English Wheel Instructions (Item #54830) (), p. 6, 7
[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 9, 10
[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 3
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 16, 19, 39
[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 186, 191
[^R0335]: Condition for transition to an unstable state (necking) of a specimen in tension (2018), p. 2, 4
[^R0348]: Residual Stresses and the Bauschinger Effect (1965), p. 6, 50
[^R0367]: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577) (1971), p. 23
[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 2, 5
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 6, 7
[^R0422]: Applications and capabilities of explosive forming (2002), p. 18
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 2, 3
[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 2, 4
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 373, 374, 379
[^R0490]: Roll Forming Handbook (2005), p. 174, 176
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 23
