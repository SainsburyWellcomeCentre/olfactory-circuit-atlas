# Verification record

Three passes, 31 December 2026 to 1 January 2027. They cover both atlas files. Their tables, cells and connections hold the same content, so one check applies to both; the errors below are **not yet corrected in either file**.

**Checking is still incomplete.** Do not treat a number as verified unless it is listed under "Confirmed" below. IDs such as `G08` are defined in [references.md](references.md).

| What was checked | Result |
|---|---|
| Bibliography | All 91 entries exist. Two have wrong details (`G07`, `G11`). |
| Papers | 72. Full text read for 68, a preprint or thesis version for 4 (`S02`, `S13`, `G20`, `G33`). |
| ModelDB archives | All 17 downloaded and their file lists read. Every file the atlas names exists except `Piriform.g` (`M13`). Every model number the atlas quotes (`M02`, `M03`, `M10`) was checked. The atlas quotes no numbers from the others. No model was run. |
| Connections | 61 rows: 42 supported, 9 partly, 6 to fix, 4 unchecked. |

Method: each number was searched for in the paper's text and compared with the atlas. "Confirmed" means the same value, for the same quantity, appears in the source. PubMed Central and the *J Neurosci* site refuse automated reading, including on a second try, and we do not work around that. The second pass used open copies instead: the public PMC open-data bucket, bioRxiv, and university repositories. The third pass read the last 19 papers, plus Klenoff & Greer (1998), from PDFs supplied by hand.

## Corrections needed

| Atlas statement | What the source says | Change |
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
| `S07` is cited for acetylcholine, noradrenaline and serotonin effects in the **bulb** (OB28, OB29) | `S07` is about acetylcholine in rat **piriform** cortex | Remove from both rows; find proper sources |
| ~11,000 axons per glomerulus, ~18 contacts per axon and the derived ~198,000 contacts, citing `G33` and `G23` | `G33` (thesis version) only repeats the first two. Neither rat paper it cites contains them: `G23` quotes 25,000 axons from a 1949 study and measures 8.1 varicosities and boutons per axon; Klenoff & Greer (1998) count 27 branch points and varicosities in adults. | Mark all three unverified; do not use the product |
| `C06` and `C15` cited for input from the opposite piriform (PCx28) | Neither paper studies it | Replace the citations |
| `C06` and `S07` cited for anterior olfactory nucleus input (PCx29) | Neither paper studies it | Replace the citations |
| `S03` and `S07` cited for entorhinal, amygdala and orbitofrontal connections (PCx30) | Neither paper shows them | Replace the citations |
| `G18` cited for coupling between sister mitral cells (OB11) | `G18` shows inhibition between mitral cells through granule cells, not coupling | Remove from this row |
| 45.0 ± 1.4% and 20.4 ± 9.0% of labelled cells come from "the marker study" (`C06`) | The values are right, but they are printed in `C03`. `C06` gives each marker separately. | Cite `C03` |

**Withdrawn.** The first pass doubted that ~532,000 neurons (`X01`) is a per-hemisphere count, from the abstract alone. The body says "all these measures were for one hemisphere" and "about a million" in total. The atlas is right. The peer-reviewed `C17` reports the same counts from 3 mice, so cite `C17` instead of the preprint.

## Missing context

**Rat studies.** The atlas is about the mouse, but these cited papers are tagged as rat: `G06`, `G09`, `G10`, `G11`, `G18`, `G21`, `G23`, `G27`, `G28`, `G29`, `G31`, `G34`, `C10`, `C12`, `C13`, `C15`, `C16`, `S01`, `S07`, `S08`, `S09`, `S11`, `S14`, `S15`. `G26` used both species. The atlas says so for only some of them. The release probability of 0.77 (`G11`), the strong single-axon inputs (`C10`) and the linear dendrites (`C15`) are the ones most likely to be mistaken for mouse values.

**Mouse first.** Mouse values take priority. A rat value is used only where no mouse value has been found, and always carries a flag. What this changes so far:

| Quantity | Mouse | Rat, flagged |
|---|---|---|
| External tufted input resistance | 225.3 ± 19.5 MΩ, n = 40 (`G33`, thesis version); 125 ± 70 MΩ, n = 34 (`G12`). These disagree; keep both. | 194 ± 32 MΩ, n = 12 (`G10`), the only value now in the atlas |
| Sensory axon release | Paired-pulse ratio at 100 ms: 0.5 ± 0.05 onto mitral and 0.6 ± 0.04 onto external tufted cells, 6 pairs (`G33`, thesis version) | Release probability 0.77 (`G11`). No mouse release probability found yet. |
| Mitral ↔ granule cell connection | Mitral → granule in 2/50 pairs, 4% (`G24`) | Reciprocal release mechanism (`G31`) |
| External tufted Vrest and soma area; cells per glomerulus | None found yet | `G10`; `G06` |
| Sharp waves | Under 200 ms by definition, urethane anaesthesia (`S02`) | All natural-sleep values (`S01`) |
| Acetylcholine effect on piriform synapses | None found yet | `S07`, `S08` |

"None found yet" describes the sources in this atlas plus a few brief searches. It is not a full literature search.

Connections supported here only by rat evidence, and so needing a flag: OB10, OB12, OB13, OB14, OB19, OB22, PCx32.

**Young animals.** The main sources of slice values used juvenile mice: `G08` at postnatal days 13 to 20, `C01` and `C05` at days 18 to 25, `C11` at days 21 to 28, `C03` at days 14 to 25. None of these is adult.

**Anaesthesia in the sleep paper.** `S01` recorded the sharp-wave durations, event count and participating units in freely behaving rats. Its 5.1 ms lead of cortex over bulb was measured under urethane.

**No inhibitory output was recorded in `C03`.** It is cited for what several interneurons inhibit (PCx21, PCx23, PCx24), but it shows only where their axons go.

**Sample sizes.** The spike-shape values from `G08` come from 10 mitral and 12 tufted cells, fewer than the 35 and 28 behind its passive properties. The time for the afterhyperpolarisation to recover uses n = 35 for mitral cells.

**Type of error.** `C07`'s 10.5 ± 6.4% is a mean ± SEM across 8 neurons.

## Measurements the atlas should add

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

- The published versions of `G20`, `G33`, `S02` and `S13`; only a thesis or preprint was read.
- The wording of the general cell-catalogue, coding, plasticity and state tables, sentence by sentence. Their numbers and citations were checked where listed above.
- Two connections for which no source has been found: PCx14 and PCx23. Treat them as unknown (U).

Values marked P (proposed) in the atlas are modelling choices, so there is nothing to verify; they must stay labelled as such.

## Candidate sources

These would repair the rows marked Fix, Partly or Unchecked. **None has been added to the atlas; the choice is open.** "Read" means the open full text was searched for the relevant result. The others were seen only as PubMed abstracts.

| Row | Candidate | What it offers | Status |
|---|---|---|---|
| PCx3 | Large et al. 2016, [PNAS](https://doi.org/10.1073/pnas.1519295113) | Afferent drive and inhibition in all three principal cell classes, mouse | Needs PDF |
| PCx21 | Jiang et al. 2021, [FASEB J](https://doi.org/10.1096/fj.202100757R) | Parvalbumin and somatostatin cells → SL and SP, mouse | Read |
| PCx24, PCx27 | Canto-Bustos et al. 2022, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.1369-21.2021) | VIP cells inhibit somatostatin cells strongly, parvalbumin cells weakly, mouse | Needs PDF |
| PCx22, PCx26 | Large et al. 2016, [Front Neural Circuits](https://doi.org/10.3389/fncir.2016.00062) | Somatostatin cells inhibit all 21 pyramidal cells and nearly all interneurons tested, mouse | Read |
| PCx28, PCx30 | Haberly & Price 1978, [J Comp Neurol](https://doi.org/10.1002/cne.901780408) | Commissural and association projections, rat | Needs PDF |
| PCx29 | Russo et al. 2020, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.0965-20.2020) | Anterior olfactory nucleus → piriform, mouse | Needs PDF |
| PCx29 | Hagiwara et al. 2012, [Front Neural Circuits](https://doi.org/10.3389/fncir.2012.00018) | Same pathway; slice recordings in rat | Read |
| PCx3, PCx30 | Pedroncini et al. 2024, [PNAS](https://doi.org/10.1073/pnas.2414038121) | Direct entorhinal input to 80% of SP, 44% of DP, 91% of PV and 14% of SOM cells, mouse; DP cells fire after bulb-tract stimulation | Read |
| OB11 | Christie et al. 2005, [Neuron](https://doi.org/10.1016/j.neuron.2005.04.030) | Sister mitral cell coupling needs connexin 36, mouse | Needs PDF |
| OB12 to OB14 | Najac et al. 2015, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.2181-14.2015) | Paired recordings between periglomerular and principal cells, mouse | Needs PDF |
| OB18 | Liu et al. 2016, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.1763-16.2016) | Short-axon cells inhibit mitral/tufted cells directly, mouse: a connection the atlas lacks | Needs PDF |
| OB19, OB28 | Sanz Diez et al. 2019, [J Physiol](https://doi.org/10.1113/JP277811) | Periglomerular → periglomerular, and basal forebrain GABA input, mouse | Needs PDF |
| OB28 | Case et al. 2017, [Nat Commun](https://doi.org/10.1038/s41467-017-00765-4) | Basal forebrain acetylcholine and GABA → deep short-axon cells, mouse | Read |
| OB28 | Castillo et al. 1999, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.19-21-09180.1999) | Nicotinic and muscarinic effects by cell type, mouse | Needs PDF |
| OB29 | Kapoor et al. 2016, [Nat Neurosci](https://doi.org/10.1038/nn.4219) | Raphe → bulb, serotonin and glutamate, mouse | Read |
| OB29 | Zhou et al. 2016, [J Neurophysiol](https://doi.org/10.1152/jn.00034.2016) | Noradrenaline receptors on external tufted cells, mouse | Needs PDF |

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
| OB11 | MC ↔ MC, same glomerulus | Partly | Gap junctions on mitral cells in `G26`; `G28` only quotes 0.5 to 5% from earlier work; `G18` does not apply |
| OB12 | MC/TC → PG | Partly | `G29` (rat) for tufted cells |
| OB13 | PG → MC/TC | Partly | `G29` (rat) for tufted cells |
| OB14 | PG → ET | Partly | `G29` says "principal tufted cells" |
| OB15 | PG → OSN terminals | Supported | `G07`, `G29` |
| OB16 | SAC → ET | Supported | `G16`, `G20`, `G21` |
| OB17 | SAC → OSN terminals | Supported | `G20` |
| OB18 | SAC → other juxtaglomerular cells | Unchecked | None of the cited papers (`G15`, `G16`, `G21`) shows it |
| OB19 | PG → PG/SAC | Partly | `G29` (rat) shows PG → PG; PG → SAC not shown |
| OB20 | Intrabulbar ET → homologous map | Fix | See corrections |
| OB21 | MC/TC → GC spine | Supported | `G24`: 2/50 pairs; `G31` (rat) |
| OB22 | GC spine → MC/TC | Supported | `G31` (rat) |
| OB23 | M/T → EPL-PV | Supported | `G24` |
| OB24 | EPL-PV → M/T | Supported | `G24` |
| OB25 | Piriform → GC | Supported | `G22` |
| OB26 | Piriform → deep SAC | Supported | `G22` |
| OB27 | Deep SAC → GC | Supported | `G22` |
| OB28 | Basal forebrain → bulb | Fix | `S07` does not concern the bulb |
| OB29 | Locus coeruleus/raphe → bulb | Fix | `S07` does not concern these transmitters |
| PCx1 | M/T → SL | Supported | `C01`, `C02` |
| PCx2 | M/T → SP | Supported | `C01`, `C02` |
| PCx3 | M/T → DP | Partly | Cited papers do not show it. A candidate source shows DP cells firing after bulb-tract stimulation, not that the input is direct |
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
| PCx14 | SP ↔ DP, DP → DP | Unchecked | No source found |
| PCx15 | SP/DP → SL (weak) | Supported | `C01`, `C18` |
| PCx16 | SP/DP → fMP2/3 | Supported | `C05`: 6/33 pairs from SP; `C04` |
| PCx17 | SP/DP → rMP, BT, NG2/3 | Supported | `C03`: association inputs to rMP, BT and deeper NG cells |
| PCx18 | HZ → SL/SP | Supported | `C05`: 3/50 pairs |
| PCx19 | NG1 → SL/SP | Supported | `C05`: 13/35 pairs |
| PCx20 | fMP3 → SL/SP | Supported | `C05`: 17/53 pairs |
| PCx21 | fMP2 → principal cells | Partly | `C03` shows axons around layer 2 cell bodies, no recordings |
| PCx22 | rMP → principal cells | Supported | `C05`: 3/31 pairs |
| PCx23 | NG2/3 → principal cells | Unchecked | `C03` shows axons only; no source found |
| PCx24 | BT → principal cells and interneurons | Partly | `C05`: 4/44 pairs onto principal cells; interneuron targets not shown |
| PCx25 | HZ/NG ↔ feedforward interneurons | Supported, model only | `M10` |
| PCx26 | Deep interneuron → deep interneuron | Supported, model only | `M10` |
| PCx27 | Superficial ↔ deep interneurons | Unchecked | `C03` does not test it |
| PCx28 | Contralateral piriform ↔ piriform | Fix | Cited papers do not show it; see candidates |
| PCx29 | AON and other olfactory cortex → piriform | Fix | Cited papers do not show it; see candidates |
| PCx30 | Entorhinal, amygdala, orbitofrontal ↔ piriform | Fix | Cited papers do not show it; see candidates |
| PCx31 | Piriform → bulb | Supported | `G22`, `S01` (rat) |
| PCx32 | Basal forebrain acetylcholine → piriform | Supported | `S07`, `S08` (rat) |

## Update log

Add one line per update, newest first. The next literature search starts from the latest "searched up to" date.

| Date | What was done | Literature searched up to |
|---|---|---|
| 1 January 2027 | Third pass: last 19 papers and Klenoff & Greer (1998) read from supplied PDFs; six corrections added. Targeted PubMed searches for the unsupported connections only. | Not yet searched in full |
| 31 December 2026 | Second pass: 12 more papers read (8 full text, 4 as preprint or thesis); one earlier correction withdrawn. | Not yet searched |
| 31 December 2026 | First check of the existing content. No search for new papers was made. | Not yet searched |
