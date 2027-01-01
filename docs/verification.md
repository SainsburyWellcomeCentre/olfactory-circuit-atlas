# Verification record

Five passes, 31 December 2026 to 1 January 2027. They cover both atlas files. Their tables, cells and connections hold the same content, so one check applies to both. All corrections below were **applied to both files on 1 January 2027**.

**Checking is still incomplete.** Do not treat a number as verified unless it is listed under "Confirmed" below. IDs such as `G08` are defined in [references.md](references.md).

| What was checked | Result |
|---|---|
| Bibliography | All 107 entries exist. Two had wrong details (`G07`, `G11`), now fixed. |
| Papers | 88, all in full text. The last 16 (`G38` to `G45`, `C20` to `C27`) were added on 1 January 2027. `S02`, `S13`, `G20` and `G33`, first read as a preprint or thesis, have now been read as published; no recorded value changed. |
| ModelDB archives | All 17 downloaded and their file lists read. Every file the atlas names exists except `Piriform.g` (`M13`). Every model number the atlas quotes (`M02`, `M03`, `M10`) was checked. The atlas quotes no numbers from the others. No model was run. |
| Connections | 63 rows: 53 supported, 7 partly, 3 unchecked. |
| Wording of the cell, coding, plasticity and state tables | Read sentence by sentence; 31 statements reworded. Some were checked against abstracts only: see "Wording check" below. |

Method: each number was searched for in the paper's text and compared with the atlas. "Confirmed" means the same value, for the same quantity, appears in the source. PubMed Central and the *J Neurosci* site refuse automated reading, including on a second try, and we do not work around that. The second pass used open copies instead: the public PMC open-data bucket, bioRxiv, and university repositories. The third pass read the last 19 papers, plus Klenoff & Greer (1998), from PDFs supplied by hand. The fourth pass read 16 further papers, since added to the atlas, and the published versions of four papers.

## Corrections applied

The first column is what the atlas said before. All 19 were made in both atlas files.

| Earlier atlas statement | What the source says | Change made |
|---|---|---|
| `G07` was published in *J Neurosci* | *J Neurophysiol* 101:1988-2001 | Fix the journal |
| `G11` is titled "High release probability of olfactory nerve terminals" | "Sensory neuron signaling to the brain: properties of transmitter release from olfactory nerve terminals" | Fix the title |
| Intrabulbar tufted pathway gives "net timing-gated inhibition" on the homologous map (row OB20) | `G30`: the mitral response is **potentiated** when tufted activity comes before nerve stimulation and inhibited when it comes after. The recorded effect is within the glomerulus. | Rewrite the row; do not code it as inhibitory |
| Davison & Ehlers' ~200 glomeruli and Franks' ~200 afferent inputs are separate constraints (sections 1.2, 4.1, 4.2) | `C04` cites `C07` for its ~200. It is one estimate, not two. `C04` also gives about 5 contacts per afferent axon, citing earlier work. | Count it once; add contacts per axon |
| "Five broad classes" of interneuron, citing `C03` and `C06` | `C03` finds 5 classes from physiology; `C06` finds 6 from molecular markers | State both |
| Mouse sharp-wave activity (`S02`) is listed among wake and sleep states without a caveat | Recorded under **urethane anaesthesia** | Label it; it is not natural sleep |
| Intrinsic cholinergic neurons are "sparse" in "multiple layers" (`G25`) | "A significant number", mainly in the glomerular and external plexiform layers | Reword |
| `M02` gives conductances (atlas standard unit is S/cm²) | `parameters.m` uses **mS/cm²**, with a capacitance of 21 µF/cm² | Record the unit; convert on export |
| `M13` entry point is `Piriform.g` in its GitHub repository | The repository has only a readme and a screenshot. The file ships with GENESIS 2.3. | Fix the location |
| `M08` archive can be used as is | Its README requires `.mod` files from a separate Bhalla & Bower (1993) entry | Add the dependency |
| `S07` is cited for acetylcholine, noradrenaline and serotonin effects in the **bulb** (OB28, OB29) | `S07` is about acetylcholine in rat **piriform** cortex | Removed from both rows; now `G41` to `G45` |
| ~11,000 axons per glomerulus, ~18 contacts per axon and the derived ~198,000 contacts, citing `G33` and `G23` | `G33` only repeats the first two, citing two rat papers and a 2004 book we have not read. Neither rat paper contains them: `G23` quotes 25,000 axons from a 1949 study and measures 8.1 varicosities and boutons per axon; Klenoff & Greer (1998) count 27 branch points and varicosities in adults. | First two marked unverified; the product removed |
| `C06` and `C15` cited for input from the opposite piriform (PCx28) | Neither paper studies it | Replace the citations |
| `C06` and `S07` cited for anterior olfactory nucleus input (PCx29) | Neither paper studies it | Replace the citations |
| `S03` and `S07` cited for entorhinal, amygdala and orbitofrontal connections (PCx30) | Neither paper shows them | Replace the citations |
| `G18` cited for coupling between sister mitral cells (OB11) | `G18` shows inhibition between mitral cells through granule cells, not coupling | Remove from this row |
| 45.0 ± 1.4% and 20.4 ± 9.0% of labelled cells come from "the marker study" (`C06`) | The values are right, but they are printed in `C03`. `C06` gives each marker separately. | Cite `C03` |
| `G20` cited for periglomerular cells acting on sensory nerve terminals (OB15) | `G20` activates short-axon cells, and its control experiment argues against a periglomerular route | Remove from this row; `G07` and `G29` support it |
| `G33` cited for direct input to projecting tufted cells (OB2) | `G33` records only mitral and external tufted cells | Remove from this row; `G08` supports it |

**Withdrawn.** The first pass doubted that ~532,000 neurons (`X01`) is a per-hemisphere count, from the abstract alone. The body says "all these measures were for one hemisphere" and "about a million" in total. The atlas was right. The peer-reviewed `C17` reports the same counts from 3 mice, so the atlas now cites `C17` first.

## Wording check

The fifth pass compared each factual statement in sections 2.1, 5.1, 5.2, 7.1, 7.2 and 7.3 with its cited papers. No recorded number was wrong. These statements said more than their sources, or cited the wrong one:

| Statement in the atlas | What the source says | Change made |
|---|---|---|
| External tufted cells are distinct from tufted cells that project to cortex | `G36` traced tufted cells at the glomerular/external plexiform border to the anterior olfactory nucleus, anterior piriform and olfactory tubercle, with few branches | Noted in sections 1.1 and 2.1; the two populations stay separate for modelling |
| Tufted projections are "biased" towards anterior areas | `G36`: no traced tufted cell reached medial or posterior areas | Stated plainly in sections 2.1 and 4.1 |
| Internal tufted cells have "possible MC-like traits" | Not shown by the cited papers | Marked U |
| Mitral cells: synchronization, citing `G09` | `G09` is about external tufted cells; `G12` shows the mitral bursts | Citation replaced. Subthreshold oscillation and dendritic spike propagation noted as unsourced |
| External tufted bursting uses persistent Na, h and low-threshold Ca | `G09` (rat): needs persistent Na; continues without low-threshold Ca spikes. The h current comes from the model `M02` | Reworded |
| PV cells give "broad normalization" | `G24`: broadly tuned, and scale mitral responses linearly without changing odour preference | Reworded here and in OB24 |
| Glia clear transmitter and buffer K, citing `G04`, `G19` | `G04` says only that glial cells surround glomeruli | Marked U |
| Calretinin cells are "adult-born" | `G17`: mostly born after birth, continuing into adulthood | Reworded |
| Receptor tuning and recruitment with concentration, citing `G03`, `G32` | `G03` counts neurons; `G32` used one dilution | Marked U; citations removed |
| Early activity predicts identity, later activity intensity | `S05`: the set of active cells carries identity, their synchrony carries intensity | Reworded |
| Pattern completion affects mixture coding, citing `S04`, `S10` | Neither tested mixtures | Reworded; `C07` kept |
| Bulb-to-piriform LTP "declines strongly" in the first month | `S09` (rat): occurs only in a brief early window | Reworded |
| Odour learning changes facilitation (`S11`) | Facilitation falls 3 days after learning and is normal again 5 days later; the excitability change is earlier work it cites | Direction and time course added |
| Sensory synapses change with experience (`G34`) | The experiment was odour deprivation, in rat | Stated |
| Cholinergic manipulation changes learning, citing `M01` | `M01` is a model | Labelled as a model |
| Sleep strengthens association transmission (`S01`, `S03`) | `S03` reports stronger coupling between areas and proposes stronger association synapses from falling acetylcholine | Reworded; marked as proposed |
| Replay affects strength and precision (`S15`) | Replaying the trained pattern raises strength; disrupting association synapses lowers precision | The two effects separated |
| Immature cells: do not infer new neurons | `C19`: most numerous in posterior piriform, and generated before birth | Stated |

The other changes add a detail from the same source, such as the 33% and 67% shares of GAD65-positive periglomerular cells (`G07`).

**How far this check goes.** The PDFs had been cleared, so sources were read again from open copies where these exist. Full text was used for `G03`, `G04`, `G15`, `G16`, `G21`, `G22`, `G24`, `G25`, `G26`, `G31`, `G32`, `G36`, `C04`, `C07`, `C08`, `C09`, `C12`, `C13`, `C16`, `C18`, `C19`, `S02` to `S06`, `S10`, `S13` and `M10`. Only the abstract could be reread for `G07`, `G08`, `G09`, `G10`, `G11`, `G12`, `G13`, `G17`, `G18`, `G19`, `G34`, `C01`, `C02`, `C03`, `C05`, `C06`, `C11`, `C14`, `S01`, `S07`, `S08`, `S09`, `S11`, `S12`, `S14` and `S15`. `G05`, `G06`, `G28` and `C15` could not be reread. Their recorded numbers were confirmed in full text in earlier passes, listed below.

## Missing context

**Rat studies.** The atlas is about the mouse, but these cited papers are rat studies: `C24`, `C27` (recordings), `G06`, `G09`, `G10`, `G11`, `G18`, `G21`, `G23`, `G27`, `G28`, `G29`, `G31`, `G34`, `C10`, `C12`, `C13`, `C15`, `C16`, `S01`, `S07`, `S08`, `S09`, `S11`, `S14`, `S15`. `G26` used both species. Both atlas files now mark each citation of a rat-only source with "(rat)". The release probability of 0.77 (`G11`), the strong single-axon inputs (`C10`) and the linear dendrites (`C15`) are the ones most likely to be mistaken for mouse values.

**Mouse first.** Mouse values take priority. A rat value is used only where no mouse value has been found, and always carries a flag. What this changes so far:

| Quantity | Mouse | Rat, flagged |
|---|---|---|
| External tufted input resistance | 225.3 ± 19.5 MΩ, n = 40 (`G33`); 125 ± 70 MΩ, n = 34 (`G12`). 190.5 ± 16.6 MΩ, n = 8 (`G45`). These disagree; keep all. | 194 ± 32 MΩ, n = 12 (`G10`) |
| Sensory axon release | Paired-pulse ratio at 100 ms: 0.5 ± 0.05 onto mitral and 0.6 ± 0.04 onto external tufted cells, 6 pairs (`G33`) | Release probability 0.77 (`G11`). No mouse release probability found yet. |
| Mitral ↔ granule cell connection | Mitral → granule in 2/50 pairs, 4% (`G24`) | Reciprocal release mechanism (`G31`) |
| External tufted Vrest and soma area; cells per glomerulus | None found yet | `G10`; `G06` |
| Sharp waves | Under 200 ms by definition, urethane anaesthesia (`S02`) | All natural-sleep values (`S01`) |
| Acetylcholine effect on piriform synapses | None found yet | `S07`, `S08` |

"None found yet" describes the sources in this atlas plus a few brief searches. It is not a full literature search.

Connections supported here only by rat evidence, and so needing a flag: OB10, OB22, PCx28, PCx32.

**Young animals.** The main sources of slice values used juvenile mice: `G08` at postnatal days 13 to 20, `C01` and `C05` at days 18 to 25, `C11` at days 21 to 28, `C03` at days 14 to 25. None of these is adult.

**Anaesthesia in the sleep paper.** `S01` recorded the sharp-wave durations, event count and participating units in freely behaving rats. Its 5.1 ms lead of cortex over bulb was measured under urethane.

**No inhibitory output was recorded in `C03`.** It is cited for what several interneurons inhibit (PCx21, PCx23, PCx24), but it shows only where their axons go.

**Sample sizes.** The spike-shape values from `G08` come from 10 mitral and 12 tufted cells, fewer than the 35 and 28 behind its passive properties. The time for the afterhyperpolarisation to recover uses n = 35 for mitral cells.

**Type of error.** `C07`'s 10.5 ± 6.4% is a mean ± SEM across 8 neurons.

## Measurements added to the atlas

These were missing and are now in both files, mostly in sections 3.3 and 6.2 of the Markdown atlas.

| Quantity | Value | Source |
|---|---|---|
| Mitral → parvalbumin cell connection probability, within 200 µm | 34/59 pairs (58%) | `G24`, mouse |
| Parvalbumin → mitral probability, where the forward connection exists | 14/17 pairs (82%) | `G24` |
| Mitral → parvalbumin EPSC | 111.6 ± 29.6 pA; decay 1.3 ± 0.8 ms | `G24` |
| Parvalbumin → mitral IPSC conductance | 1.1 ± 0.5 nS, range 0.1 to 4.8 | `G24` |
| Electrical coupling, external tufted → mitral and mitral → external tufted | 1.4 ± 1% and 2.4 ± 3.9% | `G12`, mouse |
| L1a neurogliaform → SL/SP | 13/35 pairs (37%); 0.68 ± 0.11 nS (n = 7) | `C05`, mouse |
| Horizontal → SL/SP | 3/50 pairs (6%); 0.92 ± 0.25 nS (n = 3) | `C05` |
| Regular-spiking multipolar → SL/SP | 3/31 pairs (10%); 0.42 ± 0.12 nS (n = 3) | `C05` |
| Bitufted → SL/SP | 4/44 pairs (9%); 0.29 ± 0.004 nS (n = 4) | `C05` |
| SL → fast-spiking multipolar | 5/31 pairs (16%); 1.43 ± 0.61 nS (n = 5) | `C05` |
| SP → fast-spiking multipolar | 6/33 pairs (18%); 1.45 ± 0.70 nS (n = 6) | `C05` |
| Train depression of multipolar → SL/SP | Fifth IPSC is 52.4 ± 4.0% of the first at 20 Hz (n = 9) | `C05` |
| Labelled SL cells → layer 3 interneurons | Fast-spiking 9/13, regular-spiking 2/6, neurogliaform 12/15 cells responded (not pair probabilities) | `C11`, mouse |
| Labelled SL cells → L1a neurogliaform, horizontal, bitufted | No response in 6, 4 and 9 cells | `C11` |
| Neurons per hemisphere, anterior and posterior piriform | 277,643 ± 16,208 and 254,948 ± 14,303 (3 mice) | `X01`, preprint |
| Tufted and mitral response latency to TMT odour | 108 ± 12 and 252 ± 12 ms | `G36`, mouse |
| Paired-pulse ratio at 50 ms, bulb input to SP and SL cells | 3.66 ± 0.53 (n = 12) and 1.18 ± 0.08 (n = 14) | `C02`, mouse |
| GABAergic share of neurons in layers 1a, 1b, 2a, 2b, 3 | 77.4, 27.5, 4.3, 7.0 and 21.4% | `C06`, mouse |
| Piriform cells responding to one odour | 3 to 15% | `C14`, mouse, in vivo |
| Single bulb axon onto a pyramidal cell | Median ~60 pA; quantum ~12 pA; about 5 contacts | `C10`, rat |
| Electrical coupling between external tufted cells | ~2% | `G28`, rat |
| Cortical fibres → periglomerular cells and → superficial short-axon cells | Direct excitation (missing connections) | `G22`, mouse |
| Cortical fibres → mitral and external tufted cells | No direct fast excitation found; inhibition through other cells | `G22` |
| Sensory neurons per receptor gene | 17-fold range across 11 genes | `G03`, mouse |
| Trial-to-trial jitter of mitral/tufted responses, awake | 12 ms on average | `G32`, mouse |
| Nerve-evoked EPSC, mitral and external tufted cells of the same glomerulus | Peak 0.9 ± 0.2 and 3.0 ± 0.6 nA; charge 120.5 ± 14.9 and 29.3 ± 6.6 pC (6 pairs, stimulation not saturating) | `G33`, mouse |
| Quantal EPSC, nerve → mitral and → external tufted | Median 29.9 and 30.8 pA (4 cells each, connexin 36 knockout) | `G33` |
| Short-axon → external tufted IPSC | 41.1 ± 12.1 pA (n = 5), room temperature | `G20`, mouse |
| Nerve-evoked EPSC after short-axon cell activation | 67.4 ± 1.3% of control in mitral and 80.2 ± 3.6% in external tufted cells (n = 8 each); recovery time constant 1,533 ± 335 ms | `G20` |
| Drift of piriform odour responses | 1.3 ± 1.2° per day (SD, 6 mice); 6.6 ± 0.9% chance that a cell keeps a response for 32 days. Daily exposure slows drift to 0.4° per day; fear conditioning does not slow it. | `S13`, mouse, awake |
| Carbachol 100 µM in piriform | Intrinsic-fibre potentials fall by 68.7 ± 2.8% (n = 11), afferent by 8.2 ± 1.3% (n = 6) | `S07`, rat |

## Confirmed numbers

- `G01`: 1,141 intact receptor genes; median 2,851 glomeruli per bulb at day 56; 33,137 segmented in total; 2.50 per gene; diameters 18.52 to 158.28 µm over all ages (27.13 to 158.28 µm at day 56); median volume 244,504 µm³.
- `G02`: 1,810 ± 41 glomeruli per bulb (SEM, 8 mice).
- `G05`: about 33,000 mitral cells and 1 million granule cells per bulb.
- `G06`: 279.1 ± 11.7 and 49 ± 3.8 cells per glomerulus over 206 glomeruli; model of 230 PG, 50 ET, 50 tufted and 10 mitral cells.
- `G08`: every row of the mitral/tufted table except the last, matched to Tables 1 to 4. The last row, twofold higher gain and peak rate in tufted cells, matches the text.
- `G10`: external tufted Vrest −53 ± 1 mV, input resistance 194 ± 32 MΩ (n = 12), soma area 88 ± 8 µm² (n = 25).
- `G11`: release probability 0.77; 41 ± 5% smaller EPSC in low calcium (n = 8, 32 °C).
- `G15`: 97% of TH-positive cells express GAD67; 5 to 12 glomeruli per oligoglomerular cell; one-third direct and two-thirds indirect input; tens to hundreds of glomeruli for polyglomerular cells.
- `G17`: about 40% of blind-recorded PG cells did not fire to nerve stimulation; no sensory-neuron input to calretinin-positive cells.
- `C01`: every row of the SL/SP table, matched to Table 1; unitary EPSCs of 70.7, 19.4, 42.6 and 41.3 pA; slopes 2.41 and 0.063; all onset delays and spike times; baclofen fractions.
- `C02`: first-interval firing of 154.5 ± 6.4 Hz in SP and 55.4 ± 2.2 Hz in SL cells; nickel-sensitive afterdepolarisation in SP cells.
- `C03`: every entry of the interneuron table, matched to its Table 2; BT paired-pulse ratios 2.13 ± 0.14 and 2.70 ± 0.37; 12 of 15 rMP cells SOM-positive; 115 ms facilitation decay; 45.0 ± 1.4% and 20.4 ± 9.0% of labelled cells with CB and/or PV.
- `C06`: 25.7 ± 2.4% of labelled layer 3 cells SOM-positive.
- `C15`: at most about 50% current loss; near-linear summation; no dendritic calcium or NMDA spikes (rat).
- `C17`: about 500,000 neurons per hemisphere and 1 million in total.
- `S01`: 90 to 173 ms, 110 ± 30 ms (SD, 8,395 events); 150 to 250 Hz ripples; 44 of 141 units; 2 to 20 Hz filter; under 200 ms; suppressed in REM sleep (rat).
- `S07`, `S08`, `S14`, `C10`, `C14`, `G13`, `G18`, `G28`, `G29`, `G34`: the atlas's qualitative statements, apart from the citation errors above. The `C14` erratum only corrects an acceptance date.
- `C04`: recurrent unitary EPSC 36.2 ± 20.3 pA; quantal 25 ± 10 and 14 ± 4 pA; success rate 0.52 ± 0.047; under 1% pair connectivity; at least 2,000 recurrent inputs, which assumes 1 million pyramidal cells.
- `C05`: 17/53 pairs (32%), 137.6 ± 31.4 pA, 1.965 ± 0.449 nS (n = 16); feedback delay 7.00 ± 0.20 ms (n = 13); evoked currents 1,130 ± 256, 212 ± 57 and 17 ± 4 pA; fifth-to-first IPSC ratios 18.7 ± 4.0% and 57.5 ± 3.3%, measured at **20 Hz**, which the atlas leaves open.
- `X01`: ~532,000 neurons per hemisphere and about 1 million in total (preprint).
- `C07`: 10.5 ± 6.4%; ~200 of ~2,000 glomeruli; EPSPs of 0.5 to 3 mV; odour responses above 15 to 20 mV; supralinear in 5 of 6 neurons.
- `C11`: 17.4% of 86 SP cells, 33.3% of 9 DP cells, 0 of 34 SL cells (abstract).
- `S06`: 30 to 60 Hz and 30 to 100 Hz gamma, 10 to 20 Hz beta, 2 to 3 Hz breathing rhythm.
- `M10`: every row of the Stern table matches the Methods. The duplicated FBIN-to-FBIN entry is confirmed as an error in the paper.
- `M03`: all morphology and passive values match `MC_def.hoc`.
- Derived values recomputed correctly: 226, 168, 117.5 and 183.6 pF; 11.6 and 18.2 mitral cells per glomerulus; 77.6 µm; 0.36 nS; 800 million and 80 million pairs; 25.6 GB. A correct calculation does not verify its inputs.

## Not checked

- The sleep-staging bands quoted from `S01` (below 4 Hz, and 5 to 12 Hz theta). They are not in its abstract, and no earlier pass recorded confirming them. This needs the PDF.
- Descriptive words in the interneuron table (section 5.2) that its numbers do not settle, such as "high GAD67" in neurogliaform cells (`C03`, `C06`). This needs the PDFs.
- Sections 8 to 10, apart from the Stern and Li & Cleland tables. They are mostly proposals.
- Three connections for which no source has been found: OB18, PCx14 and PCx23. Both atlas files mark them as unknown (U).
- Whether the older cited papers state their errors as SD or SEM, where the atlas says "as printed".

Values marked P (proposed) in the atlas are modelling choices, so there is nothing to verify; they must stay labelled as such.

## Papers added on 1 January 2027

All 16 were read in full (text and figure legends, not the plotted points). Values are mean ± SEM unless marked SD. Each value shown here was seen in the paper itself, so it counts as confirmed.

| Row | Source | What it shows | Limits | Resulting status |
|---|---|---|---|---|
| PCx3 | `C20` Large et al. 2016, [PNAS](https://doi.org/10.1073/pnas.1519295113). Mouse, P18–30, 31–35 °C | Bulb-tract stimulation excites 9/9 SL, 12/12 SP and 9/14 DP cells. EPSC onset 2.0 ± 0.13, 2.2 ± 0.22 and 2.4 ± 0.19 ms. Threshold EPSC 31 ± 9, 12 ± 3 and 14 ± 3 pA. | Direct input to DP is inferred from the short onset, not tested with drugs | Supported |
| PCx21 | `C21` Jiang et al. 2021, [FASEB J](https://doi.org/10.1096/fj.202100757R). Mouse, P50–55, room temperature | All SL and SP cells tested receive parvalbumin-cell inhibition (17 and 35 cells), stronger in SP. For SL it is stronger from layer 1, for SP from layer 3. | All parvalbumin cells were activated together, so the layer 2 type (fMP2) is not isolated. DP not recorded. The paper prints 3.53 ± 2.95 nS for SP; the error looks like a misprint (2.95 is the pooled mean). | Partly |
| PCx22, PCx26 | `C22` Large et al. 2016, [Front Neural Circuits](https://doi.org/10.3389/fncir.2016.00062). Mouse, P18–30, 31–35 °C | Somatostatin cells inhibit 21/21 pyramidal cells, about 95% of 43 other interneurons, and 6/6 somatostatin cells | About two-thirds of labelled cells were fast-spiking, and 6 to 16% contained parvalbumin. The text and Table 2 disagree on which interneuron group has the 3.73 pA·s response. | Supported (PCx26 by experiment, not only model) |
| PCx24, PCx27 | `C23` Canto-Bustos et al. 2022, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.1369-21.2021). Mouse, P19–35, 25–28 °C | VIP cells inhibit 86% of putative somatostatin cells (303 ± 57 pA, n = 19), 90% of putative parvalbumin cells (35 ± 5.8 pA, n = 9) and 88% of layer 2 pyramidal cells (61 ± 14 pA, n = 14) | Targets identified by electrical properties. Equating VIP cells with bitufted (BT) cells is our inference. Only one direction of PCx27 is covered. | Partly, both |
| PCx28, PCx30 | `C24` Haberly & Price 1978, [J Comp Neurol](https://doi.org/10.1002/cne.901780408). **Rat**, tracing | Crossed fibres arise mainly in layer IIb of anterior piriform and end mainly in the opposite **posterior** piriform. Piriform projects to lateral entorhinal cortex. Links with cortical amygdala run both ways. | Anatomy only. Shows neither entorhinal → piriform nor an orbitofrontal link. | PCx28 Supported (rat) |
| PCx30 | `C25` Pedroncini et al. 2024, [PNAS](https://doi.org/10.1073/pnas.2414038121). Mouse, 8–11 weeks | Direct entorhinal input (action potentials blocked) to 12/15 SP, 4/9 DP, 10/11 parvalbumin and 1/7 somatostatin cells | SL not recorded. Amygdala and orbitofrontal inputs are only cited, from rat studies (Majak 2004, Illig 2005) we have not read. | Partly: orbitofrontal part still unsupported |
| PCx29 | `C26` Russo et al. 2020, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.0965-20.2020). Mouse, about 7–12 weeks, 34 °C | Direct excitation in 66/121 layer 2 pyramidal cells, median 47.1 pA; unitary EPSC 14.9 ± 1.7 pA. Inhibition-to-excitation ratio 0.71 ± 0.24, against 3.74 ± 0.47 for recurrent input. | Anterior piriform only: 0/18 posterior cells responded. Text and legend disagree on some sample sizes. | Supported |
| PCx29 | `C27` Hagiwara et al. 2012, [Front Neural Circuits](https://doi.org/10.3389/fncir.2012.00018). **Recordings in rat**, P16–25 | Direct input to 54/64 anterior but 2/9 posterior cells. SP 64.2 ± 15 pA (n = 18), SL 11.0 ± 3.0 pA (n = 7). Local pair connectivity estimated at 0.002 anterior, 0.006 posterior. | Only some of the anatomy is in mouse. The authors say the connectivity estimates may be low. | Supported (rat, comparison) |
| OB11 | `G38` Christie et al. 2005, [Neuron](https://doi.org/10.1016/j.neuron.2005.04.030). Mouse, P14–21, 32–35 °C | Sister mitral cells are electrically coupled: 19/19 pairs, coefficient 0.039 ± 0.005; 0.018 ± 0.007 at P42–44 (n = 4). Absent without connexin 36. | Weaker in older mice, from only 4 pairs | Supported |
| OB12 to OB14 | `G39` Najac et al. 2015, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.2181-14.2015). Mouse, P14–30, 32–34 °C | Paired recordings. Onto periglomerular cells: 140 ± 222 pA from external tufted (15 pairs), 124 ± 57 from mitral (6), 160 ± 122 from tufted (5), all SD. Inhibition back onto mitral, tufted and external tufted cells in 2, 4 and 3 pairs. | One labelled type, about 30% of periglomerular cells. No connection probability or size of the returning IPSC. | Supported, all three, now in mouse |
| OB18 | `G40` Liu et al. 2016, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.1763-16.2016). Mouse, 8–12 weeks, 30 °C | Short-axon cells directly inhibit mitral/tufted cells (latency 2.40 ± 0.04 ms, n = 8) and are electrically coupled to them: now OB30 | Does not test other juxtaglomerular cells, so it does not repair OB18 | OB18 stays Unchecked; OB30 added |
| OB19, OB28 | `G41` Sanz Diez et al. 2019, [J Physiol](https://doi.org/10.1113/JP277811). Mouse, 3 weeks–3 months, 32–34 °C | Basal forebrain GABA input to 11/11 deep short-axon, 10/12 granule and 73/94 periglomerular cells: 368 ± 166, 148 ± 124 and 231 ± 218 pA (SD). Nerve stimulation inhibits 8/9 type 1 periglomerular cells. | Periglomerular → periglomerular is inferred, not recorded in pairs. Periglomerular → short-axon not tested. | OB28 Supported; OB19 stays Partly |
| OB28 | `G42` Case et al. 2017, [Nat Commun](https://doi.org/10.1038/s41467-017-00765-4). Mouse, P35–47, 34 °C | Direct nicotinic input to 19/22 deep short-axon cells (57.0 ± 42.7 pA, n = 13, and 69.7 ± 83.4 pA, n = 6, in two mouse lines, SD); 10/14 also receive GABA | No response to brief stimulation in 11 mitral, 3 tufted or 9 granule cells | Supported |
| OB28 | `G43` Castillo et al. 1999, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.19-21-09180.1999). Mouse, 2–5 weeks, 22–24 °C | Nicotinic agonists excite mitral and bipolar periglomerular cells. Muscarinic agonists cut granule cell firing by 58 ± 11% (n = 4) but raise their GABA release. | Drugs in the bath, no fibres stimulated | Supported (receptor effects) |
| OB29 | `G44` Kapoor et al. 2016, [Nat Neurosci](https://doi.org/10.1038/nn.4219). Mouse, 4–12 weeks (slices), 35 °C | Raphe fibres excite external tufted cells through glutamate (latency 4.39 ± 0.39 ms, 10 cells). Mitral and tufted cells respond later (about 15 ms). Serotonin itself is net inhibitory. | Direct contact is inferred from latency | Partly: see next line |
| OB29 | `G45` Zhou et al. 2016, [J Neurophysiol](https://doi.org/10.1152/jn.00034.2016). Mouse, P25–35, 30 °C | Isoproterenol raises external tufted burst rate from 2.23 ± 0.48 to 3.29 ± 0.60 per second (n = 7), through β2 receptors | Drugs only; locus coeruleus fibres not stimulated | Partly: raphe shown, locus coeruleus not |

### Disagreements these papers bring

The atlas keeps both sides of each; none was averaged or dropped.

- **Short-axon ↔ external tufted coupling.** `G16` reports a gap junction (OB16); the atlas now marks it disputed. Liu et al. (`G40`) find it negligible: more than 90% of the current is blocked by dopamine antagonists, which they say `G16` did not test. The mouse lines also differ (TH-Cre against DAT-Cre). The GABA and dopamine parts of OB16 are not in doubt.
- **Short-axon → mitral inhibition.** Liu et al. find it; `G20` sees none in 5 of 6 mitral cells. Mouse line, temperature (30 °C against room temperature) and age differ.
- **External tufted input resistance.** Zhou et al. add a third mouse value, 190.5 ± 16.6 MΩ (n = 8), to those of `G33` and `G12`.
- **Somatostatin → principal cells.** Large et al. find every pyramidal cell inhibited. Jiang et al. agree for SP (12/12) but find only 8/57 SL cells. One probability for all principal cells would be wrong.
- **Principal cell input resistance.** `C20` and `C21` report 374 to 403 MΩ for SL and about 200 MΩ for SP cells; `C01` reports 221 and 55 MΩ. Ages, temperatures and laboratories differ. Section 5.1 of the Markdown atlas now lists them side by side.
- **Anterior olfactory nucleus → SL.** Russo et al. (mouse) see responses in 4/4 SL cells; Hagiwara et al. (rat) find them about six times weaker than in SP.
- **Intrinsic cholinergic neurons in the bulb.** Castillo et al. call the bulb "virtually devoid" of them; `G25` reports a significant number.

## Connections

**Supported**: the source text or abstract states the connection and its sign. **Partly**: only some of the row is supported. **Fix**: contradicted or wrongly cited. **Unchecked**: not found in what we could read, which does not mean wrong. Numbers inside a row count as confirmed only if listed above.

| Row | Connection | Status | Basis |
|---|---|---|---|
| OB1 | OSN → MC | Supported, disputed | `G33` finds direct input in mouse; `G26` finds most mitral cells need a multistep path |
| OB2 | OSN → projecting TC | Supported | `G08`: stronger afferent excitation than mitral cells |
| OB3 | OSN → ET | Supported | `G12`, `G33` |
| OB4 | OSN → PG-ON | Supported | `G15` |
| OB5 | OSN → PG-ET/CR (weak or absent) | Supported | `G15`, `G17` |
| OB6 | OSN → superficial SAC | Supported | `G15` |
| OB7 | ET → MC/TC | Supported | `G12`, `G27` (rat) |
| OB8 | ET → PG-ET | Supported | `G07`, `G15` |
| OB9 | ET → SAC | Supported | `G15` |
| OB10 | ET ↔ ET | Supported | `G28` (rat) |
| OB11 | MC ↔ MC, same glomerulus | Supported | `G38`: 19/19 pairs; gap junctions also in `G26` |
| OB12 | MC/TC → PG | Supported | `G39`, paired recordings; `G29` (rat) |
| OB13 | PG → MC/TC | Supported | `G39`, paired recordings; `G29` (rat) |
| OB14 | PG → ET | Supported | `G39`, paired recordings; `G29` (rat) |
| OB15 | PG → OSN terminals | Supported | `G07`, `G29` |
| OB16 | SAC → ET | Supported | `G16`, `G20`, `G21` for GABA and dopamine. Electrical part disputed by `G40` |
| OB17 | SAC → OSN terminals | Supported | `G20` |
| OB18 | SAC → other juxtaglomerular cells | Unchecked | None of the cited papers (`G15`, `G16`, `G21`) shows it |
| OB19 | PG → PG/SAC | Partly | PG → PG in rat (`G29`), inferred in mouse (`G41`); PG → SAC not shown |
| OB20 | Intrabulbar ET → homologous map | Supported | `G30`, after rewording: the effect depends on timing |
| OB21 | MC/TC → GC spine | Supported | `G24`: 2/50 pairs; `G31` (rat) |
| OB22 | GC spine → MC/TC | Supported | `G31` (rat) |
| OB23 | M/T → EPL-PV | Supported | `G24` |
| OB24 | EPL-PV → M/T | Supported | `G24` |
| OB25 | Piriform → GC | Supported | `G22` |
| OB26 | Piriform → deep SAC | Supported | `G22` |
| OB27 | Deep SAC → GC | Supported | `G22` |
| OB28 | Basal forebrain → bulb | Supported | `G41`, `G42` for fibres; `G43` for receptors |
| OB29 | Locus coeruleus/raphe → bulb | Partly | Raphe shown (`G44`). Noradrenaline shown with drugs only (`G45`), not with locus coeruleus fibres |
| OB30 | SAC → MC/TC | Supported, disputed | `G40`; `G20` finds no current in 5 of 6 mitral cells |
| OB31 | Piriform → PG and superficial SAC | Supported | `G22` |
| PCx1 | M/T → SL | Supported | `C01`, `C02` |
| PCx2 | M/T → SP | Supported | `C01`, `C02` |
| PCx3 | M/T → DP | Supported | `C20`: 9/14 cells; direct input inferred from onset |
| PCx4 | M/T → HZ | Supported | `C05` |
| PCx5 | M/T → NG1 | Supported | `C05` |
| PCx6 | M/T → BT | Supported | `C05`: weak, 17 ± 4 pA |
| PCx7 | M/T → deep interneurons (limited) | Partly | `C03`: little bulb input to fMP cells; rMP cells get their strongest input from association fibres. `C13` (rat) agrees for fast-spiking cells |
| PCx8 | SL → SL (none detected) | Supported | `C11` |
| PCx9 | SL → SP | Supported | `C11` |
| PCx10 | SL → DP | Supported | `C11` |
| PCx11 | SL → fMP3 | Supported | `C05`: 5/31 pairs |
| PCx12 | SL → rMP/NG3 | Supported | `C11`: 2/6 regular-spiking and 12/15 neurogliaform cells; some may be indirect |
| PCx13 | SP → SP | Supported | `C04` |
| PCx14 | SP ↔ DP, DP → DP | Unchecked | No source identifies these pairs. `C20` shows L2/3 stimulation exciting DP cells, but SL cells may be the source |
| PCx15 | SP/DP → SL (weak) | Supported | `C01`, `C18` |
| PCx16 | SP/DP → fMP2/3 | Supported | `C05`: 6/33 pairs from SP; `C04` |
| PCx17 | SP/DP → rMP, BT, NG2/3 | Supported | `C03`: association inputs to rMP, BT and deeper NG cells |
| PCx18 | HZ → SL/SP | Supported | `C05`: 3/50 pairs |
| PCx19 | NG1 → SL/SP | Supported | `C05`: 13/35 pairs |
| PCx20 | fMP3 → SL/SP | Supported | `C05`: 17/53 pairs |
| PCx21 | fMP2 → principal cells | Partly | `C21`: parvalbumin cells in general; `C03` shows fMP2 axons around layer 2 cell bodies |
| PCx22 | rMP → principal cells | Supported | `C05`: 3/31 pairs; `C22`, `C21` for somatostatin cells |
| PCx23 | NG2/3 → principal cells | Unchecked | `C03` shows axons only; no source found |
| PCx24 | BT → principal cells and interneurons | Partly | `C05`: 4/44 pairs onto principal cells; VIP cells inhibit putative SST and PV cells (`C23`), but VIP = BT is an inference |
| PCx25 | HZ/NG ↔ feedforward interneurons | Supported, model only | `M10` |
| PCx26 | Deep interneuron → deep interneuron | Supported | `C22` for somatostatin cells; `M10` for the rest, model only |
| PCx27 | Superficial ↔ deep interneurons | Partly | `C23`: VIP onto putative somatostatin and parvalbumin cells; links between layers not tested |
| PCx28 | Contralateral piriform ↔ piriform | Supported | `C24` (rat), anatomy only |
| PCx29 | AON and other olfactory cortex → piriform | Supported | `C26`; `C27` (rat) |
| PCx30 | Entorhinal, amygdala, orbitofrontal ↔ piriform | Partly | `C25` for entorhinal input; `C24` (rat) for amygdala and piriform → entorhinal; orbitofrontal not shown |
| PCx31 | Piriform → bulb | Supported | `G22`, `S01` (rat) |
| PCx32 | Basal forebrain acetylcholine → piriform | Supported | `S07`, `S08` (rat) |

## Update log

Add one line per update, newest first. The next literature search starts from the latest "searched up to" date.

| Date | What was done | Literature searched up to |
|---|---|---|
| 1 January 2027 | Added an overview with a diagram to the front of the reference (version 1.5). It uses facts already in the atlas, plus two background statements read in `C07` and `C08`: each sensory neuron uses one receptor type, and neurons with the same receptor converge on about two glomeruli. Nothing was removed from the detailed sections. | Not yet searched in full |
| 1 January 2027 | Fifth pass: wording of the cell, coding, plasticity and state tables checked; 31 statements reworded. Added an abbreviations table and the HTML reading edition of the reference (version 1.2). | Not yet searched in full |
| 1 January 2027 | Applied all 19 corrections, added the 16 papers as `G38` to `G45` and `C20` to `C27`, added the missing measurements, rat flags and two connections (OB30, OB31). Fixed the HTML atlas showing interneuron measurements beside the wrong connections (PCx18 to PCx21). Added `docs/references.html`. | Not yet searched in full |
| 1 January 2027 | Fourth pass: 16 candidate papers read in full and four papers re-read as published. Two wrong citations added to the corrections (`G20` in OB15, `G33` in OB2). No atlas content changed. | Not yet searched in full |
| 1 January 2027 | Third pass: last 19 papers and Klenoff & Greer (1998) read from supplied PDFs; six corrections added. Targeted PubMed searches for the unsupported connections only. | Not yet searched in full |
| 31 December 2026 | Second pass: 12 more papers read (8 full text, 4 as preprint or thesis); one earlier correction withdrawn. | Not yet searched |
| 31 December 2026 | First check of the existing content. No search for new papers was made. | Not yet searched |
