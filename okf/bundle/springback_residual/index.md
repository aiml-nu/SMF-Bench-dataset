# Springback residual

* [advanced springback compensation strategy](advanced-springback-compensation-strategy.md) - An advanced springback compensation strategy that simulates each forming operation separately with stresses removed from incoming parts, accumulates deviations across subsequent operations, and compensates all tools by one final deviation.
* [air v-die bending](air-v-die-bending.md) - Air bending variant using a V-die in which the punch does not bottom out, so springback depends strongly on process settings such as punch travel.
* [analytical springback model](analytical-springback-model.md) - Closed-form model that predicts springback of a plane-strain bent sheet from the moment-curvature balance with a neutral fiber shift and Swift hardening.
* [angular change](angular-change.md) - Springback at a bend radius, measured as the angle by which the formed wall deviates from the tool radius line; caused by a through-thickness stress difference creating a bending moment.
* [anticlastic curvature](anticlastic-curvature.md) - Secondary curvature across the sheet width, orthogonal to the bending direction, arising from differential lateral contraction and expansion during bending; important for accurate springback prediction.
* [apparent elastic modulus](apparent-elastic-modulus.md) - Slope of the measured stress-strain curve in the elastic range of a micro tube, much lower than bulk elastic modulus due to microscopic yielding.
* [apparent young's modulus](apparent-young-s-modulus.md) - Slope of the unloading stress-strain curve, used to represent nonlinear unloading behaviour, which increases after stress relaxation.
* [applied tension](applied-tension.md) - Tensile force applied to the sheet during bending to reduce springback and enable forming to a die shape; changes the stress state and the springback regime.
* [arrangement](arrangement.md) - Arrangement is the bending or rolling of a sheet metal panel into its desired out-of-plane shape, set before fitting so the panel sits on the buck without tension.
* [back force](back-force.md) - Normalized resisting force in draw-bend tests, given relative to the force to yield the strip in tension.
* [bend allowance](bend-allowance.md) - Bend allowance is the arc length of the neutral axis through a bend, added to flange lengths to compute the flat blank length of a bent sheet metal part.
* [bend angle prediction correlation](bend-angle-prediction-correlation.md) - Multiple regression model predicting VDA fracture bend angle from UTS, uniform strain, DIC fracture strain and bend severity.
* [bend angle](bend-angle.md) - Angle through which the sheet is bent at fracture in the v-bend test; it depends on bend severity and is not a unique material property.
* [bend deduction](bend-deduction.md) - Bend deduction is the amount subtracted from the sum of flange lengths to obtain the correct flat pattern length.
* [bend distortion (bulge)](bend-distortion-bulge.md) - Edge bulging of formed parts caused by compression on the inside of a bend and tension on the outside.
* [bend ratio](bend-radius-to-thickness-ratio.md) - Ratio of bend (tool or mid-plane) radius to sheet thickness, R/t, which governs strain level, springback, thinning, contact pressure and drawing limits.
* [bend radius](bend-radius.md) - The inside radius of curvature of a bend, which controls cracking risk, springback and the minimum formable radius and is limited by material properties, temper and tooling.
* [bending allowance](bending-allowance.md) - The length of material consumed by each bend, subtracted from the outside dimensions to get the actual flat length.
* [bending angle error compensation](bending-angle-error-compensation.md) - Predicting springback with a machine learning model and correcting the commanded bending angle so the final formed angle matches the target.
* [bending angle](bending-angle.md) - The angle a sheet is bent to, which in air bending sets springback and in the small plate bending test serves as the formability indicator.
* [bending moment and curvature relation](bending-moment-and-curvature-relation.md) - Elastic moment-curvature relation used to compute springback as the change in curvature after unloading.
* [bending moment limits and moment curvature](bending-moment-limits-and-moment-curvature.md) - Moment-curvature relations for pure bending: elastic limit moment S t^2/6, fully plastic moment S t^2/4 for rigid perfectly plastic material, and a power-law general relation with a bend ratio.
* [bending moment model](bending-moment-model.md) - Traditional analytical springback model that computes curvature change from elastic unloading of the bending moment, using the through-thickness stress distribution.
* [bending moment](bending-moment.md) - Bending moment per unit width in a sheet, obtained by integrating through-thickness stress; it governs loading, elastic unloading and springback.
* [bending strain distribution](bending-strain-distribution.md) - In sheet bending the axial strain is the mid-surface strain plus a linear bending term y/rho that varies through the thickness.
* [bottoming and coining](bottoming-and-coining.md) - Bending methods where the punch forces the sheet into the V-die walls (bottoming) or applies even higher force to compress and thin the bend (coining), reducing springback.
* [coining force](coining-force.md) - Localized compressive load applied across the bend, used to compensate springback in V-bending.
* [cold hole expansion](cold-hole-expansion.md) - Permanent enlargement of a fastener hole so the surrounding plastic zone creates beneficial compressive hoop stress.
* [compensation factor](compensation-factor.md) - A scalar multiplier applied to springback displacement in compensation, whose required value depends on material, geometry and process.
* [compensation strategy](compensation-strategy.md) - Rules defining which operations of a multistage stamping process are compensated and which springback results are used to do so.
* [compressive residual stress](compressive-residual-stress.md) - Residual stress in compression, intentionally induced to raise fatigue strength and stress corrosion resistance and to offset tensile stresses.
* [constant arc length bending](constant-arc-length-bending.md) - Theory stating that for an overbent bend line, the bend radius becomes smaller; the correct radius is computed from constant arc length bending.
* [cooling-induced residual stress](cooling-induced-residual-stress.md) - Non-uniform cooling from elevated temperature causes plastic flow at the surfaces and reverse residual stresses on final cool-down; phase transformations can superimpose volume-change stresses.
* [cover plate pressure](cover-plate-pressure.md) - Downward constraint pressure applied by a rigid cover plate bolted to the punch that restricts sheet flow and reduces springback of U-shaped parts.
* [curvature](curvature.md) - Curvature is the local measure of how strongly a sheet metal mid-line or surface bends, equal to the reciprocal of the osculating radius.
* [curving induced stretching of legs](curving-induced-stretching-of-legs.md) - Legs of a U channel stretched during roll forming tend to bow the finished channel downward, making curving toward the legs more difficult.
* [deformation-induced residual stress](deformation-induced-residual-stress.md) - Residual stresses created in workpieces by cold bulk metal forming and sheet metal forming, affecting part functional properties.
* [deformation pattern](deformation-pattern.md) - Classification of elastic-plastic stress states through the sheet thickness during bending with tension; six patterns with defined validity ranges are used.
* [die opening](die-opening.md) - Width of the die gap; a larger die opening enlarges the supporting flange area and changes springback.
* [die profile compensation](die-profile-compensation.md) - Offsetting die and punch molded surfaces opposite to the measured springback so the formed part springs back to the design shape.
* [die shape compensation](die-shape-compensation.md) - Modifying tool surfaces to offset predicted springback, with compensated CAD surfaces exported for tool machining.
* [die shoulder radius](die-shoulder-radius.md) - The bend radius at the die edge over which the strip bends, whose ratio to sheet thickness is a key springback parameter.
* [die surface compensation](die-surface-compensation.md) - Modifying die surface geometry opposite to the predicted springback so that the formed part meets the design shape.
* [displacement adjustment method](displacement-adjustment-method.md) - Displacement adjustment method is an iterative die/tool compensation approach that displaces the tool surface opposite to springback by a scaled shape deviation between target and springback geometry.
* [displacement adjustment](displacement-adjustment.md) - Compensation method that shifts die surface nodes opposite to the springback displacement and iterates until the formed part meets accuracy requirements.
* [displacement compatible spring forward method](displacement-compatible-spring-forward-method.md) - A two-step elastic finite element compensation approach combining a compatible stress state from the geometric deviation with the inverted internal stresses; it can address rotational degrees of freedom of springback.
* [draw bending](draw-bending.md) - Bending and unbending of sheet under tension as it is progressively drawn over a die radius, the basis of channel and top-hat forming.
* [elapsed-time dependency of springback](elapsed-time-dependency-of-springback.md) - Gradual increase of springback curvature after the part is removed from the dies, over weeks.
* [elastic bending](elastic-bending.md) - Linear elastic bending regime where moment is proportional to curvature with bending stiffness E' t^3/12.
* [elastic core](elastic-core.md) - Elastic zone near the neutral axis of a bend; its size grows with bend radius and yield stress and falls with modulus.
* [elastic-plastic bending moment](elastic-plastic-bending-moment.md) - Beam-theory model of sheet bending with plane sections and elastic-perfectly plastic material, giving moment-curvature relations and springback after unloading.
* [elastic-plastic constitutive model](elastic-plastic-constitutive-model.md) - Constitutive formulation representing elastic and plastic response, needed to predict springback but requiring small steps and 3-20 times more CPU than rigid-plastic.
* [elastic recovery](elastic-recovery.md) - The elastic part of the strain that is released when the load is removed, causing the bent part to change its angle and curvature.
* [elastic unloading](elastic-unloading.md) - Elastic reversal of stress and strain when load or bending moment is removed after plastic deformation, producing springback and residual stress.
* [elasticity](elasticity.md) - Elasticity in sheet metal forming: the reversible ability of metal to deform under load and return to its original shape when the load is released.
* [electromagnetic calibration](electromagnetic-calibration.md) - Electromagnetic forces applied after conventional forming to fill features, calibrate geometry or reduce springback.
* [end flare](end-flare.md) - End flare is the warping or distortion at the ends of a roll-formed profile that appears after cutting, caused by residual stresses from roll forming being released at cut-off.
* [equilibrium curvature](equilibrium-curvature.md) - The curvature a bar bends to when its restraining external torques are released and internal stresses redistribute.
* [excessive elastic strain](excessive-elastic-strain.md) - Unloading strain in excess of the linear elastic strain, caused by partial disappearance of dislocations during unloading.
* [expansion](expansion.md) - Diametral enlargement of an extruded tube over a 10 degree tapered mandrel so that it can be stacked with another tube for the next iteration.
* [false stretch](false-stretch.md) - Apparent stretch or wave in a panel may be caused by a true stretch located many inches away from the visible deformation.
* [flange pressure distribution](flange-pressure-distribution.md) - Distribution of contact pressure on the flange, which reveals how tension is transmitted and matches the die model accuracy.
* [flare after cutting to length](flare-after-cutting-to-length.md) - Flaring of entry and exit cross-sections of roll formed pieces after cutoff, caused by residual shear stress released at the cut.
* [flare](flare.md) - Flare is the spreading or distortion of the cut ends of a roll formed section caused by internal stresses that unbalance when the section is cut.
* [force descriptor method](force-descriptor-method.md) - Iterative die compensation method that applies the internal forces after forming, opposite in direction, to adjust the tool shape and reduce springback errors.
* [gardiner springback formula](gardiner-springback-formula.md) - Closed-form springback solution for elastic perfectly plastic materials, long used as a good approximation in metal forming.
* [Gardiner springback model](gardiner-springback-model.md) - Analytical springback relation for an elastic-perfectly plastic material, widely used as a first approximation.
* [grain direction in sheet forming](grain-direction-in-sheet-forming.md) - Sheet rolling direction relative to material grain has little effect on forming, but aligning grain with the part's surface grain looks better.
* [grinding residual stress](grinding-residual-stress.md) - Residual stress induced in the surface and sublayer of ground steel by the thermal and mechanical effects of grinding.
* [hat-shape bending](hat-shape-bending.md) - Bending of a sheet into a hat-shaped section, used as a benchmark for springback prediction with rim opening and wall warping measurements.
* [high strength low alloy steel](high-strength-low-alloy-steel.md) - Steels with alloying elements such as Cr, Cb, Mo, Ti, V and Zr to reach higher strength; they show greater springback and may need about 25 degrees overbend for a 90 degree bend.
* [holding-time dependency of springback](holding-time-dependency-of-springback.md) - Reduction of springback when the punch is held at bottom dead center before unloading.
* [hook geometry](hook-geometry.md) - Hook deflection Hb and bend radius Rb of a partially blanked hook, which depend on clearance and tool wear state.
* [hoop strain](hoop-strain.md) - Circumferential strain in a drawn cup; its compressive sign is necessary for flange wrinkling.
* [improved springback compensation strategy](improved-springback-compensation-strategy.md) - Compensation strategy that optimizes part position in every die by adapting tools to each incoming part, giving high accuracy but high computational effort.
* [inverse bending by inner rolls](inverse-bending-by-inner-rolls.md) - Method to prevent flare by bending the semiformed sheet transversely in the opposite direction with side inner rolls at a suitable stage.
* [iterative compensation](iterative-compensation.md) - Repeated tool correction using new simulations so that no compensation factor is needed and accuracy keeps improving.
* [k-factor](k-factor.md) - The K-factor is a dimensionless ratio locating the neutral axis within sheet thickness, used to compute bend allowance, setback and springback compensation.
* [large radius forming](large-radius-forming.md) - Forming very large bend radii is difficult because low outside-fiber stress makes springback dominant and small variations in thickness or properties strongly change the radius.
* [laser peening](laser-peening.md) - Shock-wave surface treatment using short intense laser pulses to induce deep compressive residual stresses.
* [last pass overbend](last-pass-overbend.md) - Overbending in the final pass to compensate springback so the product leaves the mill at its final shape, normally with a duplicate final pass.
* [local heating](local-heating.md) - Heating part of a profile cross-section during bending to lower flow stress locally and reduce warping and springback.
* [machining residual stress generation](machining-residual-stress-generation.md) - Residual stress produced at a machined surface by the mechanical action of the cutting tool, which dominates over thermal effects.
* [machining residual stress](machining-residual-stress.md) - Residual stresses and work hardened surface layers left by cutting operations such as milling, turning and grinding, depending on tool and cutting conditions.
* [macro residual stress](macro-residual-stress.md) - Residual stresses that vary over distances much larger than the grain size and govern engineering properties at the macro level.
* [maximum variation of curvature measure of surface deflection](maximum-variation-of-curvature-measure-of-surface-deflection.md) - Stoning-based measure of surface deflection proportional to H/L squared, where H is the maximum depth and L the length of the deflection.
* [micro residual stress](micro-residual-stress.md) - Micro residual stresses are self-equilibrating stresses acting between grains, inside grains, or at atomic scale, comprising Type II (grain-level) and Type III (intragranular) components.
* [minimum curving radius](minimum-curving-radius.md) - The smallest radius to which a roll formed product can be curved without harmful deformation, which depends on material, section shape and tooling and is usually established by test.
* [mode-coupling](mode-coupling.md) - Dynamic instability where two vibration modes of a system interact and exchange energy under friction, amplifying natural modes and producing squeal.
* [moment of inertia](moment-of-inertia.md) - Second moment of area of the cross-section; dome patterns raise it strongly, which drives the stiffness gain of structured sheet.
* [natural flow](natural-flow.md) - Material flow in roll forming where strip edges follow the path of least resistance, moving downhill with the pass line, producing minimum stress and strain.
* [necking degree](necking-degree.md) - Dimensionless index of periodic internal necking in multilayer sheets, defined from minimum and maximum internal layer thickness; 0.2 marks severe necking initiation.
* [neutral axis shift in magnesium bending](neutral-axis-shift-in-magnesium-bending.md) - Unlike aluminum and steel, magnesium shortens in bending because the neutral axis moves toward the tension side, which must be compensated in blank development.
* [neutral fiber](neutral-fiber.md) - Stress-free fiber in a bent sheet whose position shifts during forming and affects springback.
* [neutral plane](neutral-plane.md) - The through-thickness location where stress changes sign from compression to tension; its shift controls the stress distribution after bending.
* [nonuniform springback](nonuniform-springback.md) - Springback of transverse bends varies along the width and length of panels, with edges springing back more than the center, causing flare and cross-bow.
* [over bending](over-bending.md) - Compensation practice in which the sheet is bent beyond the target angle so that springback brings it to the desired shape.
* [overbending and bending back](overbending-and-bending-back.md) - Method to prevent cutoff end flare by overbending section corners before final forming and then bending them back to the required angle.
* [overbending factor](overbending-factor.md) - The multiplier applied to the intended deviation or springback to over-compensate tool geometry, whose required value varies across a product.
* [overbending](overbending.md) - Overbending is deliberately bending a section past its target angle so that springback brings it to the required final angle.
* [overforming](overforming.md) - Deliberately bending beyond target angle to compensate for springback, then correcting on final pass.
* [panel distortion](panel-distortion.md) - Unwanted warping of a sheet panel caused by uneven shrinkage or stretch from forming operations such as bead rolling.
* [partial cross-sectional heating](partial-cross-sectional-heating.md) - Partial cross-sectional heating heats one zone of a profile by induction while cooling another, creating a flow stress gradient that reduces springback and warping in three-roll push bending.
* [peak](peak.md) - A local high spot in a partly formed panel; it indicates the area around it needs more added area rather than kick shrinking.
* [plastic bending](plastic-bending.md) - Bending beyond elastic limit where moment-curvature relation transitions from elastic to fully plastic.
* [plate flexural rigidity](plate-flexural-rigidity.md) - Bending stiffness of a thin plate, combining elastic modulus, thickness and Poisson's ratio, governing resistance to wrinkling.
* [post-forming electro-plastic effect](post-forming-electro-plastic-effect.md) - Application of short high-current electrical pulses to an already formed sheet part (after forming, with the load released or held) to reduce residual internal stress and thereby springback.
* [post-weld heat treatment](post-weld-heat-treatment.md) - Heat treatment applied to welds to relax residual stress, relying on reduced yield stress and creep at elevated temperature.
* [pre bend condition](pre-bend-condition.md) - Residual stress already present in a strip from earlier bending increases springback compared with a flat sheet.
* [principal stress difference](principal-stress-difference.md) - Difference between outer and inner surface principal stresses through the sheet thickness; a larger difference drives larger elastic recovery and springback.
* [proof stress](proof-stress.md) - Proof stress is the stress that produces a specified small plastic strain, used as a yield measure when yield is not sharply defined.
* [pseudo-elastic modulus](pseudo-elastic-modulus.md) - Apparent slope of the unloading stress-strain curve at the start of unloading, which is lower than Young's modulus and depends on pre-strain.
* [punch angle](punch-angle.md) - Punch included angle is a major variable affecting springback; smaller punch angles increase springback.
* [punch height](punch-height.md) - Punch stroke depth in V-bending sets the gap between workpiece and die and the reversed bending zone; a suitable value is needed to reach the required angle.
* [punch travel](punch-travel.md) - Vertical displacement of the punch during bending, identified as the dominant process parameter affecting springback in air V-die bending.
* [quenching residual stress](quenching-residual-stress.md) - First kind residual stresses produced when a hot metal is rapidly cooled; thermal gradients cause plastic deformation that leaves residual stress after temperature equalises.
* [radial strain](radial-strain.md) - Strain in the radial direction of the blank flange, used with hoop strain to detect wrinkling onset.
* [radius of curvature](radius-of-curvature.md) - Radius of the bent sheet, loaded (Ri) and after unloading (Rf); the change between them drives springback.
* [residual bending moment](residual-bending-moment.md) - Bending moments left in the spinning blank flange by roller contact; their build-up between passes drives wrinkling instability.
* [residual differential strain model](residual-differential-strain-model.md) - Analytical springback model based on differences in residual strain between outer and inner surfaces after elastic recovery, requiring only surface stress states.
* [residual differential strain](residual-differential-strain.md) - Springback measure defined as the drop in strain difference between outer and inner surfaces of the sheet from the loaded to the unloaded state, requiring only surface stress states.
* [residual stress effect on toughness](residual-stress-effect-on-toughness.md) - Residual stresses shift the Charpy ductile-brittle transition behaviour; the effect depends on steel grade and cold-work level, and cutting test pieces alters the stresses being measured.
* [residual stress of the first kind](residual-stress-of-the-first-kind.md) - Macro residual stresses that are nearly homogeneous over several grains and in equilibrium over the whole body; also called macro residual stresses.
* [residual stress of the second kind](residual-stress-of-the-second-kind.md) - Residual stresses nearly homogeneous within one grain and equilibrated across several grains, arising from grain-to-grain anisotropy or phase differences.
* [residual stress of the third kind](residual-stress-of-the-third-kind.md) - Submicroscopic residual stresses within grains, associated with lattice imperfections such as dislocations; they produce no macroscopic dimensional change.
* [residual stress release after trimming](residual-stress-release-after-trimming.md) - Residual stresses from localized tool action relax on trimming, distorting the part; the effect falls as forming temperature rises.
* [residual stress relief](residual-stress-relief.md) - Gradual or in-service release of residual stresses, which can change component shape and fit over time.
* [residual stress](residual-stress.md) - Residual stress is the self-equilibrating internal stress that remains in a body or formed part after external loads (except gravity) are removed, arising from non-uniform elastic or plastic deformation, thermal effects or phase transformation.
* [reverse bending yielding](reverse-bending-yielding.md) - Softening effect where a previously bent sheet yields again at about half the initial yield moment on reverse bending.
* [rigid body translation](rigid-body-translation.md) - Accumulated translation of the sheet between successive stages in multi-pass SPIF, producing stepped features if not compensated.
* [sag resistance](sag-resistance.md) - Ability of a spring steel to keep its load or height over time under sustained or cyclic stress below yield, critical for automotive suspension springs.
* [Searle's parameter](searle-s-parameter.md) - Dimensionless parameter characterising the cross-section shape of a bent strip and the transition between plane stress and plane strain.
* [secondary bent-up region](secondary-bent-up-region.md) - Region of a V-die bent part that bends in the opposite direction to the main bend and can reverse springback.
* [seesaw method](seesaw-method.md) - A checking routine in which the panel is compared against the buck, and the edge height is measured against the required drop, then shrinking and stretching are alternated over successive cycles.
* [setback](setback.md) - The distance from the mold line to the bend tangent line, used to compute flat lengths for open and closed bends with angles other than 90 degrees.
* [shear center](shear-center.md) - Point in a cross-section through which transverse loads must act to produce no twist; offset from the force axis causes torsion and warping.
* [sheet orientation for springback control](sheet-orientation-for-springback-control.md) - Practice of cutting the blank relative to the rolling direction to reduce springback in anisotropic high strength steel.
* [sheet tension](sheet-tension.md) - Sheet tension is the in-plane tensile force per unit width applied to sheet during bending and forming, which strongly reduces springback as it approaches the yield tension.
* [shot peening](shot-peening.md) - Shot peening is a surface cold-working treatment that bombards a part with hard shot to induce beneficial compressive residual stress and improve fatigue and stress corrosion resistance.
* [shrink fit](shrink-fit.md) - Assembly of an insert into a ring with interference, producing hoop residual stresses of opposite sign in insert and ring, as in shrink-fitted inserted dies.
* [sidewall curl](sidewall-curl.md) - Sidewall curl is the curvature of a drawn channel or top-hat sidewall caused by uneven stress through the sheet thickness during draw-bending and unbending.
* [sine law thickness relation](sine-law-thickness-relation.md) - Empirical geometric rule that estimates the final wall thickness of an incrementally formed inclined wall from the initial thickness and the semi-cone angle.
* [smooth displacement adjustment method](smooth-displacement-adjustment-method.md) - Extension of the displacement adjustment method that fits the discrete shape modification field with a smooth polynomial function so it can be applied to any mesh or CAD geometry.
* [spring-back](spring-back.md) - Elastic recovery of a formed sheet after the forming load is removed, changing the final shape and bend angle so it must be compensated.
* [spring forward method](spring-forward-method.md) - A stress-based compensation method that imposes inverted internal stresses from the formed state onto the target geometry to obtain an updated die geometry.
* [spring-go](spring-go.md) - Opposite of springback in V-bending where the bent angle ends up smaller than required, caused by a too-large punch height.
* [spring steel](spring-steel.md) - High-strength steel used for metallic springs, characterised by very high tensile strength and therefore large elastic bending fractions.
* [springback angle](springback-angle.md) - Difference between the workpiece semi-cone angle and the mandrel semi-cone angle after spinning.
* [springback compensation](springback-compensation.md) - Modifying forming tool or die geometry (and possibly blank or process variables) opposite to predicted springback so the formed part matches the target geometry after elastic recovery.
* [springback factor](springback-factor.md) - Springback factor K is a dimensionless ratio of initial to final bend angle (or radii) that quantifies how much a sheet metal bend springs back after forming.
* [springback in magnesium cold forming](springback-in-magnesium-cold-forming.md) - Cold-formed magnesium springs back substantially, and springback decreases as temperature rises.
* [springback parameter](springback-parameter.md) - Dimensionless ratio of the outer-surface maximum bending strain to the yield strain, used to classify whether the outer surface is elastic or plastic during bending.
* [springback ratio relation for bending](springback-ratio-relation-for-bending.md) - Empirical relation between initial and final bend radii for a sheet of thickness T, yield Y and modulus E, used to estimate springback.
* [springback ratio](springback-ratio.md) - Springback ratio is the die radius divided by the final radius after unloading, Ro/Rf, used as the measure of springback in bending.
* [springback residual](springback-residual.md) - Material elasticity causes a formed sheet to partly return toward its original shape after bending, so the radius must be set by trial and error.
* [springback tester](springback-tester.md) - Test bending a thin strip 180 degrees over a mandrel and measuring springback angle to estimate yield strength.
* [springback](springback.md) - Elastic recovery of a formed sheet or part after forming loads and tools are released, which changes the final shape and must be predicted and compensated.
* [springforward](springforward.md) - Springforward is a shape deviation in which the formed part moves beyond the intended geometry, appearing as negative springback where the formed angle overshoots the target.
* [stiffness of sheet metal part](stiffness-of-sheet-metal-part.md) - Geometric and structural stiffness of a panel governs whether its springback is symmetric and stable; flat, low-stiffness panels are prone to asymmetric behaviour.
* [stiffness](stiffness.md) - Resistance to elastic deformation, defined as force divided by displacement; for three-point bending it increases with moment of inertia.
* [straightening](straightening.md) - Straightening corrects camber, bow and twist in roll formed product by deliberately overbending or overtwisting it after the last forming pass so that springback leaves it straight.
* [stress free fiber](stress-free-fiber.md) - The fiber in a bent cross-section with zero longitudinal stress; its position shifts toward the compressive zone when part of the section is softened, linking to warping.
* [stress relaxation](stress-relaxation.md) - Stress relaxation is the decay of stress in a component or deformed material held at constant strain or displacement, driven mainly by creep, dislocation rearrangement, or elastic release after material removal.
* [stress relief stretching](stress-relief-stretching.md) - Uniaxial stretching of plate after heat treatment to level residual stress by plastic extension.
* [stretch-bending model](stretch-bending-model.md) - Analytical bar model of stretch-bending forming with an elasto-plastic material law and uniform stress profile along the bar, used to study springback and compensation.
* [stretcher leveling](stretcher-leveling.md) - Stretcher leveling is a straightening method that grips sheet and stretches it until the desired flatness is reached, and it also serves as a mechanical stress relief using a small uniform plastic extension.
* [surface controlled overbending](surface-controlled-overbending.md) - Surface controlled overbending is a springback compensation method that fits parametric control surfaces to reference and springback shapes and transforms tools or CAD geometry through the resulting transformation surface.
* [surface deflection](surface-deflection.md) - Small waviness-type shape error in stamped automotive panels after springback that degrades visual appearance; detected and quantified by stoning simulation and curvature analysis.
* [symmetric compensation of quasi-symmetric parts](symmetric-compensation-of-quasi-symmetric-parts.md) - Compensating a slightly asymmetric part using the averaged springback of both halves, with residual asymmetry corrected from physical trials.
* [tensile residual stress](tensile-residual-stress.md) - Residual stress in tension that reduces fatigue strength and promotes cracking and stress corrosion cracking.
* [tension force](tension-force.md) - In-plane tensile load on the sheet during forming that reduces springback and changes the optimal forming radius and compensation factor.
* [thermal distortion](thermal-distortion.md) - Shape change of a sheet caused by weld-induced temperature fields, eigenstrain and shrinkage.
* [thermal residual stress](thermal-residual-stress.md) - Residual stress arising from temperature gradients during rapid cooling such as quenching, with a tensile exterior and compressive interior.
* [three-point bending](three-point-bending.md) - Three-point bending is a test and forming set-up in which a central punch loads a sheet or beam supported by two outer dies or rollers, used to measure springback and elastic recovery.
* [through-thickness residual stress](through-thickness-residual-stress.md) - Residual stress varying across sheet thickness after forming, arising from non-homogeneous through-thickness plastic strain and governing springback.
* [titanium springback](titanium-springback.md) - Titanium and its alloys spring back more than ferrous alloys of equal strength, and cold-formed titanium needs overforming or hot sizing to compensate.
* [tool compensation](tool-compensation.md) - Deliberately changing the forming tool geometry away from the desired part shape so that the sprung-back part matches the desired shape.
* [tool path compensation](toolpath-compensation.md) - Adjusting the programmed tool path to offset springback and dimensional errors in incremental forming so the formed part matches target geometry.
* [tuck shrinking](tuck-shrinking.md) - A manual shrinking method that uses a simple two-pronged fork tool to gather metal into a tuck, and is often a better approach than other shrinking methods.
* [twist](twist.md) - Twist is the rotation of a formed part's cross sections relative to each other along its length axis, arising from torsion couples, unequal strip lengths, or excessive forming pressure.
* [twisting](twisting.md) - Global torsional springback of a panel in one direction, typically unstable when it arises from small process asymmetries.
* [type-1 residual stress](type-1-residual-stress.md) - Macro-residual stress spanning many grains; its relaxation changes macroscopic dimensions. Produced by processes causing inhomogeneous strain distribution.
* [type-2 residual stress](type-2-residual-stress.md) - Micro-residual stress within a single grain, notably produced by martensitic transformation because martensite occupies a larger volume than austenite.
* [type-3 residual stress](type-3-residual-stress.md) - Sub-micro residual stress acting over a few atomic distances, caused by crystal defects such as vacancies and dislocations.
* [unbending strain](unbending-strain.md) - A strain state variable computed from the change in element curvature relative to its maximum past curvature, indicating movement of material over a tool radius.
* [unloading behaviour](unloading-behaviour.md) - Stress-strain response of a sheet during unloading and reverse compression, which governs springback and differs from the reloading curve.
* [unloading elastic modulus](unloading-elastic-modulus.md) - The elastic modulus governing the unloading response of sheet material, used as an input for springback prediction because unloading behaviour differs from loading.
* [unstable springback](unstable-springback.md) - Springback that varies strongly with process parameter scatter, typically asymmetric and bistable, making compensation infeasible.
* [V-bending](v-bending.md) - V-bending is a simple sheet bending operation in which a V-shaped punch forces sheet into a V-shaped die groove to a set angle, with springback observed after unloading.
* [v-die bending](v-die-bending.md) - V-die bending forms a sheet over a V-shaped die with a punch, where secondary bent-up regions can cause reverse springback.
* [warping in profile bending](warping-in-profile-bending.md) - Geometric deviation (twist about the longitudinal axis) of asymmetric profiles bent by kinematic bending, caused by the offset between force application axis and shear center.
* [welding residual stress](welding-residual-stress.md) - Residual stresses and distortion produced by the localized thermal excursions of welding, often causing cracking and premature failure of welded structures.
* [yield strength reduction by residual stress](yield-strength-reduction-by-residual-stress.md) - Residual stresses lower the apparent uniaxial yield strength of a body regardless of their sign, because prestrained regions yield early, while modulus, tensile strength and ductility are essentially unchanged.
* [young modulus](young-modulus.md) - Ratio of equivalent stress to strain in the elastic phase; governs springback but not forming behaviour.
