---
type: Equipment
title: tailor welded blank
description: A blank made by laser or mash welding smaller steel pieces of differing grade, thickness or size before stamping, so local properties and material use can be tailored.
tags:
- tailored welded blank
- laser welding
- hot stamping
- blanking
- nesting
- springback
aliases:
- tailor welded blanks
- tailor-welded blank
- tailored welded blank
sources:
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A tailor welded blank joins smaller metal pieces into one blank rather than using a single blank, typically by laser welding or mash welding. In hot stamping, the blank is made from sheets of different grades or thicknesses so that local properties follow the joining partner. It is often built from smaller pieces that nest well, which reduces blanking losses. [^R0531][^R0431][^R0436][^R0540]

# Key facts

### Process and welding
- Tailor welded blanks join smaller pieces of metal into one blank rather than using a single blank; mash welding or laser welding can be selected. [^R0531]
- Welding speed depends on the larger of the two joined sheet thicknesses at each seam and on the welding type; whether seams are parallel also affects overall welding speed. [^R0531]
- The coating in the weld zone must be removed before laser welding, and weld seam position and limited formability during hot stamping must be considered in process design. [^R0431]
- AlSi-coated blanks can form Al and Si intermetallic phases in the weld seam that degrade its mechanical properties, so the joint must be decoated before welding. [^R0436]
- The blanks need uncoating and recoating to allow welding and keep corrosion resistance. [^R0437]

### Properties and performance
- Martensite formation in the heat-treatable steel raises final part strength, while the non-heat-treatable steel does not gain this strength. [^R0431]
- Laser welding USIBOR 1500P with Ductibor 500P gave weight savings of 4.1 to 5.4 kg in safety-relevant parts. [^R0436]
- A sharp hardness gradient between welded steel grades can cause notching under some load paths. [^R0437]
- Quenching of tailor-welded blanks causes uneven thermal expansion and phase transformation loads, producing inhomogeneous residual stresses and complex springback. [^R0437]

### Cost and process economics
- Tailored welded blanks add a welding step, whose cost may be offset by material savings. [^R0540]
- Tailor-welded blanks add welding operations, increasing process time and cost. [^R0436][^R0437]
- In the MIT stamping cost model, the tailor welded blank option is a switch: blanking inputs are used when set to no, and welding inputs (seam type, seam length, weld body dimensions, thickness) define the welded seams when set to yes. [^R0531]
- Welding inputs include a welding unplanned downtime of 2.00 hr/day and a pre-welding activity cost of $0.02 per seam. [^R0531]
- The example model contains five seams; each seam records whether it is mash (type 1) or laser (type 2) welding, the order of parts welded, seam length and weld body size, and seams may be parallel or in-line with earlier seams. [^R0531]

### Nesting
- Tailor welded blanks are built from laser welded smaller pieces that nest well, reducing blanking losses. [^R0540]
- They can be used to improve nesting where material selection cannot be rationalised, at the cost of an extra welding process. [^R0540]

# Equations
None given in the notes.

# Practical guidance
- Remove the coating in the weld zone before laser welding and decoat AlSi-coated joints to avoid Al-Si intermetallic phases in the seam. [^R0431][^R0436]
- Consider weld seam position and limited formability during hot stamping in process design. [^R0431]
- Weigh the extra welding cost against material savings from improved nesting or tailored properties. [^R0540][^R0436]

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [stamping cost model](/economics_sustainability/stamping-cost-model.md)
- [laser welding](/tooling_equipment/laser-welding.md)
- [nesting](/process_design_simulation/nesting.md)
- [tailor properties in hot stamping](/hardening_microstructure/tailor-properties-in-hot-stamping.md)
- [formability](/formability_failure/formability.md)
- [tailored tempering](/hardening_microstructure/tailored-tempering.md)
- [aluminium silicon coating](/quality_defects/aluminium-silicon-coating.md)
- [springback](/springback_residual/springback.md)
- [residual stress](/springback_residual/residual-stress.md)
- [tailored rolled blank](/hardening_microstructure/tailored-rolled-blank.md)
- [yield loss](/economics_sustainability/yield-loss.md)

[^R0431]: A review on hot stamping (2010), p. 14
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 4
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 13
[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 42, 73, 74
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 10, 23, 36, 56
