---
type: Model
title: deformation theory
description: Total-strain plasticity theory relating total stress to total strain, valid for proportional loading but physically inadequate when unloading and reloading occur during forming.
tags:
- plasticity
- constitutive models
- deformation theory
- flow theory
- necking
- unloading
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation theory is a plasticity model that relates total stress to total strain rather than to strain increments. For proportional loading it coincides with flow theory and the Storen-Rice variant, and it is path-independent for arbitrary load histories. Its main limitation is that it becomes physically inadequate when material unloads and reloads during forming.

# Key facts

### Relation to other theories
- For proportional loading, deformation theory, the Storen-Rice variant and flow theory all coincide; only the deformation theory is path-independent for arbitrary load histories [^R0456]

### Necking behaviour
- Deformation theory predicts localized necking in the biaxial tension range, whereas rigid-plastic flow theory with a smooth yield surface does not [^R0456]
- Its predicted necking strains are much closer to measured data for high-hardening metals such as brass [^R0456]

### Accuracy
- Deformation theory tends to underestimate instantaneous moduli of real metals when they differ substantially from flow theory moduli, so it is considered somewhat conservative at large strains [^R0456]

### Unloading and reloading limitations
- If material unloading occurs during forming, the deformation theory description becomes physically inadequate, which is one of its main difficulties [^R0456][^R0455]
- In deep drawing with a blank much larger than the limiting drawing ratio, the flange unloads while stretching continues over the punch head, a situation the deformation theory cannot handle directly [^R0456]
- On reloading to yield at a different stress state, deformation theory requires an artificial jump in plastic strain, so the solution becomes discontinuous and the theory is considered physically unreal [^R0456][^R0455]

# Practical guidance
- An incremental workaround avoids the strain jump: new increments are treated as starting from scratch, giving an incremental deformation theory [^R0456][^R0455]

# Related concepts

- [flow theory](/plasticity/flow-theory.md)
- [springback](/springback_residual/springback.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [plastic buckling](/plasticity/plastic-buckling.md)
- [necking](/formability_failure/necking.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 400, 401, 402
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 139, 143, 155, 400, 401, 402
