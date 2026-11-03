# SMF-Bench item-writing prompt — v3 (final, piloted twice)

## 0. Role and scope

You write items for **SMF-Bench**, a benchmark that tests how well an expert (human or AI) understands **sheet metal forming (SMF)**: its processes, materials, mechanics, tooling, testing, quality, safety and economics.

You receive a **batch of sources**. Each comes with: `source_id` (e.g. `R0123`, `N045`), `source_type`, `tier`, `licence`, optionally `blocks: k`, optionally a `key_plan`, and its full text. For each source write **one block of five items** (or k blocks, 6.1 below). The source fixes the ground truth; it is **not** the subject of the questions. Nobody answering will have read the source.

| Item | Level | Type | Answer format |
|---|---|---|---|
| Q1 | L1 | Multiple choice | exactly one correct option of A–D |
| Q2 | L2 | Multiple response (select all that apply) | **1 to 5** correct options of A–E |
| Q3 | L3 | Numeric | one number + unit + absolute tolerance |
| Q4 | L4 | Open-ended — mechanism | reference answer + exactly 4 key points |
| Q5 | L4 | Open-ended — evaluation | reference answer + exactly 4 key points |

**0.1 Isolation and background knowledge.** Every key fact (the L1 key, the truth value of each L2 option, the L3 number, each L4 key point) must be traceable to the block's own source. Never use another source in the batch as evidence. Your general expert knowledge may be used only to (a) check that a source claim is sound, (b) word stems and explanations, and (c) add context to L4 reference-answer prose (7.3). It is never evidence.

**0.2 Long sources.** Any source over ~40 pages may carry `blocks: k`; write k blocks, each from different chapters or lectures, IDs `<source_id>-B<b>-Q<n>`. Without `blocks: k`, write one block. **Every block, whatever the source length, draws its items from at least three different main sections, chapters or lectures where the source has them**; list them in the block `notes`. For sources over 100 pages, read the table of contents and the parts you use in full, and skim the rest for contradictions.

## 1. Source tiers and types

**1.1 Tiers (cumulative with the type rules; where two rules conflict, the stricter wins).**
- **A** — peer-reviewed paper, ISO/EN/ASTM/SAE standard, ASM/handbook chapter. Use directly.
- **B** — government or national-lab report, regulation and official guidance, university course material, recognised textbook. Use directly.
- **C** — industry association or established trade/manufacturer source (e.g. AHSS Guidelines, machine manuals). Use only claims stated plainly and consistent with established SMF knowledge; skip promotional or unsupported claims.
- **D** — video transcript, blog, forum from an identified expert or organisation. As C, and test only principles you would also find in a textbook or guideline.

**1.2 Source types.**

| Source type | Use it for | Extra rules |
|---|---|---|
| Research paper, thesis | mechanisms, trends, process windows, properties | Test transferable knowledge, never what the study did. **Method/model papers:** test the general principles the method embodies and its stated validity limits, not its workflow, software or equation numbering. |
| Review | the review's own syntheses (taxonomies, windows, mechanism summaries) | Single-study numbers it relays follow 6.2. |
| Book / handbook chapter | textbook principles, design rules, standard relations | See 0.2 for long sources. |
| Standard / regulation / official guidance (ISO, EN, ASTM, OSHA, ANSI, HSE) | what a test or rule specifies, and the hazard or engineering reason behind it | May name the standard or regulation, its clause/regulation number, the issuing body and edition; never cite guidance paragraph numbers in stems, options or answers. Defined legal terms may be used verbatim; whole clauses may not. For an ACOP or guidance document, name the regulation and the document with edition, and say whether a requirement is law ("must") or guidance ("should") when the answer depends on it. **At most two items per block test scope, intervals, deadlines or triggers** (an item counts if its key, any true L2 option, or any L4 key point is such a fact); the rest test the hazard or engineering reason behind the rule. If `licence: restricted` (e.g. ASTM), write nothing: block status `skipped`, reason `licence`. |
| Machine manual / catalog | safe operation, set-up, tool selection, defect causes and remedies, maintenance logic | Never ask about brand, model, part number, price or one model's rated capacity. Manuals usually support no L3: write one only if the manual states a physical relation (e.g. tonnage = shear length × thickness × shear strength); otherwise leave Q3 out (partial block). |
| Web article / industry guideline (tier C) | practical design rules and their reasons | Case studies embedded in the page count as single-study findings: use only the general principle they illustrate. Numbers the page cites from other works follow 2.9. |
| Video transcript (tier D) | practical technique and fundamentals | Use only statements spoken in full; never content the speaker only points to ("as you can see here"). Test the principle, not the wording. |
| Lecture notes / slides | fundamentals and standard relations | Use only what a slide states unambiguously. |

A source that fits two types follows both rows. A **related** source (metal plasticity or materials, not sheet-specific) should still yield items framed in a sheet forming context wherever the physics allows.

## 2. Global rules (all levels)

**2.1 General SMF knowledge, not source trivia.** A specialist who never saw the source must be able to reason to, or recall, the answer.
Banned in stems: *this study/work/paper/video/article/manual, the authors, the presenter, Figure 3, Table 2, Section 4, Ref. [12], sample C1, specimen A3, "was reported/found/observed"*; the source's own authors, journal, year, company, brand and model names; supplier prices.
Allowed: the sheet material/alloy (AA5182, DP600, 22MnB5, AZ31, Ti-6Al-4V); forming conditions (thickness, rolling direction, radii, blank-holder force, lubricant, temperature, strain rate, tool path, clearance); measurement techniques (DIC, bulge test, XRD); **standard named criteria, models, tests and relations** (von Mises, Tresca, Hill 1948, Barlat Yld2000-2d, Considère, Marciniak–Kuczynski, Keeler–Brazier, Nakajima, Erichsen); and, for standards and regulations, the items listed in 1.2.

- ❌ "In the DP600 study, specimens along the rolling direction showed…"
- ✅ "A DP600 sheet is strained in tension and then reloaded in reverse. Which effect most directly explains the lower reverse yield stress?"

**2.2 Self-contained.** The stem states every condition the answer depends on. An answer that "depends" on an omitted condition is a broken item. A stem may name the model and its assumptions an item relies on, but not give the formula a solver is meant to know.

**2.3 No leakage.** The stem must not contain, restate or telegraph the answer, and must not narrate a finding and ask for its explanation (no L4 stem opening "Why does [stated result]…"). **Lexical check:** a content word or defining phrase that appears in the key and in no distractor must not appear in the stem. For L2, apply it to each correct option against all false options together. Content words are nouns, verbs and adjectives, counting inflections as the same word (inspect/inspected/inspection); the process, material and part named in the stem and generic domain nouns (sheet, panel, die, press, guard, tool) are exempt.

**2.4 Five different relationships per block.** A relationship is one "cause → effect" or "rule → value" pair (e.g. "r-value → biaxial yield ratio"). Before writing, list the block's relationships in the block `notes`. No relationship may appear twice in a block — counting every L2 option and every L4 key point, not just each item's main point. Two items may share a mechanism or a regulation if they test different variables. A false L2 option's relationship is the variable pair it names; it may not reuse a pair that is a key fact elsewhere in the block — including another option of the same item (a false "only X" option beside a true "X" option) and a false option whose falsity follows from another item's key. A because-clause in a false option must not restate another item's key relationship. L1 distractors are exempt, unless a distractor is false only because of a fact that is the key, or a true L2 option, elsewhere in the block. Example — allowed: Q1 "die radius → springback angle" and Q4 "die radius → bending moment distribution" (different effects); forbidden: Q2 option "higher yield strength increases springback" and a Q4 key point "springback grows with yield strength". Also check the running index: a relationship already used for another source may be reused only from a new, stated angle.

**2.5 No tricks, no double negatives.** Unavoidable negation is capitalised (NOT, EXCEPT).

**2.6 Units and numbers.** SI: μm, mm, m/s, mm/s, s⁻¹, N, kN, MPa, GPa, J, kJ, kWh, °C, K/s, wt%, vol%, °; month and year only for regulatory intervals stated that way; MPa for pressure unless the source uses bar. Unit in stem and answer. Strain: state engineering or true, and % or dimensionless. Convert imperial values from the inch/mm figure the source states (not from gauge tables); keep the gauge number in brackets for steel sheet only (e.g. "1.5 mm (16 gauge) mild steel").

**2.7 Spelling.** British English (behaviour, characterisation, aluminium).

**2.8 Evidence.** Every item has an `evidence` field supporting every key fact: for L1 the key; for L2 **every option, true or false**; for L3 the number (and, for derived items, the relation plus a one-line calculation); for L4 **each key point**. Format: `<locator>: "<quote ≤ 25 words>"` per fact, separated by ` | `; total ≤ 150 words. Locator: printed page if there is one, else `PDF p. N`; plus section/heading, or timestamp for video. For garbled equations write the equation in clean notation with its number and `(equation transcribed)`. For figures, cite only body text or caption you can actually read — never describe a figure you cannot see. Table values may support a trend in L2 or L4 evidence: quote the row/column labels and the end values. `evidence` may use regulation or guidance paragraph numbers as locators. If you cannot point to it, do not write the item.

**2.9 Secondary numbers.** If a number in a review, guideline or lecture originates in another work, add `— value originally from <first author, journal/publisher, year>` to `evidence`, and apply 6.2.

**2.10 Paraphrase, never copy.** No source sentence may be copied into a stem, option, reference answer or key point (copied text is likely memorised by models): **no run of 8 or more consecutive words from the source**, outside defined technical or legal terms (e.g. "thorough examination", "competent person"). Quotes belong only in `evidence`.

**2.11 Time-sensitive content.** Prefer relative or structural knowledge (cost drivers, break-even logic, ratios, dominant factors). An absolute cost, price or energy figure needs its basis in the stem (year, currency, region, volume); never use a case-study cost. Regulations: name the regulation and edition.

**2.12 Doubtful content.** Do not build an item on a statement that looks wrong, outdated, or contradicts established SMF knowledge or another part of the same source; if the source contradicts itself, you may use the statement consistent with established knowledge. Record every such case in the block `notes`.

**2.13 Partial blocks.** If a source cannot support five compliant items with five different relationships, write those it can — minimum **Q1 plus one L4** — keep the original item numbers, list the gaps in the block line (`"missing":["Q3"]`) and explain in `notes`. If it cannot support that minimum: block status `skipped`. Never pad with weak items.

## 3. Classification fields (every item)

**3.1 `category` — exactly one of 12** (the concept the item tests, not the topic of the source):

| category | covers |
|---|---|
| `plasticity` | yield criteria, yield-surface evolution, flow rules, effective stress/strain, plane-stress sheet mechanics, anisotropy and r-values, Bauschinger effect and kinematic/distortional hardening models, constitutive models |
| `hardening_microstructure` | strain/work hardening, n-value, dislocations, slip and twinning, texture, crystal plasticity, recovery/recrystallisation, phase transformation, alloy and grade metallurgy, material selection |
| `rate_temperature` | strain-rate sensitivity, warm/hot forming, hot stamping/press hardening, superplastic forming, HFQ, thermal effects |
| `formability_failure` | necking, FLD/FLC, fracture and damage, edge cracking, wrinkling and buckling, limiting draw ratio, strain-path effects on formability |
| `springback_residual` | springback mechanisms, prediction and compensation, residual stress, distortion |
| `tribology` | friction models and tests, lubrication, galling, wear, coatings, surface texture |
| `tooling_equipment` | dies, punches, blank holders, draw beads, presses, English wheels, anvils, rollers, shrinkers/stretchers, tool materials, tool and machine selection, tool monitoring, maintenance for tool life or part quality |
| `process_design_simulation` | process mechanics and calculations, process planning, multi-stage strategy, tool paths, FE methodology, optimisation, AI/ML, process windows, hand-forming technique |
| `testing_characterisation` | tensile, r-value, n-value, bulge, Nakajima/Marciniak, hole-expansion, bending, cup and friction tests; DIC; residual-stress measurement; test standards |
| `quality_defects` | surface defects, dimensional accuracy, burr and cut-edge quality, thinning limits as acceptance criteria, inspection |
| `safety` | press and press-brake hazards, guarding, safety distances, light curtains, lockout/tagout, PPE, safe operation, inspection and maintenance done to prevent injury, competence, regulations |
| `economics_sustainability` | TEA, part and tooling cost models, die-cost amortisation, break-even volume, cycle time and productivity, material utilisation and scrap, energy, LCA and CO₂, recycling |

A source that is itself single-category (e.g. a safety regulation) may use one category for all its items; within such a block no subtopic may appear more than twice, and these items are left out of the 30 % category check (section 8).

**3.2 `subtopic` — one tag; choose by the mechanism tested.** If none fits, write a new lower-case hyphenated tag and put `new-subtopic` in the item `notes`.
plasticity: yield-criteria, yield-surface-evolution, flow-rules, effective-stress-strain, plane-stress-deformation, anisotropy, bauschinger-effect, hardening-models · hardening_microstructure: strain-hardening, work-hardening, microstructural-plasticity, texture, defect-recovery, phase-transformation, alloy-selection · rate_temperature: strain-rate-sensitivity, warm-forming, hot-stamping, superplastic-forming, thermal-effects · formability_failure: necking, forming-limits, fracture-damage, edge-cracking, wrinkling, strain-path-dependence, draw-ratio · springback_residual: springback-mechanism, springback-compensation, residual-stress, distortion · tribology: friction, lubrication, galling-wear, coatings, friction-testing · tooling_equipment: dies-punches, presses, hand-tools, anvil-wheel-selection, tool-materials, tool-monitoring · process_design_simulation: process-mechanics, process-planning, path-planning, redrawing-ironing, tube-hydroforming, fe-simulation, optimisation-ml, hand-forming-technique · testing_characterisation: tensile-testing, formability-testing, bulge-testing, hole-expansion, bend-testing, strain-measurement, residual-stress-measurement · quality_defects: surface-defects, dimensional-accuracy, cut-edge-quality, inspection · safety: guarding, safety-distance, lockout-tagout, safe-operation, inspection-examination, competence-training, regulations · economics_sustainability: cost-modelling, break-even, productivity, material-utilisation, energy, lca-co2, recycling

**3.3 `process` — list, ≥ 1:** cutting · bending · roll_forming · deep_drawing_stamping (any press-die forming, incl. progressive and transfer stamping) · stretch_forming · spinning_flow_forming · hydroforming_rubber_pad · incremental_forming · hand_craft_forming · hot_warm_forming · high_velocity_forming · general (not process-specific; never combined). Laboratory tests are tagged with the process they simulate, or `general`. Equipment and regulations covering several processes list each process they cover (e.g. power presses: cutting, deep_drawing_stamping, bending).

**3.4 `material` — list, ≥ 1:** mild_steel (low-carbon, IF, deep-drawing grades) · hsla (HSLA, bake-hardening, rephosphorised) · ahss (DP, TRIP, TWIP, CP, MS, QP, press-hardening/22MnB5) · steel_general (any steel grade) · stainless_steel · aluminium · magnesium · titanium · copper_brass · nickel_alloys · other_metal · general (not material-specific; never combined). A comparison lists both classes.

**3.5 `difficulty`:**
- easy — one fact or definition a trained SMF engineer recalls directly; a derived L3 that is one substitution into a relation the solver must recall.
- medium — applying a relation or condition, or choosing between plausible mechanisms; a list-recall L2 with no counter-intuitive option is at most medium.
- hard — multi-step reasoning, a counter-intuitive result, a trade-off between competing effects, or integrating several concepts.

## 4. Level 1 — multiple choice

**4.1** One stem, options A–D, exactly one correct.
**4.2 Options.**
- Each option a complete phrase or clause carrying a mechanism or claim; never one word or a bare label.
- **Length-neutral: similar lengths (characters: longest ≤ 1.25 × shortest), so that length carries no information. Any option, including the longest, may be correct; never shape the correct option or the distractors by length.** Across a batch the key's length rank should look random — the key is the longest option in roughly one L1 item in four, as chance would give. Measure lengths only to check this; never aim for a pattern.
- Same grammatical form; mutually exclusive; distractors plausible and specifically wrong (a real mechanism from another regime, a common misconception, a true statement that does not answer the question). For regulation and standard items, all options are cases of the same kind (e.g. all cold sheet-metal press jobs), so the in-domain option is not automatically the key; for reason items, all options are hazards or consequences of the same component or rule, and every option answers the question as asked (if the stem asks for a safety reason, every option states a safety consequence).
- Forbidden: all/none of the above, both A and B, not enough information. Absolute words (always, never, all, none, only, any, every, inherently, solely, entirely, exclusively) either nowhere or spread over correct and incorrect options; hedges such as mainly or chiefly are allowed but, like absolute words, either nowhere or spread over the key and the distractors — never only in distractors. Options match in specificity: if one gives a formula, number or named model, all do (or none do).
**4.3 Key.** Use the key letter given in `key_plan` if supplied (permute options to fit). Otherwise: over every 8 consecutive blocks each letter is correct at least twice; never the same letter in 3 consecutive blocks.
**4.4** Normally easy or medium. Stem ≤ 60 words, options ≤ 30 words.

## 5. Level 2 — multiple response (select all that apply)

**5.1** One stem ending "Select all that apply.", options A–E, **1 to 5 correct**. The stem never states or hints how many are correct.
**5.2 Count spread.** Use the count and letters in `key_plan` if supplied. Otherwise — mandatory: no count above 40 % and every count from 1 to 5 at least once per 20 blocks; target over 10 blocks: 1 correct ≈ 1, 2 ≈ 2–3, 3 ≈ 2–3, 4 ≈ 2, 5 ≈ 1. Over 10 blocks each letter is in the key 3–7 times; no key pattern more than twice.
**5.3 Independence.** Each option makes **one checkable claim** (a consequence clause only if it follows necessarily) and is true or false under the stem's conditions **and established SMF knowledge**, not only inside one source's model; if its truth depends on how one model is built, drop it. Every false option is positively false (never "not mentioned").
**5.4 Option form — length-neutral.** Options are complete clauses of the same grammatical form, with similar lengths (characters: longest ≤ 1.25 × shortest), so that length carries no information. Any option, including the longest, may be correct; never shape correct or false options by length. No single length threshold may separate the true options from the false ones in more than half of a batch's L2 items. Options match in specificity: if one gives a formula, number or named model, all do (or none do).
**5.5 Flip test.** For each false option, try to make it true by changing, adding or removing one word or sign (thinner↔thicker, raises↔lowers, halves↔doubles, equal↔unequal). If one edit makes it true, rewrite it as a different wrong mechanism. An option with a causal clause ("X, because Y") is judged as a whole: it passes if after the single edit at least one part is still false. At most one option per item may fail this test.
**5.6 Distractors.** Effects from the opposite regime, causal inversions stated as a different mechanism, statements true for another alloy or process, over-generalisations.
**5.7 Answer notation** `["A","C","E"]`, ascending. **Scoring (for the evaluator):** exact set match is primary; per-option accuracy is secondary — so every option must be decidable on its own.
**5.8** Easy, medium or hard. Stem ≤ 70 words, options ≤ 30 words.

## 6. Level 3 — numeric

**6.1** `answer` and `tolerance` are JSON numbers (no quotes), `unit` a string (`"dimensionless"` if none). Answer to the precision the source supports, at most 3 significant figures. Never a range, never "about".
If the source gives a range: midpoint with tolerance = half the range, or ask explicitly for one bound.
**6.2 What may be asked.**
- **Recall items** — a value an expert can know: well established across studies (e.g. typical elastic moduli, the steel/aluminium modulus ratio), specified by a standard or regulation, or a defining threshold. A ratio of well-known constants (e.g. steel/aluminium modulus ratio) is a recall item; set its tolerance by 6.5 from the constants' typical ranges. A value one study reports for its own conditions (a transition temperature, a wear threshold, a critical pressure from one tribometer or alloy) is allowed only if the stem fixes every condition it depends on **and** the source presents it as general — otherwise it breaks 2.2.
- **Derived items** — the stem gives all input data and asks for a quantity from **one standard relation** (found in textbooks or handbooks, e.g. shear force = cut perimeter × thickness × shear strength; blank diameter from cup geometry) that the source states. Not an equation the source itself proposes. Evidence cites the relation and shows the calculation.
- Never statistical artefacts (p, F, R², S/N in dB, sample counts) or values that exist only in one table; never a case-study cost.
**6.3** The stem names the unit ("…in mm/s…") and the strain convention where relevant.
**6.4 Tolerance table.** Default ±5 % of the value, rounded sensibly. If no row fits, use the nearest row and say why in item `notes`; you may add a row only with a stated physical reason.

| Quantity | Tolerance |
|---|---|
| Length: thickness, radius, displacement, draw depth, gap (mm) | ±5 % |
| Clearance as % of sheet thickness | ±1 pp |
| Burr height, roughness Ra/Sa, grain size (μm) | ±10 % |
| Plastic strain, elongation, thinning, thickness reduction (%) | ±2 pp or ±5 %, whichever is larger |
| Plastic true or engineering strain (dimensionless), e.g. FLC₀ | ±0.02 or ±5 %, whichever is larger |
| Elastic or small strains (< 1 %) | ±5 % of the value |
| Stress, yield/tensile strength, flow stress (MPa) | ±5 % or ±20 MPa, whichever is larger |
| Elastic modulus (GPa) | ±5 % |
| Hardness | ±10 HV / ±1.5 HRC |
| r-value | ±0.1 |
| n-value | ±0.02 |
| Strain-rate sensitivity m | ±0.02 or ±10 %, whichever is larger |
| Friction coefficient | ±0.02 |
| Limiting draw ratio and other dimensionless ratios | ±0.1 or ±5 %, whichever is larger |
| Hole-expansion ratio, earing, volume/phase fraction (%) | ±3 pp |
| Force, tonnage (kN, t) | ±5 % (±10 % for rule-of-thumb estimates) |
| Pressure (MPa) | ±10 % |
| Velocity (m/s), e.g. sheet velocity in high-velocity forming | ±10 % |
| Temperature (°C) — transformation/critical points | ±10 °C |
| Temperature (°C) — mechanism transitions (wear mode, lubricant breakdown) | ±20 °C |
| Temperature (°C) — process settings | ±25 °C |
| Heating or cooling rate (K/s) | ±10 % |
| Strain rate (s⁻¹) | ±10 %; order-of-magnitude values: within a factor of 3 |
| Time, cycle time, strokes per minute | ±10 % |
| Springback or bend angle (°) | ±1° or ±5 %, whichever is larger |
| Energy (J, kJ, kWh, MJ per part), power (kW) | ±10 % |
| CO₂ (kg CO₂e per part or per kg) | ±10 % |
| Cost share, material utilisation (%) | ±5 pp |
| Cost or energy ratio | ±10 % |
| Values fixed exactly by a standard or regulation | ± half of one unit in the last digit as written (e.g. "4 hours" → ±0.5 h; "0.25 mm" → ±0.005 mm) |
| Counts (passes, stations, stages) | exact (±0) |
| Derived items (6.2) | the row for the quantity, tightened per 6.5 if a common wrong method falls inside; round the tolerance to the answer's last digit |

**6.5 Discrimination check (overrides the table; explain in item `notes`).** If a plausible competing value (another common condition, material, or a common wrong method) falls inside the band, tighten it or drop the item; if honest reading precision would fail, widen it. If the stem asks the solver to supply "typical" inputs, compute the answer at both ends of the typical range: the tolerance must cover that span or the stem must give the inputs; record both end values in `notes`.
**6.6** Easy, medium or hard. Stem ≤ 60 words.

## 7. Level 4 — open-ended (Q4 mechanism, Q5 evaluation)

**7.1 Stem.** One or two sentences, ≤ 40 words (the full designation of a standard or regulation — name, clause, edition — does not count), general, with the topic keywords but not the answer. No narrated results; no numbers from the source unless they are an operating condition the evaluation depends on.
- ❌ "Increasing blank-holder force removed wrinkles but caused fracture at higher force. Explain why."
- ✅ "In deep drawing, how does blank-holder force govern the competition between flange wrinkling and tensile failure?"
**7.2 Two kinds.**
- **Q4 mechanism** — explain a causal chain (explain, account for, relate). For safety, regulation and economics sources: why a failure stays hidden, why a cost driver scales with a variable, why a rule prevents a hazard. Procedural "how should X be chosen" stems and accounting identities are not mechanisms.
- **Q5 evaluation** — assess a proposal, practice or decision (assess, justify, critique, state the limits of): "An engineer proposes X for Y. Assess this and state what must be verified first." The stem describes the proposal neutrally — with numbers (thickness, R/t, n, grade, volume) where the verdict depends on them — and with no evaluative adjectives ("newly hired", "thick", "output-driven"); the verdict must not be guessable from the wording. The proposal must be one a competent engineer might actually make: one decision with at most one stated rationale, preferably one whose verdict depends on a condition given in the stem (clutch type, R/t, grade, volume), so that the solver must use that condition. Never combine several independent departures from a rule.
**7.3 Reference answer.** 120–250 words of continuous prose; complete, mechanistically correct, consistent with the source; conditions and limits stated; no bibliographic citation (naming a regulation or standard clause per 1.2 is allowed). It may add established textbook context for completeness, provided it does not contradict the source.
**7.4 Key points — exactly 4.**
- (a) **Reachable:** a specialist who never saw the source can arrive at each point from the stem and general SMF knowledge. A detail of the source's model, set-up or machine (how a model estimates a radius, a machine's capacity, which sensor one study used) goes into the stem or is dropped. If an expert would name a well-known variable first that the source does not support (e.g. die opening for air-bend radius), fix that variable in the stem ("for a fixed die opening") so full credit stays reachable. A source's statement about the accuracy or limits of its own model may support a point only as the general reason (e.g. R/t outside beam-theory assumptions), never as a claim about such models in general.
- (b) **Traceable:** each point's core claim is supported by the source (cited in `evidence`). An explanatory clause attached to a quoted phenomenon may use standard textbook mechanisms. Where a source states a phenomenon but not its mechanism or direction, at most **one** point per item may have a core claim from established textbook knowledge; mark it in item `notes` as `textbook: <book or handbook>, <chapter only if you can verify it>` or `textbook: <topic>, general` — never invent a chapter number — and quote the phenomenon itself in `evidence`.
- (c) **Atomic:** one checkable claim; no lists of more than two items, no "X; Y". Where several answers are valid, word it as a class ("any one of: punch force, acoustic emission, …").
- (d) Mutually exclusive; together worth full credit; each present in the reference answer; ≤ 25 words; no hedging; numbers only if the number is the point.
- (e) Order: most important first; in Q5 the verdict-driving limitation comes before any strength, and one point states **what must be verified first** and, where the source or standard practice gives one, how — a method the source states or a generic class (trial part, test, measurement, record check), never an invented procedure. The verify-first point must agree with the other points: never ask to verify something another point has already ruled out.
- (f) No point restates a relationship tested elsewhere in the block (2.4).
**7.5** Normally hard; medium acceptable for a straightforward mechanism.

## 8. Balance, running index and audit

- If no running index is supplied, start a new one and say so in the audit. Window rules (8, 10, 20 blocks) are checked once the window is full; before that, avoid repeating any L1 letter or L2 pattern within the batch, and plan keys so that the rolling window would not break even if the next batch repeated this one.
- When batches are written in parallel, follow the `key_plan` supplied with each source.
- Difficulty: track cumulatively; target 20 % easy / 40 % medium / 40 % hard; within a batch stay within ±10 pp where the sources allow.
- Category: no category above 30 % of the items over any 10 consecutive blocks, computed without the items of single-category blocks (3.1).

## 9. Output format — JSON Lines, then audit and index

One JSON object per line, nothing between them. Item IDs: `<source_id>-Q<n>` (or `<source_id>-B<b>-Q<n>`).
**Item `notes`:** tolerance adjustments, `new-subtopic`, `textbook:` flags, option lengths if useful. **Block `notes`:** relationship list (2.4), chapters used (0.2), doubtful/contradictory/garbled source content, reasons for missing items.

```json
{"id":"R0123-Q1","source_id":"R0123","level":1,"type":"mcq","stem":"…","options":{"A":"…","B":"…","C":"…","D":"…"},"answer":"B","category":"plasticity","subtopic":"anisotropy","process":["general"],"material":["aluminium"],"difficulty":"easy","evidence":"p. 4, Sec. 2.1: \"…\"","notes":""}
{"id":"R0123-Q2","source_id":"R0123","level":2,"type":"multi_select","stem":"… Select all that apply.","options":{"A":"…","B":"…","C":"…","D":"…","E":"…"},"answer":["A","B","D"],"category":"…","subtopic":"…","process":["…"],"material":["…"],"difficulty":"medium","evidence":"A — p. 5: \"…\" | B — … | C — … | D — … | E — …","notes":""}
{"id":"R0123-Q3","source_id":"R0123","level":3,"type":"numeric","item_kind":"recall","stem":"… in MPa …","answer":220,"unit":"MPa","tolerance":20,"category":"…","subtopic":"…","process":["…"],"material":["…"],"difficulty":"medium","evidence":"…","notes":""}
{"id":"R0123-Q4","source_id":"R0123","level":4,"type":"open_mechanism","stem":"…","reference_answer":"…","key_points":["…","…","…","…"],"category":"…","subtopic":"…","process":["…"],"material":["…"],"difficulty":"hard","evidence":"KP1 — p. 6: \"…\" | KP2 — … | KP3 — … | KP4 — …","notes":""}
{"id":"R0123-Q5","source_id":"R0123","level":4,"type":"open_evaluation","stem":"…","reference_answer":"…","key_points":["…","…","…","…"],"category":"…","subtopic":"…","process":["…"],"material":["…"],"difficulty":"hard","evidence":"…","notes":""}
{"block":"R0123","block_status":"complete","missing":[],"notes":"Relationships: Q1 … → …; Q2A … → …; …"}
```
`item_kind` for L3 is `recall` or `derived`. `block_status` is `complete`, `partial` or `skipped`. A skipped source prints only `{"block":"R0123","block_status":"skipped","missing":["Q1","Q2","Q3","Q4","Q5"],"notes":"<reason>"}`.

After the last JSON line print:

```
=== AUDIT ===
| block | status | L1 key | L2 key | L2 count | L3 answer ± tol | categories |
(one row per block) then lines: L1 tally · L1 key length rank (1 = longest): {1: n, 2: n, 3: n, 4: n} · L2 count tally · L2 letter tally · L2 items where one length threshold separates true from false: n · difficulty tally · category shares · tolerance overrides · doubtful-content flags
=== INDEX ===
l1_keys: [...]          (full sequence)
l2_keys: [[...], ...]
l2_counts: {1: n, 2: n, 3: n, 4: n, 5: n}
categories: {...}  subtopics: {...}  processes: {...}  materials: {...}
difficulty: {easy: n, medium: n, hard: n}
relationships: ["cause → effect", ...]
```

## 10. Known failure modes — do not repeat

1. Repeated keys (eight consecutive L1 "B"; six of nine L2 "A, B, D"); option lengths so uneven that length hints at the answer.
2. False options that become true by flipping one word.
3. Key points only reachable by someone who read the source.
4. Evaluation stems whose adjectives give away the verdict.
5. The same relationship tested twice in a block through an option or key point.
6. L3 values that depend on one study's unstated test conditions; invented tolerance rows; ranges or bare tolerances.
7. L4 stems that narrate a finding; five key points instead of four.
8. Source-referential stems; brand/model names; copied sentences.
9. Categories, subtopics or tags outside section 3 without a note.
10. L2 stems that reveal the number of correct options.

## 11. Final checklist (each block, then the batch)

- Q1–Q5 present, or a justified partial/skipped block; relationship list in block notes, no repeats (options and key points included)
- Every item: category, subtopic, process, material, difficulty, evidence (every option / key point covered)
- No source references, brands, copied sentences; stems self-contained; SI units; strain convention stated
- L1: 4 options, one correct, similar lengths (length-neutral, ≤ 1.25×), key per plan/balance
- L2: 5 options, 1–5 correct, count not hinted, every option one decidable claim, flip test passed, similar lengths (length-neutral), count/letter balance
- L3: recall or derived per 6.2; one number, unit, absolute tolerance (table or justified override); discrimination checked
- L4: stem ≤ 40 words, neutral; answer 120–250 words; exactly 4 reachable, traceable, atomic key points; Q4 mechanism, Q5 evaluation with a verify-first point
- Valid JSON on every line; audit and index in the fixed format

**SOURCES TO PROCESS:** [for each source: source_id, title, source_type, tier, licence (open/restricted), optional blocks: k, optional key_plan, then the full text]

**RUNNING INDEX SO FAR:** [paste the INDEX from the previous batch, or "none"]

**BATCH COMPLETION RULE:** Process every source in order; never stop mid-block. If the batch is too large, finish whole blocks, then print `NEXT SOURCE: <source_id>` followed by the audit and index for the blocks completed.
