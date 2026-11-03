---
type: Model
title: knowledge-based system
description: A knowledge-based system is an AI program that stores designer expertise as rules or facts and uses inference to support die design and process decisions.
tags:
- knowledge-based system
- rule-based system
- die design
- expert system
- manufacturability
- bending die design
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A knowledge-based system is an AI program built from a knowledge base of rules or facts, an inference mechanism and a user interface. It captures die design rules and heuristics from experienced designers, typically as IF-THEN production rules. It is used to automate die design and process planning, including feature extraction, manufacturability checks and automatic bending die design [^R0402].

# Key facts

### Structure
- A knowledge-based system has three elements: a knowledge base, an inference mechanism and a user interface [^R0402].
- The knowledge base can hold IF-THEN rules, factual statements, frames, objects, procedures and cases [^R0402].

### Purpose and motivation
- Knowledge-based systems were developed to reduce the need for scarce experienced die designers and to let small industries design dies without costly commercial software [^R0402].
- Rule-based systems are more natural to die designers than complex algorithms, because designers may not be familiar with AI tools [^R0402].

### Scope and limits
- Most knowledge-based approaches are not generic; they are designed for specific operations because design rules differ by operation [^R0402].
- Case-based die design is a related approach that reuses proven past designs stored in a database, which tends to give reliable and recyclable solutions [^R0402].

### Examples of rule use
- Production rules of IF-THEN form in the manufacturability knowledge base recommend minimum blank width, hole, corner and bend limits [^R0402].
- The bending die design system ASDBD uses over 200 production rules for springback and over 700 rules for die component selection [^R0402].

# Related concepts

- [feature recognition](/process_design_simulation/feature-recognition.md)
- [case-based reasoning](/process_design_simulation/case-based-reasoning.md)
- [progressive die stamping](/tooling_equipment/progressive-die-stamping.md)
- [manufacturability assessment of sheet metal parts](/process_design_simulation/manufacturability-assessment-of-sheet-metal-parts.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [bending die](/tooling_equipment/bending-die.md)
- [springback](/springback_residual/springback.md)
- [die design](/tooling_equipment/die-design.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 14, 23, 24, 64, 93, 246, 261, 262
