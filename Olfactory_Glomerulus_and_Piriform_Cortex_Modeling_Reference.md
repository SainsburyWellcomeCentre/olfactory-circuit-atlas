# Mouse olfactory glomerulus → piriform cortex
## Physiological and computational reference for odor coding, learning and sleep

**Version:** 1.5 · 1 January 2027  

## Contents

- [Overview](#overview)
- [Reading the detailed sections](#reading-the-detailed-sections)

1. [System map and anatomical scale](#1-system-map-and-anatomical-scale)
2. [Olfactory glomerular cell catalogue](#2-olfactory-glomerular-cell-catalogue)
3. [Glomerular and bulbar connection catalogue](#3-glomerular-and-bulbar-connection-catalogue)
4. [Transfer from bulb to piriform cortex](#4-transfer-from-bulb-to-piriform-cortex)
5. [Piriform cell catalogue](#5-piriform-cell-catalogue)
6. [Piriform connection catalogue](#6-piriform-connection-catalogue)
7. [Odor encoding, learning and state physiology](#7-odor-encoding-learning-and-state-physiology)
8. [Parameter dictionary and initial numerical priors](#8-parameter-dictionary-and-initial-numerical-priors)
9. [Published models and code inventory](#9-published-models-and-code-inventory)
10. [Scaling, validation and research hypotheses](#10-scaling-validation-and-research-hypotheses)
11. [Linked bibliography](#11-linked-bibliography)

---

# Overview

## The circuit

Olfactory sensory neurons (OSNs) that express the same receptor converge on the same few glomeruli in the olfactory bulb. Mitral and tufted cells (MCs and TCs) each take input from one glomerulus and project directly to the piriform cortex, with no thalamic relay on the way. The bulb therefore keeps receptor identity spatially separate, and the cortex discards that map. Each glomerulus projects diffusely [C08][], and cortical neurons respond to combinations of glomeruli [C07][].

Differences from sensory neocortex:

- **Parallel input channels.** Local bulb circuits control gain and timing within and between glomeruli.
- **Dendrites that release transmitter.** MC and TC dendrites excite granule cells, which inhibit the same dendrites back [G18][] (rat) [G31][] (rat).
- **Three cortical layers with extensive recurrent excitation.** Piriform is often modeled as an autoassociative network.

![Schematic of the main cell types by layer. In the bulb, sensory neurons excite external tufted, periglomerular, short-axon and mitral cells. External tufted cells excite mitral, tufted, periglomerular and short-axon cells. Periglomerular cells inhibit mitral and tufted cells, and short-axon cells inhibit external tufted cells. Mitral cells excite parvalbumin interneurons and granule cells, which inhibit them in return. Mitral and tufted axons run in the lateral olfactory tract to layer 1a, exciting semilunar cells, superficial pyramidal cells and layer 1a interneurons, which inhibit both principal cells. Semilunar cells excite superficial pyramidal cells. Superficial pyramidal cells excite each other. Both excite layer 3 interneurons, which inhibit them. Pyramidal axons return to the bulb and excite granule cells and deep short-axon cells, which inhibit granule cells.](docs/figures/pathway.svg)

*Schematic, drawn by layer. OSN, sensory neuron (cell bodies in the nose); SAC, short-axon cell; ET, external tufted; PG, periglomerular; PV, parvalbumin interneuron; dSAC, deep short-axon cell; HZ and NG, horizontal and neurogliaform cells; SL, semilunar; SP, superficial pyramidal; fMP and rMP, fast- and regular-spiking multipolar cells; LOT, lateral olfactory tract. Deep pyramidal cells, neuromodulatory inputs and many weaker or disputed connections are left out; [3.1](#31-directed-connections) and [6.1](#61-directed-matrix) list them all.*

## The olfactory bulb

**Excitation reaches mitral cells by two routes.** OSNs contact MCs directly, and they also drive ET cells, which burst and excite the MCs of the same glomerulus. In paired recordings the nerve-evoked current in ET cells is larger but brief (peak 3.0 against 0.9 nA), while the MC current carries about four times the charge (120.5 against 29.3 pC) [G33][]. A single ET cell can trigger a population burst in MCs [G12][]. The weight of the direct route is [disputed](#where-the-evidence-disagrees).

**Glomerular inhibition has two main sources.**
- *PG cells* act within one glomerulus. Of the GAD65-positive ones, 33% are driven directly by OSNs and 67% mainly through ET cells [G07][]. The calretinin-positive type is the most numerous but fires at most one spike and receives little input [G17][].
- *Superficial SACs* release GABA and dopamine and connect glomeruli, some reaching 5 to 12 and others far more [G15][]. They act strongly on ET cells [G16][] and reduce transmitter release from OSN terminals [G20][].

**Deeper inhibition comes from granule and PV cells.** Granule cells number about a million per bulb against roughly 33,000 MCs [G05][], but nearby pairs are rarely connected: MC to GC in 2 of 50 pairs. PV cells are densely connected: MC to PV in 34 of 59 pairs. They are broadly tuned and scale MC responses without changing odor preference [G24][].

**MCs and TCs are separate output channels.** TCs are about twice as excitable [G08][], respond earlier (108 against 252 ms for one odor) and at lower concentrations. In the same tracing study, TC axons stopped in anterior areas, including anterior piriform, while MC axons also reached posterior piriform [G36][].

## The piriform cortex

**Afferent and associational inputs are layered.** Bulb axons travel in the lateral olfactory tract (LOT) and end only in layer 1a, on distal apical dendrites. Input from other cortical cells ends in layer 1b and around the basal dendrites. In slices the two can be stimulated separately.

**Two principal cell types sit in layer 2, along a gradient.**

| Property | Semilunar (SL) | Superficial pyramidal (SP) |
|---|---|---|
| Position and dendrites | Layer 2a; almost no basal dendrites | Layer 2b; large basal tree |
| Single LOT fiber EPSC [C01][] | 70.7 pA | 19.4 pA |
| Total associational input [C01][] | Weak: about 6% of that in SP | Strong |
| LOT paired-pulse ratio, 50 ms [C02][] | 1.18 | 3.66 |
| Firing [C02][] | Regular, strong afterhyperpolarization | Initial burst |
| Output within cortex [C11][] | To pyramidal cells and layer 3 interneurons; none detected to other SL cells | Recurrent, over millimeters [C04][] |

The serial view is that SL cells collect bulb input and pass it to SP cells. Recordings in awake mice favor parallel processing: suppressing SL cells left pyramidal odor responses unchanged and both types responded at similar latencies [C18][].

**Recurrence is sparse per pair and large in total.** Under 1% of pyramidal pairs are connected, but each cell is estimated to receive at least 2,000 recurrent inputs [C04][]. That figure assumes a million pyramidal cells. A later count gives about 500,000 neurons of all types per hemisphere [C17][], so the estimate is an order of magnitude.

**Inhibition has an early and a late phase.** Bulb axons recruit layer 1a interneurons (HZ cells first, then facilitating NG cells), which inhibit distal dendrites. Principal cells then recruit layer 3 fast-spiking cells, which inhibit the soma; 17 of 53 nearby pairs were connected [C03][] [C05][]. In awake mice this feedback phase truncates the cortical response shortly after inhalation [S04][].

**Other inputs differ along the cortex.** The anterior olfactory nucleus excites anterior but not posterior piriform [C26][]. Lateral entorhinal cortex contacts SP, deep pyramidal and PV cells [C25][].

**Feedback to the bulb is mostly indirect.** Piriform axons excite granule cells but prefer deep SACs, which inhibit granule cells. MCs get no detectable direct excitation. The net effect on MCs can go either way, and is stronger on odor responses than on baseline firing [G22][].

## Coding, learning and sleep

- **Identity is carried by which cells respond.** One odor activates 3 to 15% of piriform cells, with no spatial clustering [C14][]. In awake mice, intensity appears in the synchrony of the response, not in total spike count [S05][].
- **Recurrence stabilizes the code.** Blocking recurrent output makes cortical responses more concentration-dependent [S04][]. Under ketamine/xylazine, bulb responses degrade while cortical ones hold, provided recurrent connections are intact [S10][].
- **The code drifts.** Responses rotate by about 1.3° per day, and only 6.6% of single-cell responses survive 32 days [S13][].
- **Activity follows breathing.** MC and TC spikes lock to the sniff [G32][], and piriform gamma (30 to 60 Hz) follows each inhalation [S06][]. Align data to inhalation.
- **Plasticity sits mainly in associational synapses.** LOT synapses support NMDA-dependent potentiation only in a brief early window, while associational ones keep it into adulthood [S09][] (rat). Acetylcholine suppresses associational far more than afferent transmission: 68.7% against 8.2% with carbachol [S07][] (rat).
- **Sleep data are mostly from rats.** In slow-wave sleep the piriform produces sharp waves that engage associational synapses and reach the bulb [S01][] (rat). Imposed replay in that state strengthens an odor-like memory [S15][] (rat). The one mouse sharp-wave study here used urethane [S02][]. Spontaneous replay of odor content has not been shown by the sources in this atlas.

## Where the evidence disagrees

| Open question | The positions | What to do about it |
|---|---|---|
| Do OSNs drive MCs directly? | Yes, with a substantial current [G33][]; or mostly through a multistep route, because gap junctions shunt the direct input [G26][] | Include both routes and vary their balance |
| Do SACs inhibit MCs and TCs directly? | Yes, with a short, direct latency of 2.4 ms in 8 cells [G40][]; no GABA current in 5 of 6 MCs, in another mouse line [G20][] | Treat as optional, and test both |
| Are SACs electrically coupled to ET cells? | Yes [G16][]; negligible [G40][] | Do not assume coupling |
| Are ET cells purely local? | Usually modeled that way, but traced cells at that border reached anterior piriform [G36][] | State your definition of ET |
| What is the input resistance of an SL cell? | 221, 374 or 403 MΩ, depending on the study [C01][] [C21][] [C20][] | Fit to one study; do not average |
| Do piriform dendrites support NMDA spikes? | Not seen [C15][] (rat); seen [C16][] (rat) | Compare linear and nonlinear dendrites |

## Before you use a number

- **Check age.** Most slice values come from juveniles: [C01][] and [C05][] used days 18 to 25, and [G08][] days 13 to 20. Sister-MC coupling was weaker at six weeks than at two to three, though from only four older pairs [G38][].
- **Check species.** The OSN release probability of about 0.77 [G11][] (rat) and the cholinergic effects above are rat values. No mouse value has been found for either.
- **Check the error type.** Some papers report SD and others SEM. Section [2.2](#22-mitral-versus-projecting-tufted-properties) uses SD and section [5.1](#51-excitatory-cell-types) uses SEM.
- **Check the denominator.** "17.4% of SP cells responded to SL activation" [C11][] means light on a labeled population. It is not a pair connection probability.
- **Check the protocol.** A minimal-stimulation EPSC, a quantal EPSC and a compound EPSC differ by orders of magnitude.
- **Remember the clamp.** Somatic currents understate distal synapses. Do not enter them as local conductances.
- **Read the evidence letter.** E is experimental, D derived, M from a model, P proposed for modeling and U unknown. P values are choices, not data.

## Main gaps

Of the 63 connections listed here, 53 are supported by a source we checked, 7 partly, and 3 have no source. Missing:

- connection probabilities between SP and deep pyramidal cells, in either direction;
- counts of each PG, SAC and piriform interneuron subtype;
- OSN release probability in mouse;
- how synapses and intrinsic properties change between waking, non-REM and REM sleep;
- natural-sleep sharp waves in mouse, resolved by cell type.

## Where to start

| Project | Sections | First papers |
|---|---|---|
| Bulb slice physiology | [2](#2-olfactory-glomerular-cell-catalogue) and [3](#3-glomerular-and-bulbar-connection-catalogue) | [G19][] (review), [G08][], [G33][], [G24][] |
| Piriform slice physiology | [5](#5-piriform-cell-catalogue) and [6](#6-piriform-connection-catalogue) | [C01][], [C05][], [C04][], [C11][] |
| Odor coding in vivo | [4](#4-transfer-from-bulb-to-piriform-cortex) and [7.1](#71-stimulus-and-coding-parameterization) | [S05][], [S04][], [C18][], [G32][] |
| Learning and plasticity | [7.2](#72-plasticity-and-learning) | [S09][] (rat), [S13][], [S10][], [S12][] |
| Sleep and oscillations | [7.3](#73-wake-nremsws-rem-and-oscillations) | [S03][] (review), [S01][] (rat), [S06][] |
| Network modeling | [8](#8-parameter-dictionary-and-initial-numerical-priors), [9](#9-published-models-and-code-inventory) and [10](#10-scaling-validation-and-research-hypotheses) | [M10][], then [M03][] for the bulb |

# Reading the detailed sections

## How to use this reference

**Scope:** mouse main olfactory epithelium (MOE), main olfactory bulb (MOB) glomerular layer and necessary deep/feedback circuits, anterior (aPCx) and posterior piriform cortex (pPCx). Rat and juvenile slice findings are distinguished from adult mouse findings. This is a research notebook, not a complete connectome or validated network parameter file.

- **E** = experimental finding, **D** = arithmetic derivative of published values, **M** = published model parameter, **P** = proposed modeling prior/sensitivity range (not a measurement), **U** = unavailable or insufficiently constrained by the sources consulted.
- Numbers depend on age, strain, preparation, temperature, recording mode, stimulation, holding potential, junction potential and brain state. Record these when importing parameters. SEM is not the cell-to-cell SD.
- Cell pairs, boutons, synaptic contacts, release sites, functional inputs, glomerular channels and optogenetically responsive cells have different denominators. Do not equate them.
- [G01][], [C01][], [S01][] (rat) etc. link to papers; [M01][] etc. link to ModelDB archives. References are linked at the end. An experimental finding does not automatically establish a numerical model parameter. Unsourced numerical choices are marked P, not represented as experimental values.
- **(rat)** after a citation means that source is a rat study. Mouse values take priority; a rat value stands alone only where no mouse value has been found.
- Most slice values come from juvenile mice: [G08][] at postnatal days (P) 13–20, [C01][] and [C05][] P18–25, [C11][] P21–28, [C03][] P14–25. None of these is adult.
- For NetPyNE/NEURON, start with [G08][], [C01][], [C02][], [C03][], [C04][], [M01][], [M02][], [M03][], [M04][], [M05][], [M07][] and [S01][] (rat).

## Abbreviations

| Short form | Meaning |
|---|---|
| OB, MOB, MOE | Olfactory bulb, main olfactory bulb, main olfactory epithelium |
| PCx, aPCx, pPCx | Piriform cortex, its anterior part, its posterior part |
| AON, LEC, LC, BF | Anterior olfactory nucleus, lateral entorhinal cortex, locus coeruleus, basal forebrain |
| ONL, GL, EPL, MCL, IPL, GCL | Bulb layers from the surface inwards: olfactory nerve, glomerular, external plexiform, mitral cell, internal plexiform, granule cell |
| L1a, L1b, L2a, L2b, L3 | Piriform layers from the surface inwards (also written Ia, Ib, II, III) |
| OSN, OR | Olfactory sensory neuron, odorant receptor |
| MC, TC, M/T | Mitral cell, tufted cell, either |
| sTC, mTC, iTC, ET | Superficial, middle, internal and external tufted cell |
| JG, PG, SAC (sSAC, dSAC), GC | Juxtaglomerular, periglomerular, short-axon (superficial, deep) and granule cell |
| SL, SP, DP | Semilunar, superficial pyramidal and deep pyramidal cell |
| HZ, NG, BT, fMP, rMP | Horizontal, neurogliaform, bitufted, fast-spiking multipolar and regular-spiking multipolar interneuron |
| PV, SST or SOM, VIP, CR, CB | Parvalbumin, somatostatin, vasoactive intestinal peptide, calretinin, calbindin |
| LOT | Lateral olfactory tract, the bulb's output fibers to cortex |
| FF, FB, E, I | Feedforward, feedback, excitatory, inhibitory (E alone in an evidence column means experimental) |
| EPSC, IPSC, EPSP, PPR | Excitatory and inhibitory postsynaptic current, excitatory postsynaptic potential, paired-pulse ratio |
| Rin, tau, Vrest, AP, AHP, ADP | Input resistance, membrane time constant, resting potential, action potential, afterhyperpolarization, afterdepolarization |
| Pr, STP, LTP, STDP | Release probability, short-term plasticity, long-term potentiation, spike-timing-dependent plasticity |
| ACh, NE, DA, 5-HT | Acetylcholine, norepinephrine, dopamine, serotonin |
| SWS, NREM, REM, LFP, CSD | Slow-wave sleep, non-REM sleep, rapid-eye-movement sleep, local field potential, current source density |
| P14, P56 | Postnatal day 14, 56 (P alone in an evidence column means proposed) |

---

# 1. System map and anatomical scale

## 1.1 Functional architecture

    MOE OSNs (OR-specific) ─┬─ AMPA/NMDA → mitral/projecting tufted (MC/TC)
                           ├─ AMPA/NMDA → external tufted (ET) → MC/TC
                           └─ AMPA/NMDA → PG-ON
    ET → PG-ET; PG ─ GABA-A ┤ ET and MC/TC
    PG, dopaminergic SAC ─ GABA-B / D2 ┤ OSN terminals
    ET → SAC; SAC ─ GABA / dopamine → interglomerular control (electrical coupling: see 3.1)
    MC/TC lateral dendrite ⇄ granule cell spine (glutamate/GABA)
    MC/TC ⇄ EPL interneurons
    MC/TC axon → LOT → PCx L1a → SL / SP / DP, and L1a interneurons
    L1a HZ and NG neurons ─ GABA ┤ distal principal cell dendrites
    SL → SP and DP → recurrent excitatory network → feedback interneurons
    Deep interneurons ─ GABA ┤ principal cells (soma & dendrites)
    PCx pyramidal cells → bulb GCs/deep SACs (centrifugal feedback)

ET cells and superficial **projecting** tufted cells are treated as separate populations, but the border is not clean: [G36][] traced axons of tufted cells at the GL/EPL border to anterior olfactory cortex. Cortical feedback targets include deep short-axon cells distinct from superficial DAT+ short-axon cells. Above is a motif map, not a complete graph. Glomerular circuitry shapes gain and timing; cortex recurrent excitation amplifies early input and recruits feedback inhibition. [G04][] [G09][] (rat) [G12][] [G16][] [G19][] [C03][] [C04][] [C05][] [C08][] [S04][]

## 1.2 Anatomical scale and numerical anchors

| Quantity | Value and status | Qualification / source |
|---|---|---|
| Mouse intact odorant receptor genes | 1,141 (E) | OR repertoire, not number of anatomically segmented glomeruli. [G01][] |
| Classic estimate of glomeruli | 1,810 ± 41 per mouse bulb (E) | Stereological estimate, 1988. [G02][] |
| Updated mouse glomerular count | Median 2,851 per bulb at P56 (E) | Direct serial two-photon tomography, 4 P56 bulbs within 12 bulbs across 3 ages; 33,137 segmented objects in total; 2.50 glomeruli per intact OR gene per bulb. This ratio does not establish 2.50 unique functional channels per OR. [G01][] |
| Effective glomerular diameter | 18.52–158.28 µm for all measured objects; median adult volume ~244,504 µm³ (E); equivalent spherical diameter ~77.6 µm (D) | Large interglomerular variation; estimate a volume distribution. [G01][] |
| OR-specific OSN abundance | 17-fold range across 11 OR genes (E) | Receptor-specific abundance correlates with total glom volume. [G03][] |
| OSN axons per glomerulus | **Unverified:** ~11,000 axons and ~18 synaptic contacts per axon; do not use, or multiply them | Repeated in [G33][] from older citations, but the two rat papers it cites do not contain them. [G23][] (rat) quotes 25,000 axons from a 1949 study and measures 8.1 varicosities and boutons per axon; Klenoff & Greer (1998, rat) count 27 branch points and varicosities per adult axon. |
| Mitral cells per adult mouse OB | ~33,000 (E) | Cell-specific marker counts. [G05][] |
| Granule cells per adult mouse OB | ~1 million (E) | Not GL-resident; shared deep bulb circuit. [G05][] |
| MC/glom derived from aggregate counts | 33,000/2,851 ≈ 11.6; /1,810 ≈ 18.2 (D) | Illustrative ratios across studies, not direct single-glomerulus count or fixed convergence. [G01][] [G02][] [G05][] |
| JG/EPL cells per glomerulus | 279.1 ± 11.7 NeuN+ GL; 49 ± 3.8 NeuN+ EPL (E, rat slice study, 206 glomeruli) | GL undercount due to NeuN labeling; EPL includes non-TC interneurons. Do not transfer directly to adult mouse. [G06][] (rat) |
| Glom field model module | 230 PG + 50 ET + 50 TC + 10 MC (M) | Rat slice-based model, with no separate SAC population. [G06][] |
| PCx total neurons | ~500,000 per hemisphere (E, 3 mice) | [C17][]. The earlier **preprint** of the same counts gives ~532,000: 277,643 ± 16,208 anterior and 254,948 ± 14,303 posterior [X01][]. Whole PCx ≠ aPCx ≠ pyramidal neurons. |
| Bilateral PCx total | ~1 million (E); ~1.06 million by doubling the preprint estimate (D) | [C17][] [X01][]. Not 1 million pyramidal cells per hemisphere. Franks et al. assumed 1 million excitatory neurons in their extrapolation, rather than directly counting them [C04][]. |
| Bulbar convergence onto PCx principal cell | ~200 responsive glomerular channels (one estimate) | Extrapolated by Davison & Ehlers [C07][]. Franks et al. [C04][] cite that paper for their ~200 afferent inputs, so this is one estimate, not two. They also quote about 5 contacts per afferent axon from earlier work. See section 4. |
| Recurrent excitatory input per PCx pyramid | ≥~2,000 inferred under Franks et al. assumptions; pair p < 1% (estimate) | Broad millimeter-scale connections; depends on cell total, viral coverage and assumptions. [C04][] |

## 1.3 Layer/geometry map

| Layer | Anatomical components and model implications |
|---|---|
| OB ONL | OR-specific sensory axons entering glomerular neuropil |
| OB GL | OSN boutons; M/T apical tufts; ET, PG and SAC cells; distinguish sensory axodendritic and dendrodendritic domains |
| OB superficial/deep EPL | Lateral dendrites of TC/MC, GC spines, local EPL interneurons; distance and arbor overlap govern contacts |
| OB MCL | Mitral somata; apical trunk length; axon leaves into LOT |
| OB IPL | Fibers, intrabulbar connections, deep interneurons |
| OB GCL | Granule somata/proximal dendrites, dSACs, centrifugal fibers |
| PCx L1a | Distal apical LOT input, HZ and NG interneurons |
| PCx L1b | Proximal associational/commissural dendrites and fibers |
| PCx L2a | SL-dominated principal cell somata; mixed intermediate phenotypes |
| PCx L2b | SP-dominated principal somata and recurrent/perisomatic circuitry |
| PCx L3 | Deep pyramidal cells, interneuron diversity, basal dendrites |
| Endopiriform/adjacent areas | Separate deep circuits, potentially relevant to synchronized events; optional separate region rather than conflating with L3 |

Sources: [G04][] [G19][] [C01][] [C02][] [C03][] [C04][] [C06][] [C17][]. Use anatomy masks and physical distances. Actual layer thickness and projection topology vary across aPCx and pPCx.

# 2. Olfactory glomerular cell catalogue

## 2.1 Major cell populations and subtypes

| ID | Population & markers (indicative) | Location / architecture | Main physiological features and model role | Evidence |
|---|---|---|---|---|
| OSN | Mature olfactory sensory neuron, OMP, OR; glutamate | MOE bipolar receptor neuron; receptor-specific axons converge into glom | Odor-dependent transduction/adaptation, respiration-phase timing, high-Pr sensory terminals. Often spike generator rather than membrane model | [G03][] [G07][] [G11][] (rat) |
| MC | Mitral projection neuron; glutamate, Tbx21 | MCL soma, single mature apical tuft, long EPL lateral dendrites, LOT axon | Repetitive firing; slow bursts synchronized within a glomerulus; reciprocal and lateral inhibition through granule cells. Subthreshold oscillation and dendritic AP propagation are not shown by the papers cited here | [G05][] [G08][] [G12][] [G18][] (rat) |
| sTC | Superficial projecting tufted cell; glutamate | Superficial EPL/GL boundary, tuft, lateral dendrites, projection axon | Early, sensitive output; stronger nerve-evoked excitation than MC; axons reach anterior olfactory nucleus, aPCx and olfactory tubercle, not posterior olfactory cortex | [G08][] [G13][] [G36][] [M08][] |
| mTC | Middle tufted projector | Mid EPL, tuft and lateral dendrites | Higher TC f–I gain and earlier firing on average; preserve latency differences | [G08][] [G13][] |
| iTC | Internal/deep tufted projector | Deep EPL closer to MCL | Separate physiology not established by the cited papers (U). Traced cells project to the same anterior targets as other TCs | [G36][] |
| ET | Local external tufted glutamatergic neuron | GL/EPL border, extensive uniglom tuft, local/intrabulbar processes | Intrinsic theta bursting that needs persistent Na but not low-threshold Ca spikes (rat); h current is from a model; drives glom excitation. Not always purely local: tufted cells at the GL/EPL border sent axons, with few branches, to the same anterior cortical areas as other TCs | [G09][] (rat) [G10][] (rat) [G12][] [G36][] [M02][] |
| PG-ON | Direct sensory-driven PG, GABA, e.g. subset GAD65+ | Small predominantly uniglom dendrites | Direct OSN EPSCs (33% of GAD65+ PG cells), local inhibition, presynaptic inhibition | [G07][] [G15][] |
| PG-ET | Indirect ET-driven PG, GABA | Local glom processes | Delayed local feedforward/feedback inhibition; 67% of GAD65+ PG cells, with no or weak direct OSN input; functional subclass, not identical to marker subgroup | [G07][] [G15][] |
| PG-CB | Calbindin-positive PG, GABA, CALB1 | Mostly local | Chemotype; verify direct/indirect excitatory drive, no universal physiology | [G15][] [G19][] |
| PG-CR | Calretinin-positive PG, GABA, CALB2 | Small, axonless; the most abundant GL interneuron; generated mostly after birth and on into adulthood | Weakly integrated, NMDA-dominated inputs; often zero/one AP; no detectable direct OSN input in identified population | [G17][] |
| sSAC-DA | Superficial short-axon dopamine/GABA, TH+, DAT+, GAD67+ | Oligo-/polyglomerular arbors | Concentration-dependent interglomerular gain; GABA and dopamine act on ET (electrical coupling disputed); direct MC/TC inhibition reported but disputed; DA/GABA cotransmission | [G15][] [G16][] [G20][] [G21][] (rat) [G40][] |
| sSAC-other | Other superficial interglomerular cells | Heterogeneous local/multiglom arbors | Historical SA classification differs from molecular/physiological classification; verify specificity | [G04][] [G15][] [G19][] |
| GC | Granule neuron GABA, axonless; superficial/deep subtypes | GCL soma; EPL apical spines, proximal cortical input | Local spine-driven reciprocal release; Ca/NMDA-dependent inhibition; somatic and spine events dissociable | [G05][] [G18][] (rat) [G22][] [G31][] (rat) |
| EPL-PV | EPL parvalbumin GABA interneurons | Multipolar EPL cells overlapping M/T lateral dendrites | Dense reciprocal connections with MCs; broadly tuned to odors; scale MC responses linearly without changing odor preference (awake mice) | [G24][] |
| EPL-other | EPL non-PV interneurons, peptide subtypes incl. CRH | Diverse local arbors | Alternative fast inhibition; refine to test specific perturbations | [G19][] |
| dSAC | Deep short-axon inhibitory interneurons | GCL/IPL/EPL, diverse axons targeting interneurons | Cortical excitation, GC inhibition, conditional disinhibition of M/T | [G19][] [G22][] |
| ChAT | Intrinsic cholinergic neurons | Mainly glomerular and external plexiform layers | Modulatory, distinguish from basal forebrain projection. Number disputed: one study reports a significant number, another calls the bulb virtually devoid of them | [G25][] [G43][] |
| Glia | Astrocytes, olfactory ensheathing cells, microglia etc. | GL and ONL support cells | Transmitter clearance, K buffering and extracellular diffusion are general assumptions, not shown by a source cited here (U). [G04][] says only that glial cells surround each glomerulus | [G04][] |

Marker positivity alone cannot specify physiology, morphology or projection. PG direct/indirect recruitment and CB/CR chemotypes are orthogonal classifications. Adult-born populations have maturation-dependent physiology. Prefer multi-feature identity.

**Quantitative JG subtype constraints:** In Kiyokage et al.'s identified mouse JG cells, ~97% of TH-positive cells also expressed GAD67. Oligoglomerular DA/GABA SACs contacted 5–12 glomeruli; about one-third received monosynaptic ON input and two-thirds were recruited via ET. Polyglomerular SACs reached tens to hundreds of glomeruli and received disynaptic sensory input [G15][]. Model these as distinct degree and recruitment distributions rather than one all-to-all SAC population. GAD65+ PGs predominantly ramified in one glomerulus. Benito et al. noted that ~40% of blind-recorded PGs in prior experiments did not spike during OSN stimulation, consistent with substantial CR+ weakly integrated populations; many CR+ PGs lack detectable GAD/GABA/VGAT markers despite being an interneuron chemotype [G17][]. Thus functional inhibition from this class should be estimated independently, not set equal to mature PGs by expression alone.

## 2.2 Mitral versus projecting tufted properties

Burton & Urban [G08][], acute slices from P13–20 mice with fast synaptic transmission blocked. Means ± **SD**. AP shape values come from 10 MCs and 12 TCs, fewer than the 35 and 28 behind the passive properties. Reconstructed morphology is preparation-dependent; somatic apparent capacitance is not specific membrane capacitance.

| Parameter | MC | TC | Units/context |
|---|---:|---:|---|
| Vrest | −53.9 ± 4.0 | −55.5 ± 4.7 | mV, n=20/26 |
| Rin | 94.3 ± 40.5 | 111.8 ± 51.6 | MΩ, n=35/28 |
| Membrane tau | 21.3 ± 9.4 | 18.8 ± 8.6 | ms |
| Capacitance | 236.4 ± 94.6 | 188.8 ± 110.1 | pF |
| Sag amplitude | 2.0 ± 2.6 | 4.4 ± 6.1 | mV |
| AP threshold | −42.2 ± 3.0 | −42.5 ± 2.9 | mV, first AP |
| AP height | 76.2 ± 5.4 | 72.1 ± 5.5 | mV, height not absolute peak |
| AP half-width | 1.06 ± 0.20 | 0.87 ± 0.10 | ms |
| Rising slope | 237.9 ± 48.4 | 197.9 ± 62.5 | mV/ms |
| Falling slope | −72.2 ± 20.4 | −91.4 ± 13.0 | mV/ms |
| AHP amplitude | 14.8 ± 3.2 | 16.8 ± 3.3 | mV, relative to threshold |
| AHP half recovery | 58.2 ± 77.5 | 20.5 ± 20.1 | ms |
| Soma area | 349 ± 106 | 236 ± 93 | µm², n=30/21 |
| Lateral dendrites, summed length | 2,766 ± 1,792 | 1,625 ± 643 | µm; slice truncation possible |
| Apical trunk length | 258 ± 61 | 144 ± 44 | µm, tuft excluded |
| Apical tuft summed process length | 968 ± 464 | 839 ± 357 | µm; n=30/21 |
| f–I gain and peak rate | lower | ~2× MC | preservation of output channel distinction |

Point-compartment C = 1000 × tau(ms)/Rin(MΩ) ≈ 226 pF MC /168 pF TC based on group means (D, ratio of means differs from mean measured C). Fit individual cells or correlated parameter distributions. For biophysical models begin with transient and persistent Na, delayed rectifier K, A-type K, Ca and Ca-dependent K, h and leak as appropriate to source mechanisms; use [M03][] [M04][] [M05][] [M08][]. These are candidate channel sets, not universal measured densities. Fit soma, trunk, tuft, EPL lateral dendrites and axon separately.

## 2.3 JG and deeper inhibitory physiology

| Population / property | Value or pattern | Basis |
|---|---|---|
| ET Vrest | −53 ± 1 mV | E, rat slice; [G10][] |
| ET Rin, mouse | 225.3 ± 19.5 MΩ, n=40 (SEM, P21–42, 32–34 °C); 190.5 ± 16.6 MΩ, n=8 (SEM, P25–35, 30 °C); 125 ± 70 MΩ, n=34 (error as printed) | E, [G33][] [G45][] [G12][]. The studies disagree; do not average. Use these before the rat value |
| ET Rin, rat comparison | 194 ± 32 MΩ, n=12 | E, [G10][] (rat) |
| ET soma area | 88 ± 8 µm², n=25 | E, [G10][] (rat) |
| ET rhythm | Spontaneous theta-range bursts and patterned-input entrainment | E, rat; fit spikes/burst, interval, phase response [G09][] (rat) [G10][] (rat) |
| ET ionic model | NaT, NaP, fast K, h, LVA/HVA Ca, BK, high-voltage K, leak | M, [M02][] equations and parameters. Conductances in `parameters.m` are in **mS/cm²** with 21 µF/cm²; divide by 1,000 for S/cm² |
| PG-ON/PG-ET | Diverse Rin, spike waveform, excitatory input latency; direct vs multistep excitation | E, [G07][] [G15][] |
| Type 2 PG Rin | 950 ± 375 MΩ, n=20 | E, mouse, mean ± SD; Kv3.1-labeled cells, ~30% of PG cells [G39][] |
| CR+ PG | Low excitability, often zero/one small AP; NMDA-dominated weak input | E, mouse [G17][] |
| CR+ PG Rin | 2 ± 1.3 GΩ, n=30 | E, mouse, mean ± SD [G39][] |
| DAT+ SAC | DA and GABA release onto ET; electrical coupling to ET reported, then found negligible | E, mouse [G16][] [G20][] [G40][] |
| GC | Dendritic/spine-local excitation and Ca-mediated GABA release; local responses may dissociate from somatic spikes | E [G18][] (rat) [G31][] (rat), implement proximal and distal compartments for feedback |
| EPL-PV | Fast firing, strong reciprocal interaction with M/T | E [G24][]; measure pair-specific values from source |
| dSAC | Diverse intrinsic firing and projection phenotypes | E [G19][] [G22][] |

Unresolved: mouse-specific counts of PG subtypes per identified glom; complete release-site allocation to target classes; joint Rin/C distribution in each JG subtype; gap conductance distribution; subtype-specific receptor densities; adult in-vivo vs juvenile slice values. Do not substitute generic neocortical fast-spiking physiology for all PGs.

# 3. Glomerular and bulbar connection catalogue

## 3.1 Directed connections

All unknown pairwise p and unitary conductances remain U unless specified. For reciprocal dendrodendritic junctions, model directions separately.

| Pre → post | Effect/receptor | Location/rule and physiological consequence | Sources |
|---|---|---|---|
| OSN → MC | + AMPA/NMDA | Same glom apical tuft; direct monosynaptic input; strength vs relay depends on afferent recruitment; depression | [G07][] [G11][] (rat) [G26][] [G33][] |
| OSN → projecting TC | + AMPA/NMDA | Same glom tuft, strong fast component in sTC | [G08][] [G26][] [M08][] |
| OSN → ET | + AMPA/NMDA | Same glom, powerful direct input, burst entrainment | [G09][] (rat) [G10][] (rat) [G12][] |
| OSN → PG-ON | + AMPA/NMDA | Monosynaptic sensory route | [G07][] [G15][] |
| OSN → PG-ET/CR | Often absent/weak direct input | Do not drive all PGs directly from OSN | [G07][] [G15][] [G17][] |
| OSN → sSAC | + glutamate | A subset direct sensory, other indirect via ET | [G15][] [G16][] |
| ET → MC/TC | + glutamatergic, spillover | Same tuft; prolonged excitation, multistep pathway, not solely classical point synapses | [G12][] [G26][] [G27][] (rat) |
| ET → PG-ET | + glutamate | Same glom; indirect afferent inhibition | [G07][] [G10][] (rat) [G15][] |
| ET → SAC | + glutamate | Subtype-dependent interglomerular recruitment | [G10][] (rat) [G15][] [G16][] |
| ET ↔ ET | Electrical / glutamatergic | Sister cells, shared afferents; coupling and synchronized slow activity | [G10][] (rat) [G28][] (rat) |
| MC ↔ MC (sister) | Electrical / glutamate spillover | Apical tufts of same glom; coupled through connexin 36 in 19/19 pairs, coefficient 0.039 ± 0.005 at P14–21; correlated slow depolarization, distinguish from direct synapses | [G12][] [G28][] (rat) [G38][] |
| MC/TC → PG | + dendritic glutamate | Intraglom recurrent inhibitory motif; shown in paired recordings in mouse | [G04][] [G07][] [G29][] (rat) [G39][] |
| PG → MC/TC | − GABA-A | Tuft; local recurrent/FF inhibition; shown in paired recordings in mouse | [G07][] [G29][] (rat) [G39][] |
| PG → ET | − GABA-A | Burst and gain modulation; shown in paired recordings in mouse | [G07][] [G10][] (rat) [G29][] (rat) [G39][] |
| PG → OSN terminals | − GABA-B | Tonic and phasic presynaptic control, reduce release probability, not OSN soma Vm | [G07][] [G29][] (rat) |
| SAC → ET | GABA-A, dopamine; gap junction disputed | Interglom regulation, biphasic and pattern-dependent effects. Banerjee et al. report electrical coupling; Liu et al. find it negligible because dopamine antagonists block over 90% of the current | [G16][] [G20][] [G21][] (rat) [G40][] |
| SAC → OSN boutons | − D2 / GABA-B | DA and GABA corelease suppress transmitter release | [G20][] |
| SAC → other JG | Subtype-specific; U | None of the cited papers tests this connection directly. Measure target type, don't assume uniformly nearest neighbors | [G15][] [G16][] [G21][] (rat) |
| PG → PG / SAC | GABA, subtype-dependent | PG → PG shown in rat; in mouse inferred for type 1 PG cells (8/9 inhibited after nerve stimulation). PG → SAC is U | [G19][] [G29][] (rat) [G41][] |
| Intrabulbar projecting ET pathway → homologous map | Timing-dependent: potentiates or inhibits | Mitral response is potentiated when tufted activity comes before nerve stimulation and inhibited when it comes after; recorded within the glomerulus. Do not code as inhibitory; separate from cortical feedback | [G30][] |
| MC/TC lateral dendrite → GC spine | + AMPA/NMDA | EPL reciprocal contacts; local spine depolarization and Ca | [G18][] (rat) [G19][] [G31][] (rat) |
| GC spine → M/T lateral dendrite | − GABA-A | Same reciprocal contact or lateral contact elsewhere; recurrent/lateral activity-dependent release | [G18][] (rat) [G19][] [G31][] (rat) |
| M/T → EPL-PV | + glutamate | EPL, lateral dendrite recruitment | [G24][] |
| EPL-PV → M/T | − GABA-A | Dense reciprocal inhibition; linear gain control | [G24][] |
| PCx pyramidal → GC | + glutamate | GCL/IPL/proximal dendrites; recruits centrifugal inhibition | [G22][] [S01][] (rat) |
| PCx pyramidal → deep SAC | + glutamate | Preferential deep interneuron recruitment, conditional disinhibition | [G22][] |
| Deep SAC → GC | − GABA-A | GC inhibition, opposes/directly gates PCx → GC | [G19][] [G22][] |
| Basal forebrain → OB | ACh nicotinic/muscarinic; GABA-A | Direct nicotinic input to deep SACs (19/22 cells), often with GABA; GABA fibers inhibit deep SACs, GCs and type 2 PGs but not type 1 PGs. Nicotinic agonists excite MCs; muscarinic agonists reduce GC firing but raise GC release onto MCs | [G41][] [G42][] [G43][] [M01][] [M03][] |
| LC/raphe → OB | NE (β2); serotonin and glutamate | Raphe fibers excite ET cells through fast glutamate; serotonin itself is net inhibitory. β2 agonists speed ET bursting, but release from LC fibers was not tested | [G19][] [G44][] [G45][] |
| SAC → MC/TC | − GABA-A; electrical coupling | Direct inhibition, latency 2.40 ± 0.04 ms (n=8). Disputed: Vaaga et al. detected no GABA-A current in 5 of 6 MCs, in another mouse line and at room temperature | [G20][] [G40][] |
| PCx pyramidal → PG / superficial SAC | + glutamate | Direct excitation by cortical fibers. No direct fast excitation was found in MC or ET cells, which are inhibited through other cells | [G22][] |

## 3.2 Quantitative implications

- Murphy et al. [G11][] (rat; no mouse release probability has been found): olfactory nerve terminal Pr estimated ~0.77 (~0.8), using progressive NMDAR blockade. Reducing extracellular calcium 2.5→1.25 mM decreased AMPAR EPSCs 41 ± 5% at 32°C (n=8). High initial utilization/depression in slice is not an adult in-vivo universal Pr. Use stochastic release and depression.
- OSN→MC direct and ET-driven delayed components should be independently fitted. Gire et al. demonstrated multistep signaling, while direct excitation becomes prominent under different strengths/preparations [G12][] [G26][] [G27][] (rat). Fit fast peak, slow charge, latency and spike threshold. Do not omit monosynaptic input unconditionally. [G33][]
- PG/SAC presynaptic effects depend on GABA-B and D2: use a bounded release multiplier with separate tonic/phasic components; no direct membrane inhibition of OSN soma [G07][] [G20][].
- GC reciprocal spines support local GABA release in response to excitatory drive, potentially without GC somatic APs; model at least local spine gates if studying gamma or feedback [G18][] (rat) [G31][] (rat).
- Electrical junction current is g_gap × (V_other − V_self); fit g using observed coupling coefficients and compartment Rin. Independent chemical pathways require their own delay and kinetics [G28][] (rat).
- Lateral inhibition spatial driver: broad multi-glom SAC field versus M/T–GC arbor overlap; model both separately. Sister cells share OR input but differ in output timing, excitability and lateral connections [G16][] [G18][] (rat) [G19][].

A comprehensive adult mouse per-pair connectome, quantitative marker-resolved glutamatergic/GABAergic release site map and state-specific unitary receptor conductances are **not established** here. Use identified-pair physiology and explicit fit priors rather than a fabricated matrix.

## 3.3 Measured bulbar synapses and responses

Mouse unless marked rat. Errors are SEM unless SD is stated; "as printed" means the error type was not recorded. Values from different studies are kept apart, not averaged.

| Bulb measurement | Value | Conditions and source |
|---|---|---|
| OSN → MC and ET, evoked EPSC | Peak 0.9 ± 0.2 and 3.0 ± 0.6 nA; charge 120.5 ± 14.9 and 29.3 ± 6.6 pC (6 pairs) | E, same glomerulus, stimulation not saturating, P21–42, 32–34 °C, −70 mV [G33][] |
| OSN → MC and ET, quantal EPSC | Median 29.9 and 30.8 pA (4 cells each) | E, connexin 36 knockout [G33][] |
| OSN → MC and ET, PPR at 100 ms | 0.5 ± 0.05 and 0.6 ± 0.04 (6 pairs) | E, 2 mM Ca [G33][] |
| MC Rin in other studies | 63.8 ± 5.1 MΩ (n=25); 68 ± 4 MΩ (n=30) | E [G33][] [G38][]; compare 94.3 ± 40.5 (SD) in section 2.2 |
| MC ↔ MC coupling coefficient, same glomerulus | 0.039 ± 0.005 (19/19 pairs, P14–21); 0.018 ± 0.007 (n=4, P42–44) | E, 32–35 °C; absent without connexin 36; 0.002 ± 0.001 between glomeruli [G38][] |
| ET → MC and MC → ET electrical coupling | 1.4 ± 1% and 2.4 ± 3.9% | E, as printed [G12][] |
| ET ↔ ET electrical coupling | ~2% | E [G28][] (rat) |
| ET, MC and TC → PG unitary EPSC | 140 ± 222 (15 pairs), 124 ± 57 (6) and 160 ± 122 pA (5) | E, SD, P14–30, 32–34 °C, −75 mV [G39][] |
| PG → MC, TC and ET | GABA-A IPSCs in 2, 4 and 3 pairs; 64 ± 18% failures (SD) | E; connection probability and amplitude not reported [G39][] |
| SAC → ET IPSC | 41.1 ± 12.1 pA (n=5) | E, room temperature, P24–42 [G20][] |
| Nerve-evoked EPSC after SAC activation | 67.4 ± 1.3% of control in MC, 80.2 ± 3.6% in ET (n=8 each); recovery tau 1,533 ± 335 ms | E, room temperature; D2 and GABA-B [G20][] |
| MC → GC connection | 2/50 pairs (4%) | E [G24][] |
| MC → EPL-PV connection | 34/59 pairs (58%) within 200 µm; EPSC 111.6 ± 29.6 pA, decay 1.3 ± 0.8 ms | E, as printed [G24][] |
| EPL-PV → MC connection | 14/17 pairs (82%) where the forward connection exists; 1.1 ± 0.5 nS, range 0.1–4.8 | E, as printed [G24][] |
| Basal forebrain ACh → deep SAC EPSC | 57.0 ± 42.7 pA (n=13) and 69.7 ± 83.4 pA (n=6) in two mouse lines | E, SD, P35–47, 34 °C; no response in 11 MC, 3 TC or 9 GC [G42][] |
| Basal forebrain GABA → deep SAC, GC and PG | 368 ± 166 (11/11 cells), 148 ± 124 (10/12) and 231 ± 218 pA (73/94) | E, SD, 32–34 °C [G41][] |
| Raphe → ET, TC and MC response latency | 4.39 ± 0.39, 14.49 ± 0.49 and 15.26 ± 0.53 ms | E, 35 °C; only the ET input appears direct [G44][] |
| ET burst rate with β agonist (isoproterenol) | 2.23 ± 0.48 → 3.29 ± 0.60 per s (n=7) | E, 30 °C, drug in the bath [G45][] |
| TC and MC response latency to TMT odor | 108 ± 12 and 252 ± 12 ms | E, as printed [G36][] |
| Trial-to-trial jitter of M/T responses | 12 ms on average | E, awake [G32][] |

# 4. Transfer from bulb to piriform cortex

## 4.1 Connectivity is distributed but not indiscriminate

- Each mature MC/TC typically samples one glomerulus, but its cortical projection is distributed. Tracing from identified glomeruli finds spatially widespread projections in PCx rather than a preserved glomerular topographic map [C08][]. Rabies-based tracing supports convergence from multiple disparate bulb regions [C09][]; sampling and viral labeling are not synapse counts.
- MC and TC are parallel channels: traced TCs, including external, middle and internal types, sent axons only to the anterior olfactory nucleus, aPCx and olfactory tubercle, while MCs also reached posterior areas including pPCx [G36][]. TCs also responded at lower odor concentrations. Use a projection probability varying with subtype, AP position and target, not a universally identical random matrix. Maintain sister cell identities.
- **Convergence ambiguity, important for scaling:** Davison & Ehlers [C07][] found PCx intracellular responses heavily weighted to a sparse subset (~10%) of uncaging sites in mouse OB; response-defined connectivity was 10.5 ± 6.4% (mean ± SEM, eight neurons). Their extrapolation of ~200 *glomeruli* from ~2,000 glomeruli is an effective input-channel estimate. Franks et al. [C04][] cite it for their ~200 *afferent inputs*, so count it once: there is no second, independent estimate. Franks et al. also quote about 5 contacts per afferent axon from earlier work. The estimate does not imply only one M/T axon per responsive glomerulus. If using 2,851 glom as denominator, 10% corresponds to ~285 channels arithmetically, not necessarily a revised anatomical count.
- For realistic cortical connectivity, sample glomeruli and within each sampled glomerulus sample MC and TC inputs with independent or correlated release, cell-type-dependent bias and appropriate multiplicity. Validate effective convergence by mapping single glomerulus responses, not simply counting model NetCons.
- Davison & Ehlers: single uncaging site generated modest ~0.5–3 mV cortical EPSPs, compared with odor-evoked depolarizations sometimes exceeding 15–20 mV. Multisite patterns yielded supralinearity in 5/6 tested cells. This includes intact-network recruitment, not necessarily dendritic NMDA spikes. [C07][]
- Franks & Isaacson [C10][] (rat) found strong unitary sensory inputs capable of driving spikes with coincident activation of few M/T cells in slice: a single axon gave a median ~60 pA through about 5 contacts of ~12 pA each. Suzuki & Bekkers [C01][] later showed stronger single-fiber afferents preferentially onto SLs. Both weak and strong inputs can coexist; use skewed amplitude distributions and model excitation against shunting inhibition.
- LOT axons synapse on apical dendrites in L1a. Most associational/commissural inputs occupy L1b and deeper basal dendrites; see also Haberly (2001), [Parallel-distributed processing in olfactory cortex](https://www.its.caltech.edu/~bi250b/2009/papers/Haberly2001.pdf); keep separate dendritic compartments for plasticity, FF inhibition and sensory/associational interactions. [C01][] [C03][] [C06][]

## 4.2 Afferent parameter fields

| Field | Empirical anchor or modeling specification |
|---|---|
| Source identity | bulb/glomerulus ID, OR (if known), MC/sTC/mTC/iTC, projection territory, respiration phase |
| Convergence | Sample glomerular channels and axons separately; ~200 responsive channels is a single estimate [C07][], repeated in [C04][]; about 5 contacts per axon. Constrain recurrence separately with [C04][] |
| Synapse unit | Specify boutons per axon-target pair, release sites per bouton, unitary conductance, success probability; do not double count weights |
| Placement | LOT → L1a distal apical; HZ/NG in Ia; subtype-specific branch distributions |
| Latency | Measured slice LOT EPSC onsets ~1.11 ± 0.06 ms SL and 1.47 ± 0.21 ms SP (n=4 each, [C01][]); not full OB→PCx conduction times |
| Delays in whole network | P: fixed synaptic delay + axonal path-length/conduction velocity; sweep 1–10 ms effective LOT delays to identify sensitivity, then fit simultaneous recordings; do not assign slice stimulation onset as whole-tract delay |
| Input correlations | Common glom response drive, independent jitter, correlated Poisson/Cox processes or explicit spike simulation; match MC/TC heterogeneity [G08][] [G32][] |
| Concentration | Receptor recruitment, relative response amplitude, onset latency, adaptation; use rank order and independent stochastic jitter [S04][] [S05][] |
| Stimulation | Patterned glomerular inputs with onset/offset and intensity; preserve inhalation reference for sniff experiments [C07][] [G32][] |

# 5. Piriform cell catalogue

## 5.1 Excitatory cell types

| Population | Layer/structure | Physiology and output | Role/modeling |
|---|---|---|---|
| SL (semilunar) | L2a; broad distal apical dendrites, sparse/short basal dendrites; morphologies form a gradient | High Rin, longer membrane tau, regular spikes, strong AHP; strong LOT and weak associational input; feedforward output to pyramidal cells and deep interneurons | Direct sensory channel, useful for separating feedforward representation from recurrent completion [C01][] [C02][] [C11][]. In awake mice SL and pyramidal cells work largely in parallel, and pyramidal cells still encode odors when SL cells are suppressed [C18][] |
| SP (superficial pyramidal) | L2b; apical dendrites traversing L1a/L1b, extensive basal dendrites in L3 | Lower Rin, shorter tau; initial burst/ADP; extensive intracortical excitation and long projections | Recurrent association/memory network; receives weaker direct sensory and strong association inputs [C01][] [C02][] [C04][] |
| DP (deep pyramidal) | L3; apical and basal processes, diverse morphologies | Excitatory recipient of local and distant associations and LOT input depending on dendritic reach; different projection identities | Separate if studying depth, outputs, feedback, sharp waves. Rin, tau and rest are measured (comparison table below); active properties U, use DP models not simply SP copy [C06][] [C11][] [C20][] [M07][] |
| VGLUT2-expressing excitatory type(s) | Molecularly distinct from VGLUT1-associated SL/Pyr populations | Specific physiological and network role incompletely known | Do not merge transcriptomic cell counts with classical SL/SP percentages; map via additional experiments [C19][] |
| Immature excitatory cells | Especially piriform L2, maturation-related diversity | Resemble pyramidal cells more than SL cells; most numerous in pPCx | Optional for longitudinal plasticity. They are generated before birth, so they are not evidence of adult neurogenesis [C19][] |
| Endopiriform excitatory cells | Adjacent deep endopiriform nucleus | Local recurrent circuit, not canonical L2 population | Optional distinct network if testing initiation/propagation of synchronized bursts [M09][] |

Zeppilli et al. (2025) identified SL, pyramidal, Vglut2 and immature glutamatergic types plus caudal and medial ganglionic eminence-derived interneuron types; within these are molecular subtypes and regional differences [C19][]. Transcriptomic clusters are useful for parameter priors, not direct whole-cell connectivity maps.

### Measured SL/SP intrinsic and morphological anchors

Suzuki & Bekkers [C01][] Table 1, acute aPCx slice from P18–25 mice, SL-like n=34, SP-like n=27, means ± SEM. Soma-cross-section and reconstructed dendritic metrics are preparation-specific.

| Variable | SL-like | SP-like |
|---|---:|---:|
| Vrest, mV | −67.2 ± 0.7 | −76.3 ± 0.7 |
| Rin, MΩ | 221.2 ± 15.2 | 55.0 ± 3.5 |
| Membrane tau, ms | 26.0 ± 1.7 | 10.1 ± 0.7 |
| Sag ratio | 0.91 ± 0.01 | 0.93 ± 0.01 |
| AP threshold, mV | −36.0 ± 0.5 | −41.5 ± 0.6 |
| AP half-width, ms | 0.74 ± 0.01 | 0.76 ± 0.01 |
| AP height, mV | 76.2 ± 1.1 | 92.9 ± 0.9 |
| Soma cross-sectional area, µm² | 268 ± 7 | 315 ± 9 |
| Apical dendrites from soma (count) | 2.68 ± 0.12 | 1.41 ± 0.13 |
| Basal dendrites from soma | 2.15 ± 0.32 | 5.96 ± 0.38 |
| Total apical dendrite length, µm | 2,594 ± 83 | 3,646 ± 142 |
| Total basal dendrite length, µm | 448 ± 84 | 2,022 ± 159 |
| Apical branch points | 13.0 ± 0.5 | 18.5 ± 0.9 |
| Basal branch points | 1.5 ± 0.3 | 8.6 ± 0.8 |
| One-compartment C estimate, pF (D) | 117.5 | 183.6 |

The sampling was deliberately distributed across L2, not unbiased stereology; roughly similar numbers of SL-like and SP-like cells among this sample **do not establish 50:50 absolute numbers** in aPCx/pPCx. [C01][] AP burst: in the 200 ms current-step paradigm, SP initial 2–3 AP burst reached ~150 Hz, whereas SL cells regularly fired at ~50 Hz at matched eight-spike step; SP ADP was Ni-sensitive, SL strong AHP [C02][]. Use tuning targets for spike pattern rather than fitting identical LIF neurons.

Other mouse studies give clearly different passive values for the same cell types. Fit to one study at a time; do not average.

| Principal cell property | SL | SP | DP | Conditions and source |
|---|---|---|---|---|
| Rin, MΩ | 403 ± 30 | 206 ± 29 | 145 ± 11 | SEM, P18–30, 31–35 °C [C20][] |
| Rin, MΩ | 374 ± 83 (n=9) | 201.6 ± 24 (n=15) | not reported | SEM, P50–55, room temperature [C21][] |
| Rin, MΩ | 221.2 ± 15.2 (n=34) | 55.0 ± 3.5 (n=27) | not reported | SEM, P18–25 [C01][] |
| Membrane tau, ms | 31 ± 3 | 21 ± 2 | 19 ± 2 | [C20][] |
| Vrest, mV | −71 ± 2 | −71 ± 2 | −73 ± 2 | The paper prints the SL and SP values without a minus sign [C20][] |

### Channel mechanisms and dendritic computation

- SL: choose NaT, Kv, KCa/leak, fit long tau, AHP and weak bursting. SP: additionally model ADP and burst-promoting low-threshold Ca/persistent inward current; validate against channel blocker data [C02][]. DP: obtain detailed model from [M07][] then fit independent recordings; not confirmed channel density by class.
- Dendrites: Bathellier et al. [C15][] (rat) reported, in **rat**, relatively compact dendrites, at most ~50% current loss to soma for distal stimuli, nearly linear integration and no regenerative dendritic NMDA/Ca spikes under their conditions. Kumar et al. [C16][] (rat) later showed NMDA spikes amplifying synaptic input in **rat** PCx under different protocols. Keep two competing models (linear vs clustered NMDA nonlinear integration) and test against stimulus-specific activation. Neither supports universal absence/presence in all branches and cell classes.
- Detailed model parameters: morphology, section-specific Ra/Rm/Cm, Na/K/Ca/H channel densities, calcium buffers and pumps, active dendritic backpropagation, spine density and correction factor; use [M07][] as model literature/code, not as ground-truth mouse ion channel density.

## 5.2 GABAergic interneuron catalogue

Suzuki & Bekkers distinguished five broad classes in aPCx through morphology and electrical properties [C03][], and six from molecular markers [C06][]. NG split by layer, fMP split by L2 versus L3. Molecular PV/SOM/CR/CB/VIP classes overlap imperfectly with these physiological classes. Include molecular labels as additional attributes.

| ID | Type and likely molecular association | Preferred layer & target | Functional properties / circuit role |
|---|---|---|---|
| HZ | Horizontal, GABA, heterogeneous markers | L1a, horizontal neurites targeting distal apical dendrites | Early FF inhibition; depressed LOT excitatory responses, comparatively fast timing and high rheobase |
| NG1 | L1a neurogliaform, GABA; dense local axon, high GAD67 | L1a, distal dendrites | Late-spiking phenotype; strong LOT facilitation, later FF inhibition and slow GABA components |
| NG2 | L2a neurogliaform | L2a, nearby cells | Association-related local inhibition; later spiking, intermediate AHP |
| NG3 | L3 neurogliaform | L3, deep/basal dendrites | Association excitation, prolonged AHP, slow/spatially local dendritic inhibition |
| BT | Bitufted; GABA, often VIP-associated phenotype; not all VIP cells identical | L2 region, dendrites extending across layers | Transient burst at step onset, strong accommodation; facilitates both afferent and associative drive; circuit targets less constrained |
| fMP2 | Fast-spiking multipolar, PV/CB enriched | L2, local inhibition | High frequency, narrow APs; stronger facilitation of layer II associative drive |
| fMP3 | FS multipolar, PV/CB enriched, basket-like | L3, perisomatic targets in L2 | Recruited by recurrent excitation and SLs; rapid strong feedback inhibition; depressed associative inputs |
| rMP | Regular-spiking multipolar, often SOM/SST+ | L3, deeper dendritic compartments | Depolarized rest, sustained regular firing, prominent sag, facilitating excitatory inputs and longer time constants |
| Other CGE-derived interneurons | VIP, Reln/Lamp5-like, CR, CCK and related types | Layer-specific heterogeneous morphologies | Possible disinhibitory/dendritic motifs; do not import neocortical VIP→SST p matrix as evidence for PCx |
| Other MGE-derived interneurons | Additional PV/SST-related subtypes | Predominantly deeper layers | Molecular differences may matter for rhythms and plasticity; subtype-specific targets and fractions U |
| Long-range GABAergic/other rare classes | Sparse or unidentified | Diverse | Include only if projection and physiological role established, or as explicit perturbation variable |

Sources [C03][] [C05][] [C06][] [C11][] [C19][]. CB and/or PV accounted for 45.0 ± 1.4% of GAD67-GFP cells in L3 and 20.4 ± 9.0% in L2b [C03][]. SOM+ cells accounted for 25.7 ± 2.4% of GFP+ L3 cells [C06][] (not percentages of all neurons). GABAergic cells were 77.4, 27.5, 4.3, 7.0 and 21.4% of neurons in L1a, L1b, L2a, L2b and L3 [C06][]. In the patch sample ~80% rMP were SOM+ (12/15) and fMP were partly PV/CB positive; markers overlap. [C03][] SST identity does not fix firing type: 13 of 19 SST cells recorded in an SST-Cre line were fast-spiking [C22][]. Complete counts of HZ, NG, BT, fMP/rMP and DP per hemisphere are not established by patch-sample sizes.

### Intrinsic/synaptic calibration table

Suzuki & Bekkers [C03][] Table 2: mouse aPCx, group means (rounded to significant precision; original paper provides SEM/n); measured voltages not corrected for −7 mV junction potential. fMP L2 entries only separated when study reported layer differences; star means pooled L2+L3 value, not specific to L2.

| Class | Vrest mV | Rin MΩ | tau ms | Rheobase pA | AP thresh mV | Width ms | Sag ratio | AHP half-width ms | EPSC decay ms | PPR 50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NG1 (Ia) | −78.1 | 80.3 | 3.7 | 317 | −34.9 | 0.53 | 0.95 | 25.2 | 3.8 | 2.65 |
| NG2 (IIa) | −76.5 | 71.9 | 4.6 | 389 | −33.5 | 0.63 | 0.96 | 43.5 | 3.8 | 1.15 |
| NG3 (III) | −71.8 | 120.8 | 5.5 | 188 | −33.8 | 0.57 | 0.93 | 71.5 | 6.0 | 0.99 |
| HZ | −79.7 | 47.4 | 3.9 | 617 | −37.8 | 0.42 | 0.98 | 46.9 | 3.2 | 0.81 |
| BT | −73.9 | 164.4 | 7.7 | 168 | −36.4 | 0.49 | 0.95 | 20.5 | 12.0 | 2.28 |
| fMP2 | −72.7 | 96.2 | 6.1 | 271 | −35.8* | 0.32* | 0.94* | 26.4 | 3.4* | 1.78 |
| fMP3 | −77.4 | 58.6 | 4.3 | 609 | −35.8* | 0.32* | 0.94* | 12.6 | 3.4* | 0.82 |
| rMP | −62.0 | 96.9 | 14.0 | 83 | −41.6 | 0.44 | 0.70 | 70.3 | 8.1 | 2.58 |

Mice were P14–25. This study recorded no inhibitory output, only where axons go. PPR measured using stimulation in the soma's lamina, not always pure LOT or a distinct identified presynaptic cell. HZ and NG1 represent afferent (L1a) excitation. Group values are not hard constraints for every cell. The source contains sample sizes, experimental definitions, additional f–I measures and full supplement. For generating variability, obtain the SD from SEM × sqrt(n) only for the **same** group and measured value, or fit raw data; truncate physical parameters at positive values. AHP half-width is a waveform measure, not the direct decay constant of an AdEx adaptation variable.

## 5.3 What to implement as separate compartments

| Type | Minimal morphology for large network | Rich physiological version |
|---|---|---|
| SL | Soma + distal apical afferent + proximal apical association | Multi-apical tree, limited basal, branch-specific conductances and feedback inhibition |
| SP | Soma + distal apical Ia + proximal Ib + basal L3 | Reconstructions, AIS, active dendrites, perisomatic basket input, dendritic NMDA tests |
| DP | Soma + apical + basal | L3-specific morphology, long axonal tree and deep associational inputs |
| HZ, NG | Point neuron with cell-specific synaptic/late-spike dynamics | Axonal target domains, diffuse inhibition and GABA-B if supported |
| BT | Point with transient burst/adaptation | Bitufted dendrite, compartment targeting based on evidence |
| fMP/rMP | Point fast-spiking/regular-spiking differences | Compartmental morphology and intrinsic currents with soma versus dendrite target rules |

# 6. Piriform connection catalogue

## 6.1 Directed matrix

| Pre → post | Sign/receptors | Layer and topology | Physiology / quantitative constraints |
|---|---|---|---|
| M/T → SL | + AMPA/NMDA | L1a, distributed | Strong afferent unitary inputs, SL earlier spiking; less facilitating classically [C01][] [C02][] |
| M/T → SP | + AMPA/NMDA | L1a distal apical | Smaller average unitary sensory input; facilitating; sparse distributed inputs [C01][] [C02][] [C10][] (rat) |
| M/T → DP | + AMPA/NMDA | Distal apical branches reaching Ia | LOT stimulation excites 9/14 cells (64%; 9/9 SL and 12/12 SP), EPSC onset 2.4 ± 0.19 ms, threshold EPSC 14 ± 3 pA; direct input inferred from onset, not tested with drugs [C20][] |
| M/T → HZ | + AMPA/NMDA | L1a | Strong direct FF recruitment; depressing PPR ~0.81 at 50 ms [C03][] [C05][] |
| M/T → NG1 | + AMPA/NMDA | L1a | Strong facilitation PPR ~2.65 at 50 ms, later recruitment [C03][] [C05][] |
| M/T → BT | + weak | Ia dendrite if available | Group evoked input weak relative to HZ/NG; facilitating [C03][] [C05][] |
| M/T → deep NG, fMP, rMP | Mostly limited direct drive | Deep cells with little Ia arbor | Do not indiscriminately assign LOT inputs; some cells sample mixed layers [C03][] |
| SL → SL | weak/rare | L1b sparse | No detected response in 34 tested SLs from labeled SL population [C11][]; don't infer literal universal zero |
| SL → SP | + AMPA/NMDA | L1b, diffuse | Preferential feedforward associative excitation; labeled SL activation evoked EPSC in 17.4% of n=86 SPs (not pair p) [C11][] |
| SL → DP | + AMPA/NMDA | L1b/L3 | Optogenetic EPSCs in 33.3% of n=9 DPs; small sample [C11][] |
| SL → fMP3 | + glutamate | Layer III association | Strong drive recruits FB inhibition; paired and optogenetic evidence [C05][] [C11][] |
| SL → rMP/NG3 | + glutamate | L3 | Labeled SL populations excite these, rMP response weak; some inputs may be polysynaptic [C11][] |
| SP → SP | + AMPA/NMDA | Diffuse millimeter-scale L1b/basal contacts | Broad sparse recurrence, p <1% estimate and order thousands inputs; likely one bouton/pair in sampled circuit [C04][] |
| SP → DP; DP → SP/DP | + AMPA/NMDA; U | Association layers, recurrent and long-range | No source found that identifies these pairs. Electrical L2/3 stimulation evokes 75 ± 21 pA in DP (n=14), but SL cells may be the source [C20][]. Model separate E→E matrix; class-specific p U [C04][] [C11][] |
| SP/DP → SL | weak association | Limited proximal/basal SL dendrites | Relative total drive small; not strictly absent [C01][] [C11][] [C18][] |
| SP/DP → fMP2/3 | + glutamate | Deep layers | Strong recurrent excitation recruits powerful local inhibition; fMP3 PPR ~0.82 [C03][] [C04][] [C05][] |
| SP/DP → rMP, BT, NG2/3 | + glutamate | Local and associational dendrites | Distinct facilitation, EPSC decay, recruitment times; see cell table [C03][] |
| HZ → SL/SP | − GABA-A | Ia distal dendrite | Early FF GABAergic inhibition, moderately depressing outgoing train responses [C05][] |
| NG1 → SL/SP | − GABA-A; potential slow GABA component | Ia distal dendrites, spatially extended local inhibition | FF inhibition recruited later; outgoing depression strong during trains [C05][] |
| fMP3 → SL/SP | − GABA-A | Perisomatic/basket L2 | Strong FB, 17/53 nearby pairs (32%); average conductance ~1.965 ± 0.449 nS (n=16), slice [C05][] |
| fMP2 → nearby principal cells | − GABA-A | L2, local | Axons surround L2 somata [C03][]. Activating all PV cells inhibited 17/17 SL and 35/35 SP cells, more strongly in SP, but did not isolate fMP2 [C21][]; fMP2 p and synapse multiplicity U |
| rMP → principal cells | − GABA-A | Deep dendritic targets; proposed SST-like dendritic control | 3/31 nearby pairs (10%), 0.42 ± 0.12 nS (n=3) [C05][]. Activating SST cells inhibited 21/21 pyramidal cells [C22][], and 12/12 SP but only 8/57 SL cells [C21][]: do not use one probability for all principal cells [C03][] [C06][] |
| NG2/3 → principal cells | − GABA-A, test slow component; U | Local L2/3 dendritic regions | Late local inhibition proposed from axon position; no recording found [C03][] |
| BT → principal/interneurons | − GABA-A, target-specific | L2 local axons | 4/44 nearby principal cells (9%), 0.29 ± 0.004 nS (n=4) [C05][]. Activating VIP cells inhibited 86% of putative SST, 90% of putative PV and 88% of L2 pyramidal cells; equating VIP with BT cells is an inference [C03][] [C23][] |
| HZ/NG ↔ FF interneurons | − GABA-A | Layer I local | Mutual inhibition included in reduced model [M10][]; biological p/weights U |
| Deep interneuron → deep interneuron | − GABA-A; test gap junctions for FS | Local deep network | Activating SST cells inhibited ~95% of 43 other interneurons and 6/6 SST cells [C22][]. M-model includes FB→FB; other class-specific p/U [C03][] [M07][] [M10][] |
| Superficial → deep inhibitory populations or reverse | − GABA-A | Laminar overlap | Mostly U. VIP cells inhibit putative SST and PV cells, but links between layers were not tested [C23][]; only include specific hypotheses with sensitivity/ablation |
| Contralateral PCx ↔ PCx | + associational/commissural | Anterior commissure; ends in Ib and L3 | In rat, arises mainly in L2b of aPCx and ends mainly in the opposite pPCx [C24][]. Add for bilateral stimulation, sleep propagation; conduction delay and lateralization matter |
| AON, other olfactory cortex → PCx | + glutamate | Mainly L1b of aPCx | Direct input to 66/121 L2 pyramidal cells (55%), median 47.1 pA, and to 0/18 cells in pPCx [C26][]. Rat slices agree: 54/64 cells in aPCx, 2/9 in pPCx [C27][] (rat) |
| LEC, amygdala, orbitofrontal/related areas ↔ PCx | + long range, net inhibitory/excitatory effect via local targets | Association layers, region-dependent | LEC: direct input to 12/15 SP, 4/9 DP, 10/11 PV and 1/7 SST cells [C25][]. PCx → LEC, and two-way links with cortical amygdala, from rat tracing [C24][] (rat). Orbitofrontal link U. Model task input separately rather than attributing all effects to recurrence |
| PCx → OB | + glutamate onto diverse bulbar inhibitory targets | Centrifugal pathways from pyramidal cells | Cortical feedback and state switch [G22][] [S01][] (rat) |
| BF cholinergic → PCx | muscarinic/nicotinic modulation | Differential association vs afferent synaptic effects | Wake/low-ACh sleep model [S07][] (rat) [S08][] (rat) [M01][] |

## 6.2 Measured synaptic amplitudes, kinetics and plasticity constraints

| Measurement | Numerical value | Experimental interpretation |
|---|---|---|
| LOT→SL unitary EPSC | 70.7 ± 9.5 pA (n=29) | E, minimal afferent stimulation, SL [C01][] |
| LOT→SP unitary EPSC | 19.4 ± 2.3 pA (n=20) | E, ~3.6-fold smaller mean than SL [C01][] |
| Associational EPSC, SL | 42.6 ± 4.9 pA (n=10) | E, unitary inputs, not total average drive [C01][] |
| Associational EPSC, SP | 41.3 ± 8.4 pA (n=10) | E, similar unitary amplitudes, much stronger *aggregate* association input to SP [C01][] |
| Simultaneous SL:SP aggregate LOT-evoked EPSC slope | 2.41 ± 0.34 (n=6 pairs) | E; stimulated many fibers; not p or single weight [C01][] |
| SL:SP aggregate association response | slope 0.063 ± 0.017 (n=6) | E, differential aggregate recurrence [C01][] |
| Delay LOT EPSC | 1.11 ± 0.06 vs 1.47 ± 0.21 ms SL/SP | E, stimulation→onset, n=4 each [C01][] |
| Delay association EPSC | 1.76 ± 0.18 SL; 1.54 ± 0.10 SP ms | E, local layer stimulation→onset [C01][] |
| Stimulus→SL/SP AP peak | 3.9 ± 0.1 vs 8.7 ± 0.1 ms | E, weak LOT protocol, n=4 each [C01][] |
| Recurrent unitary EPSC | 36.2 ± 20.3 pA (SD, range 16–74, n=10) | E, optogenetic minimal stimulation, may favor large responses [C04][] |
| Recurrent quantal EPSC | 25 ± 10 pA (SD, n=11) | E, axonal release; single contact likely in typical examined recurrent pair [C04][] |
| Afferent quantal EPSC in same cells | 14 ± 4 pA (n=9) | E, more distal filtering possible [C04][] |
| Recurrent transmission success | 0.52 ± 0.047 (n=10) | E, lower bound on release probability in study, not all synapses [C04][] |
| fMP→SL/SP connection | 17/53 nearby pairs (32%), 137.6 ± 31.4 pA at +3 mV; 1.965 ± 0.449 nS | E, n=16 for conductance, high local p not global p [C05][] |
| FF and FB delays | FF earlier, FB isolated mean 7.00 ± 0.20 ms (13 experiments) | E, LOT stimulation to IPSC onset in slice; multi-step loop timing [C05][] |
| NG/HZ outgoing IPSC depression | 5th/1st amplitudes 18.7 ± 4.0% NG (n=7), 57.5 ± 3.3% HZ (n=3) | E, 20 Hz train [C05][] |
| L1a evoked EPSC onto HZ/NG/BT | 1,130 ± 256 / 212 ± 57 / 17 ± 4 pA | E, multi-fiber stimulation, −77 mV holding; not unitary [C05][] |
| rMP association facilitation | PPR 2.58 ± 0.30 at 50 ms, n=4 | E, EPSC decay ~8.1 ms; study fits facilitation decay ~115 ms; [C03][] |
| HZ vs NG1 PPR | 0.81 ± 0.08 vs 2.65 ± 0.25 (50 ms) | E, afferent input dynamics, n=6 vs 4 [C03][] |
| BT association / LOT inputs | PPR 2.13 ± 0.14 vs 2.70 ± 0.37 (50 ms) | E, n=12/6; EPSC decay 12.0 ± 1.3 ms [C03][] |
| GABA-B agonist suppression | Baclofen 100 µM residual association EPSC SL ~0.12, SP ~0.37 of baseline, afferent ~0.88/0.83 | E, pharmacological in slice, not endogenous sleep level [C01][] |
| NG1→SL/SP connection | 13/35 nearby pairs (37%); 0.68 ± 0.11 nS (n=7) | E, P18–25, error as printed [C05][] |
| HZ→SL/SP connection | 3/50 nearby pairs (6%); 0.92 ± 0.25 nS (n=3) | E, as above [C05][] |
| rMP→SL/SP connection | 3/31 nearby pairs (10%); 0.42 ± 0.12 nS (n=3) | E, as above [C05][] |
| BT→SL/SP connection | 4/44 nearby pairs (9%); 0.29 ± 0.004 nS (n=4) | E, as above [C05][] |
| SL→fMP connection | 5/31 nearby pairs (16%); 1.43 ± 0.61 nS (n=5) | E, as above [C05][] |
| SP→fMP connection | 6/33 nearby pairs (18%); 1.45 ± 0.70 nS (n=6) | E, as above [C05][] |
| fMP→SL/SP train depression | Fifth IPSC 52.4 ± 4.0% of the first (n=9) | E, 20 Hz [C05][] |
| Labeled SL cells→L3 interneurons | Responding cells: fast-spiking 9/13, regular-spiking 2/6, neurogliaform 12/15 | E, P21–28; not pair probabilities, some may be indirect [C11][] |
| Labeled SL cells→L1a NG, HZ and BT | No response in 6, 4 and 9 cells | E [C11][] |
| LOT PPR at 50 ms, SP vs SL | 3.66 ± 0.53 (n=12) vs 1.18 ± 0.08 (n=14) | E, error as printed [C02][] |
| LOT EPSC onset, SL/SP/DP | 2.0 ± 0.13, 2.2 ± 0.22, 2.4 ± 0.19 ms | E, SEM, P18–30, 31–35 °C; later than in [C01][] under other conditions [C20][] |
| LOT EPSC at threshold, SL/SP/DP | 31 ± 9, 12 ± 3, 14 ± 3 pA | E, SEM [C20][] |
| L2/3 stimulation, IPSC in SL/SP/DP | 198 ± 42, 159 ± 32, 323 ± 98 pA (n=8, 13, 14) | E, SEM; EPSC none, 39 ± 13 and 75 ± 21 pA: inhibition dominates [C20][] |
| PV population→SL and SP | 1.77 ± 0.45 nS (17/17 SL); 3.53 nS (35/35 SP) | E, SEM, P50–55, room temperature. The printed SP error, 2.95, looks like a misprint [C21][] |
| SST population→SL and SP | 0.55 ± 0.07 nS (8/57 SL); 1.20 ± 0.17 nS (12/12 SP) | E, SEM, as above [C21][] |
| VIP population→SST, PV and L2 pyramidal | 303 ± 57 (n=19), 35 ± 5.8 (n=9) and 61 ± 14 pA (n=14) | E, SEM, P19–35, 25–28 °C; SST and PV cells identified by electrical properties [C23][] |
| AON→L2 pyramidal EPSC | Unitary 14.9 ± 1.7 pA; population median 47.1 pA (66/121 cells) | E, SEM, 34 °C; inhibition-to-excitation ratio 0.71 ± 0.24 vs 3.74 ± 0.47 for recurrent input [C26][] |
| AON→SP and SL EPSC | 64.2 ± 15 (n=18) and 11.0 ± 3.0 pA (n=7) | E, SEM, P16–25 [C27][] (rat). Mouse: 4/4 SL cells responded [C26][] |
| Local excitatory pair probability, aPCx and pPCx | ~0.002 and ~0.006 | E, calcium imaging; authors say this may be an underestimate [C27][] (rat) |

**Mapping current to conductance:** g(nS) = |I(pA)| / |Vhold − Erev|(mV). For illustration only, at −70 mV with E_AMPA=0, 25 pA effective somatic quantum corresponds to ~0.36 nS (D); EPSCs measured at soma reflect cable filtering and imperfect clamp, so use a multicompartment simulation to fit actual local g. Do not assign a somatic measured EPSP or model mV weight to NEURON Exp2Syn as µS.

**Critical temporal motifs:** LOT → HZ/NG → distal dendrites produces early inhibition; subsequent SL/Pyr recruitment → deep FS gives feedback inhibition that shifts from dendrite to soma during sensory bursts [C05][] [C13][] (rat). Recurrent excitation can amplify coincident LOT input, but strong feedback curtails this amplification and maintains sparse ensembles [C04][] [S04][].

# 7. Odor encoding, learning and state physiology

## 7.1 Stimulus and coding parameterization

Represent each odor as an OR response spectrum A[g,c] (glomerulus g, concentration c) and latency L[g,c], plus respiration waveforms. Same odor at different concentrations should not be arbitrary independently sampled patterns.

| Variable | Scientific constraint | Suggested implementation |
|---|---|---|
| OR tuning affinity, efficacy, antagonism | Broad, overlapping OR tuning and recruitment with concentration are general knowledge, not shown by a source cited here (U). MC and TC thresholds differ: TCs respond at lower concentrations [G36][] | Fit measured OR/glomerular response profiles. P: saturating Hill curve Amax*c^n/(Khalf^n+c^n); for mixtures compare additive, competitive and empirical response models |
| Fraction active glom | Depends on concentration, stimulus and detection method | P: 3–30% activated with 10% reference, chosen to reproduce Stern model, not empirical universal values [M10][] |
| Onset timing | Mitral/tufted responses lock to the sniff and carry odor identity [G32][]; TCs fire earlier than MCs [G08][] [G13][] [G36][]; in cortex, synchrony carries intensity [S05][] | Sample rank-ordered latencies with concentration dependence and per-trial jitter |
| OSN drive correlation | Same glom shared input but independent spiking/release and adaptation | Use common rate envelope plus independent inputs; vary shared noise fraction, fit pairwise covariance |
| Baseline firing | State, concentration, neuron class dependent; Stern input uses 1.5 or 2 Hz baseline and 100 Hz peak with 50 ms decay (M) | Treat these as computational input generator parameters, not measured in-vivo MC and TC rates |
| Sniff rhythm | Respiration drives PCx low gamma [S06][]. Mean sniff cycle 358 ± 131 ms (SD), about 2.8 Hz (D), in awake mice during odor sampling [G32][]; 2–3 Hz in [S06][] | P: start 2–4 Hz quiet, sweep 4–12 Hz active exploration, replay empirically recorded waveforms when possible; phase not frequency alone |
| Temporal coding | In awake mice the set of active cells carries identity and its synchrony carries intensity; spike count does not change systematically with concentration. An early group of responses is largely concentration-invariant; a later group comes sooner as concentration rises [S05][]. Recurrent circuits support concentration-invariant coding [S04][] | Compare decoders for onset order, first 50 ms counts, 200 ms full sniff, temporal patterns and population membership |
| Distributed odor representations | Odors activate spatially distributed PCx ensembles without glom-like spatial map [C12][] (rat) [C14][]; 3–15% of cells responded to one odor in mouse [C14][]; about 10% raised their firing in rat [C12][] (rat) | Measure population and lifetime sparseness, pairwise overlap, spatial clustering, noise correlations and stability |
| Mixtures | PCx cells respond supralinearly to combinations of glomeruli [C07][]. Completion of a mixture with missing parts was not tested in [S10][], which used anesthesia to degrade input; nonlinear OR responses have no source here (U) | Compare single odor, binary/ternary mixture, omission, background, concentration and phase-jitter experiments |
| Recurrent excitation | Broad excitatory recurrence builds/selects ensemble and feedback inhibition suppresses later afferent recruitment [C04][] [S04][] | Ablate recurrent E→E and E→I separately and jointly; compare with equalized firing rate control |

**Sparseness metric:** for nonnegative rates r_i across n cells, use population sparseness (1 − (mean(r))²/mean(r²))/(1 − 1/n); define window, silence handling and bootstrap confidence intervals. Apply same to responses of one cell across odor set for lifetime sparseness. Do not use a single hard-coded percent active as the only validation, because response thresholds and sniff windows differ. [C12][] (rat) [C14][]

## 7.2 Plasticity and learning

| Site/process | Evidence / constraints | Modeling candidate |
|---|---|---|
| LOT→principal cell LTP | NMDA-dependent LTP at LOT synapses occurs only in a brief early postnatal window; association synapses keep it into adulthood, rat slice [S09][] | For adult use weak or gated afferent LTP relative to recurrence; measure both; distinguish juvenile critical period |
| Association E→E (Ib/III) | NMDA-dependent potentiation, larger with the cholinergic agonist carbachol; odor learning transiently strengthens transmission [S08][] (rat) [S09][] (rat) [S11][] (rat) | Weight-dependent Hebbian/STDP with NMDA/calcium gate, upper bounds, homeostatic normalization |
| Short-term plasticity | Cell- and pathway-specific facilitation/depression [C01][] [C02][] [C03][] [C05][] | Tsodyks–Markram per edge class; fit entire burst responses, not PPR alone |
| Intrinsic plasticity | Odor rule learning in rat reduces the spike afterhyperpolarization (earlier work by the same group, cited there). It also reduces paired-pulse facilitation at association synapses, seen 3 days after learning and gone 5 days later [S11][] (rat) | Reduce adaptation/AHP and alter association weights separately; compare learning vs arousal confounds |
| Inhibitory plasticity | Required to preserve sparse stable ensembles in many models; direct pathway-specific mouse PCx rules less constrained | P: homeostatic inhibitory STDP or scaling to target rates. Explicit hypothesis, not established PCx universal rule |
| OB sensory synapses | Odor **deprivation** raises release probability and quantal size at OSN synapses [G34][] (rat); effects of training were not tested there | Modify release efficacy and adaptation only as supported by training design; monitor responses to untrained odors |
| OB GC plasticity/adult neurogenesis | Learning increases spine density and strengthens olfactory-cortex input in the deep dendrites of adult-born GCs [S12][] | Slow turnover and input-specific weight evolution; separately model integration probability vs strengthening |
| PCx→OB feedback plasticity | Centrifugal inputs change bulbar computation and sleep-related synchrony [G22][] [S01][] (rat) [S12][] | Reward/state/experience-modulated synaptic updates onto GC vs dSAC; fit them independently |
| Neuromodulation | Cholinergic suppression affects intrinsic association synapses more than afferents in rat PCx: carbachol 100 µM cuts them by 68.7 ± 2.8% (n=11) against 8.2 ± 1.3% (n=6) [S07][] (rat); a model links bulbar and cortical ACh to olfactory learning [M01][] | Modulate recurrent release and neuronal adaptation separately; avoid binary complete removal of recurrence |
| Pattern completion | Odor responses degrade in OB but stay robust in PCx under ketamine/xylazine; this needs recurrent connections, in mice [S10][] | Train recurrent association on partial cue completion and noise robustness; anesthesia is not natural sleep |
| Representational drift | In awake mice responses drift 1.3 ± 1.2° per day (SD, 6 mice), and a cell keeps a response for 32 days with probability 6.6 ± 0.9%, despite behavioral stability. Daily exposure slows drift to 0.4° per day; fear conditioning does not slow it [S13][] | Random slow turnover/plasticity with stable downstream decoder, distinguish day-scale drift from within-session coding |

### A tractable plasticity hierarchy

1. No plasticity: fit intrinsic and synaptic transmission and stable E/I first.
2. Short-term facilitation/depression: use the measured 50-ms PPR and trains; infer utilization, recovery and facilitation separately.
3. Plastic recurrent SP/DP associative synapses; maintain fixed LOT→PCx and SL→Pyr control groups.
4. Add limited adult sensory and inhibitory plasticity in alternatives, then compare matched rates and discrimination.
5. Simulate acquisition under higher cholinergic tone, consolidation under reduced tone, recall under sensory drive. Compare no sleep, matched-duration quiet wake, random offline input and event-matched structured replay.
6. Add turnover, task value input and long timescale weight consolidation only after basic associative learning works.

P: bounded eligibility traces can use 10–30 ms pre/post timing constants; learning-rate sweep over 1e−4 to 1e−2 fractional update per event; slower synaptic scaling minutes to hours in biological time (accelerated for simulation with explicitly stated scaling). These are engineering priors, **not measured PCx STDP time constants or learning rates**. Rat physiology supports distinct afferent vs association plasticity [S08][] (rat) [S09][] (rat); a detailed plasticity rule must be separately fitted.

## 7.3 Wake, NREM/SWS, REM and oscillations

| Regime | Empirical signature | State-model variables |
|---|---|---|
| Quiet wake | Ongoing respiration-linked OB and PCx activity; PCx low gamma follows inhalation in awake mice | Actual or sampled respiration, background drive, afferent coupling, recurrent E/I and ACh |
| Active sniffing | Faster patterned inhalation and concentrated sampling, shifted response latencies | Alter sniff waveform, sensory drive, concentration; fit rates and odor-specific timing |
| OB gamma/beta | Gamma and beta vary with respiratory phase, behavioral context and GC/M/T contributions. In rat each sniff evokes early fast then later slow gamma, attributed to TCs and MCs; breathing in SWS and REM does not evoke them [S14][] (rat). Models: [M11][] [M12][] | Implement reciprocal inhibition and heterogeneity; compare spectral peaks and phase/amplitude rather than impose oscillations |
| PCx gamma | 30–60 Hz low-gamma respiration coupling, within broader 30–100 Hz gamma; 2–3 Hz respiratory rhythm in awake dataset; local feedback inhibitory network is crucial [S06][] | Recurrent E→FB→E loop with timing/kinetics and respiration-triggered inputs; gamma is lost under ketamine/xylazine; odors also evoke beta, quoted as 10–30 Hz in the text and filtered at 10–20 Hz in that study |
| NREM / SWS | Slow/delta <4 Hz for staging in rat; reduced response to odors; stronger coupling of PCx with other cortical and limbic areas; repeated PCx sharp waves [S01][] (rat) [S03][] (review). Stronger association synapses in sleep are proposed from falling ACh, not measured | Reduced sensory coupling rather than zero input, lower ACh proxy, altered background and adaptation, enhanced recurrence relative to afferents; allow spontaneous events |
| REM | Rat staging used 5–12 Hz theta; PCx sharp waves suppressed relative to SWS [S01][] | Separate state from NREM; sensory gating and neuromodulatory balance distinct; no fixed firing rate prescribed |
| PCx sharp waves | Rat: 90–173 ms, mean 110 ± 30 ms SD (8,395 events); ripple-like 150–250 Hz in L2; recurrent association current sinks [S01][] | P: tune event duration distribution and layer CSD without hardforcing frequency; test inhibitory subtype/gap-junction dependence |
| Sharp wave participation | Rat: ~31% of units (44/141) increased discharge synchrony in descending phase [S01][] | Event-relative spike participation and sequence; **not** 31% of every PCx cell per event |
| PCx-OB coupling in SWS | Simultaneous sharp waves in aPCx and OB and evidence of centrifugal drive; the 5.1 ms cortical lead was measured under urethane, not in sleep [S01][] (rat) | PCx→GC/dSAC feedback with physiologic delay; compare removing feedback and spontaneous bulbar oscillations |
| Mouse PCx sharp waves | Neuronal activity around sharp waves (events under 200 ms by definition), recorded under **urethane anesthesia**, not natural sleep [S02][] | Obtain natural-sleep mouse events and class-resolved data; use rat durations as comparative anchors only |
| Replay and consolidation | Replaying the trained bulb stimulation pattern in SWS strengthened the fear memory; the same replay in waking caused extinction; replaying a different pattern made the memory generalize. Disrupting PCx association synapses after training reduced precision, not strength [S15][] (rat) | Replay content, identity, fidelity and event timing as experimental variables; do not equate any sharp wave with verified spontaneous odor replay |

**State dependence is not just rate dependence.** ACh, NE, 5-HT, respiratory coupling, inhibitory gain, intrinsic conductances, feedback input and synaptic efficacy can vary independently. If implementing a sleep state-switch, store a vector of modulatory variables per state and transitions. Make model claim modest: parameter changes can reproduce dynamics; they do not prove causal molecular mechanisms unless experiments support them.

### State variables: proposed first sweep (P, all dimensionless relative to quiet wake)

| Control | Quiet wake | Active sensory/learning | NREM | REM |
|---|---:|---:|---:|---:|
| Afferent effective gain | 1.0 | 0.8–1.5 | 0.05–0.75 | 0.3–1.2 |
| Associational effective presynaptic gain | 1.0 | 0.5–1.2 | 1.0–2.5 | 0.5–1.5 |
| ACh proxy | 1.0 | 1–2 | 0.1–0.7 | 0.7–2 |
| Adaptation current factor | 1.0 | 0.5–1.5 | 0.7–2 | 0.5–1.5 |
| Background input variance | 1.0 | 0.5–2 | 0.5–3 | 0.5–3 |
| Deep feedback synapse gain | 1.0 | 0.7–1.5 | 0.5–2 | 0.5–2 |
| Synaptic learning gate | experiment-defined | high association learning | candidate replay-dependent | candidate low or distinct |

Motivation: [S01][] (rat) [S03][] [S07][] (rat) [S08][] (rat) [M01][]. Ranges are exploration choices not measured state multipliers; parameter degeneracy is likely. Use measured state-tagged activity and perturbations to infer gain instead of forcing expected output.

### Sleep observables to quantify

- Respiration, cortical and OB spectral power, phase amplitude coupling, coherence, event-triggered firing, CSD sink/source distribution, OB lead/lag and propagation.
- Event detection exactly defined: Manabe et al. used 2–20 Hz filtered LFP and threshold relative to baseline SD, duration window <200 ms, with layer-specific LFP recording [S01][] (rat). Match detection bands and thresholds when comparing to data.
- Replay: define odor-specific awake decoder/ensemble similarity; evaluate event decoding against shuffled sequences, event-matched surrogate spikes, population rate-matched controls, and chance label rotations. Test whether events favor experienced versus novel combinations, and whether replay is causal for subsequent recall. Sharp waves alone are insufficient.
- Spike-count and phase readouts should be accompanied by physical current dipole or electrode model when comparing LFP. Summing synaptic currents is a useful proxy, not volts at an electrode.

# 8. Parameter dictionary and initial numerical priors

## 8.1 Required fields for a reusable cell and connection database

| Entity | Required fields (store units and source for each) |
|---|---|
| Population | pop_id, region, layer, cell_type, marker_set, species, strain, sex, age, N, density, geometry/mask, coordinate system, glomerulus ID, sampling fraction, provenance |
| Morphology | section list, parent/child topology, length/diameter (µm), 3D coordinates, spine density, axon initial segment, dendrite targets, number of segments, d_lambda resolution |
| Passive physiology | Rm (Ω·cm²), Ra (Ω·cm), Cm (µF/cm²), gleak (S/cm²), Eleak (mV), measured Rin (MΩ), tau (ms), capacitance (pF), resting Vm |
| Active properties | Mechanism name, gbar by section (S/cm²), ionic reversal (mV), gating curves/time constants, calcium kinetics, Q10/reference temperature, initial gating states |
| Point model | C pF, Rin MΩ or gL nS, rest/threshold/reset mV, refractory ms, adaptation a nS/b pA/tau_w ms, exponential slope factor, burst rule, noise amplitude/time constant |
| Connectivity | pre/post pop, projection type, receptor, sign, anatomical section/position, p or K_in/K_out, distance kernel, glom relationship, axonal path length, contacts per pair, reciprocal constraint, seed |
| Chemical synapse | Erev mV, g_peak nS, rise/decay ms, delay ms, multicomponent ratios, receptor Mg dependence, failures, quantal size and variance, release sites, vesicle depletion, STP U/tau_rec/tau_fac |
| Gap junction | both endpoints and compartments, conductance nS, connectivity and reciprocity |
| Presynaptic modulator | receptor/target, basal release, modulation saturation, rise/decay, concentration-dependence, state-dependence |
| Plasticity | rule, site, pre/post traces, receptor/voltage gates, eligibility, learning rate, bounds, scaling, state/reward gating; time acceleration factor |
| State | respiration phase, state indicator, neuromodulator values, baseline drive, E/I scales, arousal transitions, replay gate, event detection criteria |
| Data/model provenance | exact paper/figure/table/ModelDB file and commit; value, units, statistics, protocol, evidence class E/D/M/P/U, notes and date |

Specific vs whole-cell units cannot be interchanged. Model capacitance = membrane area × specific capacitance, with spine-correction if warranted. Passive fit must predict input resistance and time constant simultaneously; in a single RC compartment tau(ms)=R(MΩ)×C(pF)/1000. Temperature and Q10 changes alter kinetics and should be applied consistently.

## 8.2 Generic receptor implementations and priors

Use a double-exponential conductance g(t) = normalized g_peak × [exp(−t/tau_decay) − exp(−t/tau_rise)] with tau_decay > tau_rise; if using NEURON Exp2Syn normalization is built in. Current I = g(t)(V − Erev), sign convention outward positive. NEURON commonly uses µS for point synapses (1 nS = 0.001 µS); HH channel density not µS.

These are **P values** for initial conductance-based implementation, except where explicitly linked to an E measurement or M model. They are intentionally broad and NOT a claimed physiological range for every pathway. Use measured EPSC/IPSC rise/decay under equivalent experimental conditions as calibration.

| Mechanism | Initial prior / sweep | Fit/notes |
|---|---|---|
| AMPA | E=0 mV, rise 0.2–1 ms, decay 2–8 ms; g_peak 0.1–2 nS for cortical single-contact initial fits | PCx interneuron EPSC decays measured 3.2–12 ms [C03][]; somatic filtering may make longer; SL strong afferent tail needs multiple contacts/strengths [C01][] |
| NMDA | E≈0, rise 1–5 ms, decay 40–150 ms; g_NMDA/g_AMPA sweep 0.1–2 | Voltage-dependent Mg block, test nonlinear branch amplification [C15][] (rat) [C16][] (rat); GC-spine NMDA is mechanistically important [G31][] (rat) |
| GABA-A fast | E_Cl initial −75 mV, sweep −85 to −60 mV; rise 0.3–2 ms, decay 5–20 ms; unitary effective g 0.2–3 nS | Determine compartment chloride and holding potential; deep fMP→principal measured ~2 nS effective [C05][] |
| NG slow GABA-A/B | E_Cl as above, consider GABA-B K reversal ~−90 mV; rise/decay 10–50/50–300 ms for slow branch | Explore diffuse neurogliaform signaling, do not assume universal slow-component amplitude [C03][] [C05][] |
| OSN presynaptic GABA-B/D2 | Saturating release multiplier within 0–1; rise/decay sweep 20–100/100–1,000 ms | Fit tonic and phasic effects [G07][] [G20][]; not GABA-A postsynaptic current |
| M/T→GC→M/T reciprocal spine | Separate AMPA/NMDA, local Ca/spike threshold, GABA conductance and local release probability | Fit spine release and recurrent inhibition; validate with pharmacology [G31][] (rat) |
| Gap junction | g=0–2 nS exploration | Fit coupling coefficient, allow zero and separate sister MC (measured) from ET/SAC coupling (disputed). [G16][] [G28][] (rat) [G38][] [G40][] |
| Synapse event latency | 0.5–2 ms local baseline + axonal delay; vary 1–10 ms long-range start | Fit direct synaptic latency, tract conduction and disynaptic circuit delays independently [C01][] [C05][] |
| High Pr depression (OSN) | U initial 0.5–0.9, recovery 100–1,000 ms | Pr estimate ~0.77 [G11][] (rat); U is model utilization not always Pr; fit train release |
| Facilitating LOT→NG1 or BT | U sweep 0.05–0.4, facilitation 50–300 ms, recovery 50–500 ms | Fit PPR >2, especially 50 ms [C03][]; don't use same U for all targets |
| Depressing LOT→HZ, assn→fMP3 | U sweep 0.2–0.8; tau_rec 50–500 ms; low/zero facilitation | Fit PPR ~0.8 [C03][] and train responses |
| Recurrence E→E | Effective somatic quantum g ~0.36 nS (D at −70 mV); P sweep 0.1–1.5 nS, integrate full branch fit | [C04][]; local synapse may be considerably stronger than soma-inferred value |
| Background input | P: colored noise / excitatory and inhibitory Poisson sources; vary mean and SD until in-vivo rate, Vm variance and correlations fit | Fit each state separately; avoid using generic independent noise to simulate synchronous sniff input |

Short-term release example: use a recovered fraction R and utilization u; at presynaptic spike u ← u + U(1−u) if facilitating; released amplitude proportional to uR, then R ← R(1−u); interspike recovery R→1 and u→baseline defined by chosen convention. Fit both paired pulses and five-pulse train. For stochastic multivesicular contacts separate deterministic STP resources and actual Bernoulli/binomial release.

## 8.3 Published biophysical numerical anchor: Li & Cleland OB model

Model [M03][] (published paper [G35][]) deliberately uses reduced MC morphology: soma 20 µm diameter × 25 µm length, primary dendrite 3.5 µm diameter × 370 µm length (5 compartments), lateral dendrite 3.4 µm × 500 µm (7 compartments), distal tuft 0.5 µm × 20 µm (1 compartment). Model parameters: Rm = 30 kΩ·cm², Cm = 1.2 µF/cm², Ra = 70 Ω·cm. These are **M** values, not the experimentally measured MC geometry above. Good for starting HH models with target-specific dendritic synapses; reproduce paper behavior before substituting individual reconstructions. [G35][] [M03][]

# 9. Published models and code inventory

**Important:** these are reproducible research models, not a single standardized model. I verified their ModelDB listings (and listed file names where repository trees were available). I did not run the code, inspect every mechanism or validate individual parameter values in the archives. Porting older MATLAB, GENESIS, C, Fortran, Python/Brian and NEURON models requires unit checking and regression tests. Follow license/attribution requirements of each archive.

| ID | Model/source | What is represented and what to extract | Code file or entry point |
|---|---|---|---|
| [M01][] | ModelDB 146813: de Almeida, Idiart & Linster (2013); Devore et al. (2014) | Integrated OB and PCx, cholinergic modulation; OSN/PG/MC apical/soma/GC and PCx FF/Pyr/FB circuits, learning | [GitHub](https://github.com/ModelDBRepository/146813), SetBulbParam.m, SetBulbSimpleParam.m, SetCortexParam.m, CreateBulb.m, CreateCortex.m, CreateOlfacSys.m; MATLAB |
| [M02][] | ModelDB 240364: Viertel & Borisyuk (2019), computational mammalian ET cell | Mechanistic bursting, intrinsic conductances/gates, bifurcation, stimulus response; derive ET channel density/equations as model starting point; conductances are in mS/cm², not S/cm² | [GitHub](https://github.com/ModelDBRepository/240364), ET.m, parameters.m, xpp/, ME-PCM/ |
| [M03][] | ModelDB 149739: Li & Cleland (2013) | Two-layer biophysical OB; GCs/MCs/PG-like inhibition, ACh; graded dendrodendritic mechanisms | [GitHub](https://github.com/ModelDBRepository/149739), Connect.hoc, GC_def.hoc, Background.hoc, CaT.mod, CaPN.mod, Caint.mod, GradNMDA.mod, GradeAMPA.mod; NEURON/MATLAB |
| [M04][] | ModelDB 151681: Migliore et al. (2014) | 3D distributed MC–GC OB; lateral dendrites, realistic network, synaptic plasticity; geometry and scaling | [GitHub](https://github.com/ModelDBRepository/151681); inspect archive README/HOC/Python/NMODL |
| [M05][] | ModelDB 2730: Davison, Feng & Brown (2003) | Detailed OB MC/GC network, dendrodendritic inhibition/odor responses | [GitHub](https://github.com/ModelDBRepository/2730), bulb.hoc, init.hoc, input.hoc, experiment_ddi_baseline.hoc, experiment_odour_baseline.hoc, kA.mod, kM.mod, cadecay.mod |
| [M06][] | ModelDB 97263: Migliore & Shepherd (2008) | Distributed dendrodendritic microcircuits, mitral dendritic action potentials | [GitHub](https://github.com/ModelDBRepository/97263); inspect model archive |
| [M07][] | ModelDB 266902: Traub, Tu & Whittington (2022 publication; model entry 2021) | Multicompartment L2/L3 pyramids, SL, multiple superficial/deep INs, LOT, cell assemblies/sharp waves. Particularly relevant for sleep mechanistic dynamics | [GitHub](https://github.com/ModelDBRepository/266902); integrate_L2pyr.f, integrate_L3pyr.f, integrate_semilunar.f, integrate_LOT.f, integrate_deepLTS.f, integrate_deepbask.f, integrate_supVIP.f, integrate_supng.f, fnmda.f, synaptic_map_construct.f, synaptic_compmap_construct.f, piriformECT10A.f, run.sh; Fortran |
| [M08][] | ModelDB 267013: Jones et al. (2020) | MC vs superficial projecting TC excitability and afferent synaptic mechanisms; do not confuse with local ET | ModelDB archive, comparative models and stimulus parameters. Needs `.mod` files from the separate Bhalla & Bower (1993) entry |
| [M09][] | ModelDB 267280: piriform + endopiriform circuit | Pyramids, multipolar cells, interneurons, coupling; use for event-generation hypotheses | [GitHub](https://github.com/ModelDBRepository/267280); verified example code/groucho_gapbld.f on ModelDB file browser |
| [M10][] | Stern, Bolding, Abbott & Franks (2018) | LIF PCx spiking network and phenomenological glomerular/mitral inputs; temporal→ensemble coding | [eLife source and executable supplements](https://elifesciences.org/articles/34831#supplementary-materials), C. This is a paper-supplement model, not asserted ModelDB accession. |
| [M11][] | ModelDB 185014: David, Fourcaud-Trocmé et al. (2015) | OB gamma-beta alternation, respiration and inhibitory mechanisms | [GitHub](https://github.com/ModelDBRepository/185014), model_granule_clean.py, model_mitral_clean.py, params_for_article_fig.py, reseau_mitral_granule_fig_param_dic.py, oscillation_analysis.py; older Brian/Python |
| [M12][] | ModelDB 185464: Osinski & Kay (2016) | Mitral/granule network beta and gamma as GC excitability changes | [GitHub](https://github.com/ModelDBRepository/185464), OB_params_GCE.txt, InitNetwork_GCE.m, OB_network_GCE.m, ParamSweep_GCE.m |
| [M13][] | ModelDB 143446: Wilson & Bower (1992) | PCx oscillations and temporal interactions; historical compartmental network | Piriform.g ships with GENESIS 2.3 under `Scripts/piriform`; the [GitHub](https://github.com/ModelDBRepository/143446) copy has only a readme and a screenshot |
| [M14][] | ModelDB 247188: Adams et al. (2018) | Top-down input, adult neurogenesis/odor learning | [GitHub](https://github.com/ModelDBRepository/247188), bulbpiri.m; MATLAB |
| [M15][] | ModelDB 261864: Imam & Cleland (2020) | EPL-inspired online learning and recall under odor interference, neural algorithm; reduced abstraction not full anatomy | Python reference, neuromorphic implementation |
| [M16][] | ModelDB 91387: Bathellier et al. (2006), Lagier et al. (2007) | Gamma from bulbar reciprocal inhibition; channel/synaptic timing sensitivity | C/C++ archive, parameter sweeps |
| [M17][] | ModelDB 64296: Rubin & Cleland (2006) | Single mitral cell dynamical mechanisms | ModelDB archive; fit responsivity and timing |
| [M18][] | ModelDB 181032: Trieu et al. (2015) | Polysynaptic interaction of piriform and hippocampal stages; context for downstream relay | ModelDB archive (adjacent network, not GL/PCx ground truth) |

### Additional model-driven references

- [G35][] Li & Cleland (2013), biophysical OB model; [G37][] Li & Cleland (2017), coupled-oscillator gamma model. [M03][] [M16][] contain alternative mechanisms for a gamma-generating network.
- Sethupathy, Rubin, Li & Cleland (2013), [A model of electrophysiological heterogeneity in periglomerular cells](https://doi.org/10.3389/fncom.2013.00049) (peer-reviewed computational paper); useful framework for PG diversity, not a substitute for CR/CB/SAC physiology.
- For molecular taxonomy, use [C19][] and the peer-reviewed whole-brain cell atlas as a complementary dataset (see [D01][]); for respiration and simultaneous PCx recordings, use [D02][] (CRCNS dataset pcx-1 referenced by Gonzalez et al. [S06][]).

## 9.1 Stern et al. (2018): directly reproducible point-neuron baseline

All quantities are published **M** parameters from Methods [M10][]; they should not be repurposed as anatomical counts or conductances. Most important baseline for checking whether recurrent feedback can transform glomerular onset latency into ensemble membership.

| Property | Published value |
|---|---|
| Simulated bulb | 900 glomeruli; 25 model MCs/glom (22,500 MC model units) |
| Input | Each glom onset latency distribution scaled by recruited fraction; 200 ms inhale; reference 10% glom active |
| MC rate | Baseline 1.5 or 2 Hz; step to 100 Hz then exponential recovery tau=50 ms; Poisson |
| PCx counts | 10,000 E pyramids, 1,225 FF inhibitory, 1,225 FB inhibitory |
| E→E K_in | 1,000 other pyramids, randomly sampled |
| FF→E K_in | 50 FF, randomly sampled |
| FB→E K_in | Nearest ~12 FB (local) |
| E→FB K_in | 1,000 pyramids, randomly sampled |
| FB→FB K_in | Nearest ~8 FB |
| FF→FF K_in | 50 random FF |
| MC→E/FF | Each MC projects to 25 targets sampled from E/FF; about 50 MC per E or FF receiver |
| LIF membrane tau | 15 ms |
| E rest voltage distribution | Gaussian mean −64.5 mV, SD 2 mV |
| FF/FB rest | −65 mV |
| Threshold/reset/refractory/clamp | −50 mV / −65 mV / 1 ms / −75 mV minimum |
| Synaptic current time constants | composite excitatory 20 ms, inhibitory 10 ms |
| E→E, E→FB current jump | 0.25, 1 mV (peak PSP ~0.1, 0.4 mV) |
| MC→E, MC→FF current jump | 10 mV each (peak PSP ~4 mV) |
| Inhibitory current jump | magnitude 10 mV (peak IPSP ~3 mV); follow code for sign and class-specific mapping |

The paper's printed inhibitory edge list duplicates FB→FB and does not explicitly list all destinations in its weight sentence; resolve from source before literal reproduction. Its weights incorporate membrane resistance and are in mV, not nS or µS. The E→E model p≈0.1 is a downscaled effective connectivity, considerably above biological whole-population estimates; the large K_in is maintained even in a reduced population. It combines SL and SP into one E class; expanding SL/SP requires refit rather than blindly preserving each total input. [C01][] [C04][] [M10][]

## 9.2 How to use ModelDB files in NetPyNE

1. Download the cited source archive or clone its ModelDBRepository version. Pin version/commit. Read README and paper Methods; identify parameters, mechanism files and units.
2. For HOC/NMODL models, build mechanisms with NEURON in a clean environment, test baseline single cells, then package in NetPyNE cell rules (sections and mechs) and synMech rules. Do not translate a point-model current weight into conductance without a single-synapse fit.
3. For Fortran/MATLAB/GENESIS models implement equations separately; first replicate voltage traces, f–I and synaptic step responses. For M07 use Fortran integration files and connection/compartment map constructors to distinguish cell types and placement.
4. For M01 use SetBulbParam.m and SetCortexParam.m (not just paper summary) to extract modulation, connectivity, weighting and short-term dynamics. For M02 separately inspect parameters.m and ET.m to reproduce theta bursting.
5. Build a provenance table for every imported field. Compare to experimental sources and note model constants that are fitting decisions. Refit if species, age, temperature, morphology or integration method changes.
6. For GPU/CoreNEURON, verify mechanisms and event/gap-junction support in installed version; benchmark CPU vs GPU on representative dendritic cell and network. Custom state events, pointers or mechanisms may require adaptation. No performance claims are made here.

# 10. Scaling, validation and research hypotheses

## 10.1 Model scales to run (P unless M stated)

| Phase | Suggested network | Goal |
|---|---|---|
| A | 1 glom: pooled OSN drive, 10–25 MC, 10–50 projecting TC, 5–30 ET, 20–200 PG + optionally SAC | Reproduce sensory response, ET relay, local inhibition; numbers illustrative, not mouse counts |
| B | 25–100 glom, spatial PG and SAC, MC/TC, 500–5,000 shared GCs/EPL INs | Contrast/gain, concentration and sister-cell synchrony |
| C | 100–900 glom input, 5,000–10,000 PCx neurons, FF/FB interneurons and SL/SP/DP separation | Rapid ensemble coding, convergence and concentration invariance |
| D | 500–2,851 glom, 10,000–100,000 PCx cells point/reduced, feedback | Learn odor representations, e.g. overlapping receptor patterns and omission |
| E | Add rich multicompartment cells selectively (fraction or local sector), preserve target-specific connectivity | Dendritic integration, sharp waves, laminar CSD and oscillations |
| F | Anatomically scaled whole bulb and PCx with distributed compute if justified | Quantitative predictions only after reduced models and independent validation |

Counts A–F are design choices informed by literature order of magnitude. Do not use these as inferred subtype abundance. For C, [M10][] is an explicitly published comparable scale. A functional single-glom model should share the deeper network in multi-glom simulations, rather than duplicating the same GC population per glom.

## 10.2 Connection and memory arithmetic

For population N_pre with K_in distinct presynaptic cells per receiver, p = K_in/N_pre and expected directed pairs = N_post × K_in. Contacts may multiply pairs by m; AMPA/NMDA on the same contact need not be separate anatomical connections.

For illustration, a PCx population of **400,000 excitatory cells in one hemisphere** (P, not measured count) and 2,000 recurrent inputs (historical inferred scale [C04][]) yields 800 million E→E directed pairs (D). Add 200 effective LOT axons (P used strictly as axon assumption) per excitatory cell: 80 million directed LOT→E pairs (D). This does not include inhibitory connections, SL-specific differences, DP, bilateral projections, multiple contacts or receptor instances. A 10,000 E reduced model with K_in=1,000 has 10 million E→E pairs.

If cells are downsampled by fraction s, choose which invariant matters:
- Preserve pair p: K shrinks, so mean recurrent drive falls unless weight increases; variance and convergence change.
- Preserve K: p grows; computational graph denser and local topology/coactivation may be distorted.
- Preserve expected input current and fluctuations: with independent inputs mean ∝ K w, variance ∝ K w²; cannot preserve both with a single weight rescale if K changes. Add fitted shared/background input, adjust conductance fluctuations, and report scaling.
- Preserve anatomical convergence per odor/g and per-cell class. Convergence and source number are not interchangeable with aggregate conductance.

A 32-byte-per-edge hypothetical sparse storage footprint gives 25.6 GB for 800 million pairs, before sections, mechanisms, delays, events, receptor state and activity buffers. This is an illustrative arithmetic lower-level budget, **not** NEURON/NetPyNE/CoreNEURON actual GPU memory or hardware capacity. Benchmark peak host/GPU memory and wall time as functions of neurons, sections, mechanisms, edges, events and recording. Never expect all 72 GB of a GPU to hold equivalent synapse counts without measuring implementation overhead.

## 10.3 Calibration checklist

| Level | Acceptance observables | Controls/ablations |
|---|---|---|
| Single cell | Rin, tau, Vm, AP waveform, rheobase, f–I, burst/adaptation, sag and rebound, dendritic attenuation, phase response | Compare E data from [G08][] [C01][] [C03][]; verify model independently of network drive |
| Single synapse | Peak/charge/kinetics, failures, PPR, train depression/facilitation, recovery; calcium and Vm dependence | AMPA/NMDA/GABA block; paired stimulation; validate somatic and local dendritic conductance |
| GL single | OSN→ET/M/T latency/peak, prolonged charge, PG timing, ET burst entrainment, feedback suppression, sister correlations | ET relay off; direct OSN→MC off; PG vs DA/GABA-B block |
| Multi GL | Response gain vs concentration, recurrent/lateral inhibition, TC/MC latency, decorrelation, sparsity | SAC off/GC off/EPL PV off separately; compare random vs overlap kernel |
| Cortex sensory | First-spike latency, layer and cell class response, EPSC/IPSC timing, ensemble size, coding fraction, identity/concentration decoding | Recurrence off; FF/FB off separately; matched-rate; shuffle glom projection |
| Learning | Acquisition curve, discrimination vs mixture similarity, pattern completion, memory precision, stability over intervals | Plasticity-off; sensory vs association learning; sham state change, reward-only vs structured activity |
| Sleep | State classification, low-frequency power, ripple band, event width/rate, cell recruitment, PCx→OB lag, replay decoder and memory metrics | Same rate/duration without sharp waves, shuffled replay, targeted E→E vs E→I gating, feedback cut |
| Generalization | Novel OR combinations, odors, concentrations, sniff frequencies, random network seeds, ages/preparations | Held-out conditions and split by animal/recording, not just trials |
| Fitting | Posterior/range of parameters, not just one optimum | Global sensitivity + profile likelihood; use multi-objective fitness and independent datasets |

## 10.4 Brainstorming matrix: questions worth testing

1. **Glom identity vs timing.** At fixed active glom count and spike rate, permute onset order. Does PCx odor decoding track the earliest few glomeruli? Compare SL and SP independently. [M10][] [S04][]
2. **Mixed ensembles.** Generate two odors sharing 10–90% glom activity. Does recurrent SP plasticity enable completion without collapse? Compare learned and novel mixtures, with equalized rate. [S10][]
3. **Roles of local vs long-range inhibition.** Compare ET→PG→M/T gating, SAC gain control and GC overlap inhibition. Which controls concentration invariance versus temporal decorrelation? [G16][] [G19][]
4. **Weak/strong afferents.** Same mean input with different tail distributions of LOT unitary weights. Does rare strong SL input seed recurrent assemblies? [C01][] [C10][] (rat)
5. **Target-specific STP.** Swap HZ and NG1 PPR; hold other connectivity. Does the temporal integration window shift independent of average inhibition? [C03][] [C05][]
6. **Cell types and temporal codes.** Set SL→SP weak vs strong, suppress SL alone, or eliminate SP recurrence. Investigate parallel, not necessarily serial, coding. [C18][]
7. **Dendritic computation.** Compare diffuse LOT placement to correlated inputs on specific branches; fit equivalent total synaptic current, test NMDA spike threshold, nonlinear mixture selectivity. [C15][] (rat) [C16][] (rat)
8. **State-specific consolidation.** Under lower ACh, association-dominated sharp waves might selectively reactivate learned ensembles. Are events spontaneous and specific rather than oscillatory noise? [S01][] (rat) [S07][] (rat) [S15][] (rat)
9. **Feedback directionality.** Is PCx replay able to reorganize bulbar inhibitory connectivity or does spontaneous OB activity seed PCx events? Compare cutting each direction and clamping PCx afferents. [G22][] [S01][] (rat)
10. **Stability over time.** Test whether recurrent completion and neurogenesis preserve category readout despite unit-level drift. [S10][] [S12][] [S13][]
11. **Anterior vs posterior.** Vary MC/TC ratio, associative density and cell types while maintaining E/I. Test early identity extraction vs contextual or mnemonic integration. [G36][] [C19][]
12. **Scale and identifiability.** Run fixed p and fixed K downscaling; compare decoding/replay and memory capacity as N grows. Which observables constrain organization rather than a degenerate weighted graph? [C04][] [M10][]

## 10.5 Prioritized missing-data extraction project

| Priority | Needed reading/extraction |
|---|---|
| P0 | Detailed figure/table values from G08, C01–C05; membrane properties of PG subtypes, ET, GC and deep pyramids; compute means, SD and n by preparation |
| P1 | Cell-type pairwise data for glomerular/PCx synapses, amplitudes at recording voltages, kinetics and burst STP; separate contact probability from Pr |
| P1 | Atlas counts for subregions and cell types using curated atlas metadata, histological boundaries and older stereology; cross-check stage/strain |
| P1 | Calculate M/T→PCx axon branching and degree distributions from tracing and functional mapping rather than hand-fitting uniform p |
| P2 | Extract a verified mechanism file inventory with exact gbar, gating, morphology and synapse placement from M02/M03/M05/M07; run each baseline |
| P2 | Import state-labeled PcX and OB recordings, respiration, LFP and spike data; use independent wake and sleep datasets |
| P3 | Actual sleep-associated state modulation of each intrinsic and synaptic parameter; learning-specific connection/plasticity rules; complete graph still unresolved |

---

# 11. Linked bibliography

The following primary papers, peer-reviewed reviews, model archives and one explicitly labeled preprint were used as anchors. In-text IDs are clickable. Papers precede model archives. Model archive listings are not experimental evidence in themselves.

## Glomerular and bulbar anatomy and physiology

- [G01][] — Weng Y, Zapiec B, Paredes R, Mombaerts P (2025). *Glomeruli of the Mouse Olfactory Bulb: Numbers, Sizes, Shapes.* Eur J Neurosci 62:e70327. Direct 3D count.
- [G02][] — Royet JP et al. (1988). *Morphometric study of the glomerular population in the mouse olfactory bulb: numerical density and size distribution along the rostrocaudal axis.* J Comp Neurol. Historical stereology.
- [G03][] — Bressel OC, Khan M, Mombaerts P (2016). *Linear correlation between the number of olfactory sensory neurons expressing a given mouse odorant receptor gene and the total volume of the corresponding glomeruli in the olfactory bulb.* J Comp Neurol 524:199–209.
- [G04][] — *Glomerular microcircuits in the olfactory bulb* (2009). Peer-reviewed circuit review.
- [G05][] — Richard MB, Taylor SR, Greer CA (2010). *Age-induced disruption of selective olfactory bulb synaptic circuits.* PNAS 107:15613–15618.
- [G06][] — Karnup et al. (2006). *Spontaneous field potentials in the glomeruli of the olfactory bulb: the leading role of juxtaglomerular cells.* Neuroscience. Rat slice and model.
- [G07][] — Shao et al. (2009). *Two GABAergic intraglomerular circuits differentially regulate tonic and phasic presynaptic inhibition of olfactory nerve terminals.* J Neurophysiol 101:1988–2001.
- [G08][] — Burton SD, Urban NN (2014). *Greater excitability and firing irregularity of tufted cells underlies distinct afferent-evoked activity of olfactory bulb mitral and tufted cells.* J Physiol 592:2097–2118.
- [G09][] — Hayar A, Karnup S, Shipley MT, Ennis M (2004). *Olfactory bulb glomeruli: external tufted cells intrinsically burst at theta frequency and are entrained by patterned olfactory input.* J Neurosci 24:1190–1199. Rat.
- [G10][] — Hayar et al. (2004). *External tufted cells: a major excitatory element that coordinates glomerular activity.* J Neurosci. Rat.
- [G11][] — Murphy GJ et al. (2004). *Sensory neuron signaling to the brain: properties of transmitter release from olfactory nerve terminals.* J Neurosci 24:3023–3030. Release probability and depression. Rat.
- [G12][] — De Saint Jan D et al. (2009). *External tufted cells drive the output of olfactory bulb glomeruli.* J Neurosci.
- [G13][] — Fukunaga I et al. (2012). *Two distinct channels of olfactory bulb output.* Neuron 75:320–329. Sniff-phase and inhibition.
- [G15][] — Kiyokage E et al. (2010). *Molecular identity of periglomerular and short axon cells.* J Neurosci 30:1185–1196.
- [G16][] — Banerjee A et al. (2015). *An interglomerular circuit gates glomerular output and implements gain control in the mouse olfactory bulb.* Neuron 87:193–207.
- [G17][] — Benito et al. (2018). *A pool of postnatally generated interneurons persists in an immature stage in the olfactory bulb.* J Neurosci.
- [G18][] — Isaacson JS, Strowbridge BW (1998). *Olfactory reciprocal synapses: dendritic signaling in the CNS.* Neuron 20:749–761. Rat.
- [G19][] — Burton SD (2017). *Inhibitory circuits of the mammalian main olfactory bulb.* J Neurophysiol 118:2034–2051. Peer-reviewed review.
- [G20][] — *Presynaptic gain control by endogenous cotransmission of dopamine and GABA in the olfactory bulb* (2017). Experimental.
- [G21][] — Whitesell JD et al. (2013). *Interglomerular lateral inhibition targeted on external tufted cells in the olfactory bulb.* J Neurosci 33:1552–1563. Rat.
- [G22][] — Boyd AM et al. (2012). *Cortical feedback control of olfactory bulb circuits.* Neuron 76:1161–1174.
- [G23][] — Halasz N, Greer CA (1993). *Terminal arborizations of olfactory nerve fibers in the glomeruli of the olfactory bulb.* J Comp Neurol. See also Klenoff & Greer (1998), [Postnatal development of olfactory receptor cell axonal arbors](https://pubmed.ncbi.nlm.nih.gov/9453669/). Rat.
- [G24][] — Kato HK et al. (2013). *Parvalbumin-expressing interneurons linearly control olfactory bulb output.* Neuron.
- [G25][] — Krosnowski K et al. (2012). *Diverse populations of intrinsic cholinergic interneurons in the mouse olfactory bulb.* Neuroscience 213:161–178.
- [G26][] — Gire DH et al. (2012). *Mitral cells in the olfactory bulb are mainly excited through a multistep signaling path.* J Neurosci.
- [G27][] — *Balancing extrasynaptic excitation and synaptic inhibition within olfactory bulb glomeruli* (2019). eNeuro 6:ENEURO.0247-19.2019. Rat.
- [G28][] — Hayar et al. (2005). *Olfactory bulb external tufted cells are synchronized by multiple intraglomerular mechanisms.* J Neurosci. Rat.
- [G29][] — Murphy et al. (2005). *Intraglomerular inhibition: signaling mechanisms of an olfactory microcircuit.* Nat Neurosci. Rat.
- [G30][] — *Intrabulbar projecting external tufted cells mediate a timing-based mechanism that dynamically gates olfactory bulb output* (2008). J Neurosci 28:9920–9928.
- [G31][] — Lage-Rupprecht et al. (2020). *Presynaptic NMDARs cooperate with local spikes toward GABA release from the reciprocal olfactory bulb granule cell spine.* eLife 9:e63737. Rat.
- [G32][] — Shusterman et al. (2011). *Precise olfactory responses tile the sniff cycle.* Nat Neurosci.
- [G33][] — Vaaga CE, Westbrook GL (2016). *Parallel processing of afferent olfactory sensory information.* J Physiol 594:6715–6732. Direct monosynaptic MC and ET input.
- [G34][] — *Experience-dependent modification of primary sensory synapses in the mammalian olfactory bulb* (2007). J Neurosci. Rat.
- [G35][] — Li G, Cleland TA (2013). *A two-layer biophysical model of cholinergic neuromodulation in olfactory bulb.* J Neurosci. [M03][].
- [G36][] — Igarashi KM et al. (2012). *Parallel mitral and tufted cell pathways route distinct odor information to different targets in the olfactory cortex.* J Neurosci 32:7970–7985.
- [G37][] — Li G, Cleland TA (2017). *A coupled-oscillator model of olfactory bulb gamma oscillations.* PLoS Comput Biol.
- [G38][] — Christie JM et al. (2005). *Connexin36 mediates spike synchrony in olfactory bulb glomeruli.* Neuron 46:761–772.
- [G39][] — Najac M et al. (2015). *Intraglomerular lateral inhibition promotes spike timing variability in principal neurons of the olfactory bulb.* J Neurosci 35:4319–4331.
- [G40][] — Liu S, Puche AC, Shipley MT (2016). *The interglomerular circuit potently inhibits olfactory bulb output neurons by both direct and indirect pathways.* J Neurosci 36:9604–9617.
- [G41][] — Sanz Diez A, Najac M, De Saint Jan D (2019). *Basal forebrain GABAergic innervation of olfactory bulb periglomerular interneurons.* J Physiol 597:2547–2563.
- [G42][] — Case DT et al. (2017). *Layer- and cell type-selective co-transmission by a basal forebrain cholinergic projection to the olfactory bulb.* Nat Commun 8:652.
- [G43][] — Castillo PE et al. (1999). *Multiple and opposing roles of cholinergic transmission in the main olfactory bulb.* J Neurosci 19:9180–9191.
- [G44][] — Kapoor V et al. (2016). *Activation of raphe nuclei triggers rapid and distinct effects on parallel olfactory bulb output channels.* Nat Neurosci 19:271–282.
- [G45][] — Zhou FW, Dong HW, Ennis M (2016). *Activation of β-noradrenergic receptors enhances rhythmic bursting in mouse olfactory bulb external tufted cells.* J Neurophysiol 116:2604–2614.

## Piriform anatomy, cell classes and connectivity

- [C01][] — Suzuki N, Bekkers JM (2011). *Two layers of synaptic processing by principal neurons in piriform cortex.* J Neurosci 31:2156–2166.
- [C02][] — Suzuki N, Bekkers JM (2006). *Neural coding by two classes of principal cells in the mouse piriform cortex.* J Neurosci 26:11938–11947.
- [C03][] — Suzuki N, Bekkers JM (2010). *Distinctive classes of GABAergic interneurons provide layer-specific phasic inhibition in the anterior piriform cortex.* Cereb Cortex 20:2971–2984.
- [C04][] — Franks KM et al. (2011). *Recurrent circuitry dynamically shapes the activation of piriform cortex.* Neuron 72:49–56.
- [C05][] — Suzuki N, Bekkers JM (2012). *Microcircuits mediating feedforward and feedback synaptic inhibition in the piriform cortex.* J Neurosci 32:919–931.
- [C06][] — Suzuki N, Bekkers JM (2010). *Inhibitory neurons in the anterior piriform cortex of the mouse: classification using molecular markers.* J Comp Neurol.
- [C07][] — Davison IG, Ehlers MD (2011). *Neural circuit mechanisms for pattern detection and feature combination in olfactory cortex.* Neuron 70:82–94.
- [C08][] — Sosulski DL et al. (2011). *Distinct representations of olfactory information in different cortical centres.* Nature 472:213–216.
- [C09][] — Miyamichi K et al. (2011). *Cortical representations of olfactory input by trans-synaptic tracing.* Nature 472:191–196.
- [C10][] — Franks KM, Isaacson JS (2006). *Strong single-fiber sensory inputs to olfactory cortex: implications for olfactory coding.* Neuron 49:357–363. Rat.
- [C11][] — Choy JMC et al. (2017; published online 2015). *Optogenetic mapping of intracortical circuits originating from semilunar cells in the piriform cortex.* Cereb Cortex 27:589–601.
- [C12][] — Poo C, Isaacson JS (2009). *Odor representations in olfactory cortex: “sparse” coding, global inhibition, and oscillations.* Neuron. Rat.
- [C13][] — Stokes CCA, Isaacson JS (2010). *From dendrite to soma: dynamic routing of inhibition by complementary interneuron microcircuits in olfactory cortex.* Neuron 67:452–465. Rat.
- [C14][] — Stettler DD, Axel R (2009). *Representations of odor in the piriform cortex.* Neuron.
- [C15][] — Bathellier B et al. (2009). *Properties of piriform cortex pyramidal cell dendrites: implications for olfactory circuit design.* J Neurosci 29:12641–12652. Rat.
- [C16][] — Kumar A et al. (2018). *NMDA spikes mediate amplification of inputs in the rat piriform cortex.* eLife 7:e38446.
- [C17][] — Srinivasan S, Stevens CF (2018). *The distributed circuit within the piriform cortex makes odor discrimination robust.* J Comp Neurol 526:2725–2743.
- [C18][] — Nagappan S, Franks KM (2021). *Parallel processing by distinct classes of principal neurons in the olfactory cortex.* eLife 10:e73668.
- [C19][] — Zeppilli S et al. (2025). *Single-cell genomics of the mouse olfactory cortex reveals contrasts with neocortex and ancestral signatures of cell type evolution.* Nat Neurosci 28:937–948.
- [C20][] — Large AM, Vogler NW et al. (2016). *Balanced feedforward inhibition and dominant recurrent inhibition in olfactory cortex.* PNAS 113:2276–2281.
- [C21][] — Jiang HH et al. (2021). *Target-specific control of piriform cortical output via distinct inhibitory circuits.* FASEB J 35:e21944.
- [C22][] — Large AM, Kunz NA et al. (2016). *Inhibition by somatostatin interneurons in olfactory cortex.* Front Neural Circuits 10:62.
- [C23][] — Canto-Bustos M et al. (2022). *Disinhibitory circuitry gates associative synaptic plasticity in olfactory cortex.* J Neurosci 42:2942–2950.
- [C24][] — Haberly LB, Price JL (1978). *Association and commissural fiber systems of the olfactory cortex of the rat.* J Comp Neurol 178:711–740. Rat.
- [C25][] — Pedroncini O, Federman N, Marin-Burgin A (2024). *Lateral entorhinal cortex afferents reconfigure the activity in piriform cortex circuits.* PNAS 121:e2414038121.
- [C26][] — Russo MJ et al. (2020). *Synaptic organization of anterior olfactory nucleus inputs to piriform cortex.* J Neurosci 40:9414–9425.
- [C27][] — Hagiwara A et al. (2012). *Optophysiological analysis of associational circuits in the olfactory cortex.* Front Neural Circuits 6:18. Recordings in rat.

## Learning, state and oscillations

- [S01][] — Manabe H et al. (2011). *Olfactory cortex generates synchronized top-down inputs to the olfactory bulb during slow-wave sleep.* J Neurosci 31:8123–8133. Rat.
- [S02][] — Katori K et al. (2018). *Sharp wave-associated activity patterns of cortical neurons in the mouse piriform cortex.* Eur J Neurosci 48:3246–3254.
- [S03][] — Barnes DC, Wilson DA (2014). *Sleep and olfactory cortical plasticity.* Front Behav Neurosci. Review.
- [S04][] — Bolding KA, Franks KM (2018). *Recurrent cortical circuits implement concentration-invariant odor coding.* Science.
- [S05][] — Bolding KA, Franks KM (2017). *Complementary codes for odor identity and intensity in olfactory cortex.* eLife.
- [S06][] — Gonzalez J, Torterolo P, Tort ABL (2023). *Mechanisms and functions of respiration-driven gamma oscillations in the primary olfactory cortex.* eLife 12:e83044.
- [S07][] — Hasselmo ME, Bower JM (1992). *Cholinergic suppression specific to intrinsic not afferent fiber synapses in rat piriform (olfactory) cortex.* J Neurophysiol 67:1222–1229.
- [S08][] — Hasselmo ME, Barkai E (1995). *Cholinergic modulation of activity-dependent synaptic plasticity in the piriform cortex and associative memory function in a network biophysical simulation.* J Neurosci. Rat.
- [S09][] — Poo C, Isaacson JS (2007). *An early critical period for long-term plasticity and structural modification of sensory synapses in olfactory cortex.* J Neurosci 27:7553–7558. Rat.
- [S10][] — Bolding KA et al. (2020). *Recurrent circuitry is required to stabilize piriform cortex odor representations across brain states.* eLife 9:e53125.
- [S11][] — *Reduced synaptic facilitation between pyramidal neurons in the piriform cortex after odor learning* (1999). Rat learning physiology. See also [Cellular correlates of olfactory learning in the rat piriform cortex](https://pubmed.ncbi.nlm.nih.gov/11392453/).
- [S12][] — Lepousez G et al. (2014). *Olfactory learning promotes input-specific synaptic plasticity in adult-born neurons.* PNAS.
- [S13][] — Schoonover CE et al. (2021). *Representational drift in primary olfactory cortex.* Nature 594:541–546.
- [S14][] — Manabe H, Mori K (2013). *Sniff rhythm-paced fast and slow gamma-oscillations in the olfactory bulb: relation to tufted and mitral cells and behavioral states.* J Neurophysiol 110:1593–1599. Rat.
- [S15][] — Barnes DC, Wilson DA (2014). *Slow-wave sleep-imposed replay modulates both strength and precision of memory.* J Neurosci 34:5134–5142. Rat.

## Datasets, model papers and provisional literature

- [D01][] — Yao et al. (2023). [A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain](https://doi.org/10.1038/s41586-023-06812-z). Nature. Allen ABC Atlas provides scRNA-seq and MERFISH data; use region masks, cell classifications and spatial metadata to estimate regional cell-type densities; scRNA-seq sampling proportions alone are not counts. Do not infer electrophysiology from markers alone.
- [D02][] — Bolding and Franks, CRCNS pcx-1 dataset: simultaneous OB/PCx extracellular recordings, respiration, odors at varied concentrations, opto-tagged VGAT+ cells and TeLC perturbations, and optogenetic OB stimulation. Source data for [S04][] and secondary analyses [S06][]; registration/terms may apply.
- [X01][] — Srinivasan S, Stevens CF (2017). *A quantitative description of the mouse piriform cortex.* bioRxiv 099002; PREPRINT (not peer reviewed). Included only so that provisional neuron-count estimate is transparent. See peer-reviewed related study [C17][].

### Linked citation definitions

[G01]: https://doi.org/10.1111/ejn.70327
[G02]: https://pubmed.ncbi.nlm.nih.gov/3372747/
[G03]: https://doi.org/10.1002/cne.23835
[G04]: https://pmc.ncbi.nlm.nih.gov/articles/PMC2771633/
[G05]: https://doi.org/10.1073/pnas.1007931107
[G06]: https://doi.org/10.1016/j.neuroscience.2006.05.068
[G07]: https://pmc.ncbi.nlm.nih.gov/articles/PMC2695638/
[G08]: https://doi.org/10.1113/jphysiol.2013.269886
[G09]: https://doi.org/10.1523/JNEUROSCI.4714-03.2004
[G10]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6729710/
[G11]: https://www.jneurosci.org/content/24/12/3023
[G12]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6666334/
[G13]: https://doi.org/10.1016/j.neuron.2012.05.017
[G15]: https://doi.org/10.1523/JNEUROSCI.3497-09.2010
[G16]: https://doi.org/10.1016/j.neuron.2015.06.019
[G17]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6596244/
[G18]: https://pubmed.ncbi.nlm.nih.gov/9581766/
[G19]: https://doi.org/10.1152/jn.00109.2017
[G20]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5340883/
[G21]: https://doi.org/10.1523/JNEUROSCI.3410-12.2013
[G22]: https://doi.org/10.1016/j.neuron.2012.10.020
[G23]: https://pubmed.ncbi.nlm.nih.gov/8277004/
[G24]: https://doi.org/10.1016/j.neuron.2013.08.036
[G25]: https://doi.org/10.1016/j.neuroscience.2012.04.024
[G26]: https://doi.org/10.1523/JNEUROSCI.5580-11.2012
[G27]: https://doi.org/10.1523/ENEURO.0247-19.2019
[G28]: https://pubmed.ncbi.nlm.nih.gov/16148227/
[G29]: https://pubmed.ncbi.nlm.nih.gov/15696160/
[G30]: https://doi.org/10.1523/JNEUROSCI.3082-08.2008
[G31]: https://doi.org/10.7554/eLife.63737
[G32]: https://www.nature.com/articles/nn.2877
[G33]: https://doi.org/10.1113/JP272755
[G34]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6673126/
[G35]: https://pmc.ncbi.nlm.nih.gov/articles/PMC3711624/
[G36]: https://pmc.ncbi.nlm.nih.gov/articles/PMC3636718/
[G37]: https://doi.org/10.1371/journal.pcbi.1005760
[G38]: https://doi.org/10.1016/j.neuron.2005.04.030
[G39]: https://doi.org/10.1523/JNEUROSCI.2181-14.2015
[G40]: https://doi.org/10.1523/JNEUROSCI.1763-16.2016
[G41]: https://doi.org/10.1113/JP277811
[G42]: https://doi.org/10.1038/s41467-017-00765-4
[G43]: https://doi.org/10.1523/JNEUROSCI.19-21-09180.1999
[G44]: https://doi.org/10.1038/nn.4219
[G45]: https://doi.org/10.1152/jn.00034.2016
[C01]: https://doi.org/10.1523/JNEUROSCI.5430-10.2011
[C02]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6674875/
[C03]: https://doi.org/10.1093/cercor/bhq046
[C04]: https://doi.org/10.1016/j.neuron.2011.08.020
[C05]: https://doi.org/10.1523/JNEUROSCI.4112-11.2012
[C06]: https://doi.org/10.1002/cne.22295
[C07]: https://doi.org/10.1016/j.neuron.2011.02.047
[C08]: https://doi.org/10.1038/nature09868
[C09]: https://doi.org/10.1038/nature09714
[C10]: https://doi.org/10.1016/j.neuron.2005.12.026
[C11]: https://doi.org/10.1093/cercor/bhv258
[C12]: https://doi.org/10.1016/j.neuron.2009.05.022
[C13]: https://doi.org/10.1016/j.neuron.2010.06.029
[C14]: https://doi.org/10.1016/j.neuron.2009.09.005
[C15]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6665100/
[C16]: https://doi.org/10.7554/eLife.38446
[C17]: https://doi.org/10.1002/cne.24492
[C18]: https://doi.org/10.7554/eLife.73668
[C19]: https://doi.org/10.1038/s41593-025-01924-3
[C20]: https://doi.org/10.1073/pnas.1519295113
[C21]: https://doi.org/10.1096/fj.202100757R
[C22]: https://doi.org/10.3389/fncir.2016.00062
[C23]: https://doi.org/10.1523/JNEUROSCI.1369-21.2021
[C24]: https://doi.org/10.1002/cne.901780408
[C25]: https://doi.org/10.1073/pnas.2414038121
[C26]: https://doi.org/10.1523/JNEUROSCI.0965-20.2020
[C27]: https://doi.org/10.3389/fncir.2012.00018
[S01]: https://doi.org/10.1523/JNEUROSCI.6578-10.2011
[S02]: https://doi.org/10.1111/ejn.14099
[S03]: https://doi.org/10.3389/fnbeh.2014.00134
[S04]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6492549/
[S05]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5438247/
[S06]: https://doi.org/10.7554/eLife.83044
[S07]: https://doi.org/10.1152/jn.1992.67.5.1222
[S08]: https://pubmed.ncbi.nlm.nih.gov/7472421/
[S09]: https://pubmed.ncbi.nlm.nih.gov/17626216/
[S10]: https://doi.org/10.7554/eLife.53125
[S11]: https://pubmed.ncbi.nlm.nih.gov/10493761/
[S12]: https://doi.org/10.1073/pnas.1404991111
[S13]: https://doi.org/10.1038/s41586-021-03628-7
[S14]: https://doi.org/10.1152/jn.00379.2013
[S15]: https://doi.org/10.1523/JNEUROSCI.5274-13.2014
[M01]: https://modeldb.science/146813
[M02]: https://modeldb.science/240364
[M03]: https://modeldb.science/149739
[M04]: https://modeldb.science/151681
[M05]: https://modeldb.science/2730
[M06]: https://modeldb.science/97263
[M07]: https://modeldb.science/266902
[M08]: https://modeldb.science/267013
[M09]: https://modeldb.science/267280
[M10]: https://doi.org/10.7554/eLife.34831
[M11]: https://modeldb.science/185014
[M12]: https://modeldb.science/185464
[M13]: https://modeldb.science/143446
[M14]: https://modeldb.science/247188
[M15]: https://modeldb.science/261864
[M16]: https://modeldb.science/91387
[M17]: https://modeldb.science/64296
[M18]: https://modeldb.science/181032
[X01]: https://doi.org/10.1101/099002
[D01]: https://alleninstitute.github.io/abc_atlas_access/
[D02]: https://crcns.org/data-sets/pcx/pcx-1

