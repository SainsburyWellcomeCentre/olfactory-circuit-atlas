# App plan

Status: proposal, 31 December 2026. Nothing here has been built. **Accuracy comes first: no app work starts until phase 1 is finished.**

## Where things stand

Updated 1 January 2027. Phase 1 is under way. All 72 cited papers have been read (4 as a preprint or thesis). Neither atlas file has been changed yet.

Next steps, in order:

1. Get approval for the 16 candidate papers listed in [verification.md](verification.md). None may be added to the atlas before that.
2. Read the PDFs from the second download list, `tmp/papers-to-download.html`: 10 candidates and 4 published versions. They go in `tmp/papers/`. Open text copies of the other 6 candidates are already there, but have only been searched for the relevant results, not read in full.
3. Get approval for the 17 corrections in verification.md, then apply them to both atlas files together. Add rat flags and the missing measurements in the same pass.
4. Check the wording of the cell, coding, plasticity and state tables sentence by sentence. This needs no new papers.
5. Leave PCx14 and PCx23 marked unknown unless a source turns up.

Update this section whenever a step is finished.

## Goal

Turn the single HTML atlas into an app you can use for three things:

- **Reference:** find a cell type, connection or number and see at once where it came from and how far to trust it.
- **Thinking:** compare values that disagree, spot gaps, and keep hypotheses next to the evidence.
- **Building models:** select parameters, check units and scaling, and export them for a simulation with their sources attached.

It will not run simulations. It prepares and documents their inputs.

## What is wrong with the current version

- The same content sits in two files that must be edited by hand in step.
- Numbers are stored as sentences ("70.7 ± 9.5 pA (n=29)"), so they cannot be sorted, converted or exported.
- Species, age and preparation are often missing. A rat value can look like a mouse value.
- Nothing shows whether a number has been checked. [verification.md](verification.md) lists 17 corrections and the claims still unsupported.

## Data first

One set of data files becomes the only source. The app and the readable reference document are both generated from it.

| File | One record per | Main fields |
|---|---|---|
| `data/sources.json` | paper, model or dataset | ID, citation, DOI, topic, species, access level |
| `data/populations.json` | cell type | ID, region, layer, transmitter, markers, morphology |
| `data/connections.json` | directed connection | from, to, sign, receptors, target compartment, status |
| `data/measurements.json` | one value from one source | see below |
| `data/models.json` | published model | ModelDB number, commit, language, cell counts, key files |
| `data/hypotheses.json` | question | the idea, what would prove it wrong, linked records |

A measurement stores: what it describes, quantity, value, unit, error and its type, n and what n counts, species, age, preparation, temperature, source ID, location in the source, evidence class, verification status and date. Two studies of the same quantity give two records; they are never averaged. Mouse values take priority. A rat value is used only when no mouse value has been found, and it always shows a rat flag.

**Evidence class** and **verification status** are separate. The class says what kind of number it is: E experimental, D derived, M model, P proposed, U unknown. The status says whether we checked it: confirmed, partly, unchecked, or disputed.

An automatic check runs before every build and fails if a cited ID is missing, a unit is unknown, a measurement lacks a source or location, a derived value no longer matches its inputs, or a proposed value is presented as experimental.

## Screens

1. **Circuit map.** The bulb and cortex drawn as layers, with cells at their true depth order. Selecting a cell or connection opens its evidence. Filters cover transmitter, species, evidence class and verification status. Unknown connections can be shown, because gaps are useful. The map is labelled as schematic.
2. **Cell and connection pages.** All measurements in one place, with conditions. Disagreeing studies appear side by side.
3. **Compare.** Two or more cell types or studies in one table, with values plotted on a shared axis and error types marked.
4. **Model builder.** Choose populations, connections and one value for each parameter. It shows what is missing, warns when species or ages are mixed, and handles nS/µS, current to conductance, and the choice between fixed probability and fixed input count when a network is scaled down.
5. **Published models.** What each model includes, side by side, with file names and units.
6. **Hypotheses.** Your notes linked to cells, connections and papers, saved in the browser and exportable as a file. Notes never leave your machine.
7. **Sources.** The classified references, searchable, showing which claims depend on each paper.

Search covers every screen. Every view has its own link, so it can be bookmarked.

**Export:** JSON and CSV first, then a NetPyNE parameter file. Every exported value carries its source ID, class and status. Unchecked and proposed values are included only if you choose to, and are marked in the file.

## Look

The current design (near-black navy, mint accents, rounded glowing panels) is the generic look to avoid. Four alternatives are drawn in [colour-samples.html](colour-samples.html); **none has been chosen yet**. Scheme A, described here, is a **printed anatomical plate**: pale grey-green paper, dark ink, thin rules, square corners, and colour used only to carry meaning. There are no gradients, glows, floating cards or decorative icons.

| Role | Light | Dark | Also shown by |
|---|---|---|---|
| Background | `#F3F5F1` | `#1B1E1C` | |
| Excitatory | `#9E2F2A` brick | `#C4453A` | solid line, arrowhead |
| Inhibitory | `#2368B0` blue | `#4A8FD0` | solid line, flat bar |
| Modulatory | `#B08400` ochre | `#B89A1C` | long dashes, open circle |
| Electrical | ink | ink | double line |
| Uncertain | grey | grey | dotted line |

Scheme A's three hues pass an automated check in both modes for contrast and for separation under colour-blindness. Because line style repeats the meaning, the map also works in black and white.

Type: a condensed sans serif for labels, a readable serif for prose, and aligned figures for tables. Fonts ship with the app so it works offline. The light/dark switch follows your system setting at first, then remembers your choice.

## Technology

Recommended: **TypeScript with Vite**, SVG for the map, and no interface framework. The build produces one HTML file, so you can still open it by double-clicking, offline, with no server. SVG replaces the current canvas because it stays sharp, can be used from the keyboard, and exports as a vector figure.

- Python with a local server (for example Streamlit) would suit your analysis tools, but it needs a running process and gives less control over the map.
- Keeping one hand-written HTML file avoids a build step, but the data would stay hard to check.

This needs Vite, TypeScript, a schema checker and a test runner as development dependencies.

## Order of work

| Phase | Work | Done when |
|---|---|---|
| 0. Groundwork | References classified, first verification pass, update procedure | Done |
| 1. Finish checking | Choose among the candidate sources in verification.md and read them; settle the 19 connections not yet fully supported; apply the 17 corrections | Every E and M value is confirmed, corrected, or visibly marked unchecked |
| 2. Data | Move content into the data files with automatic checks | Checks pass, and every row of the old files is accounted for |
| 3. Core app | Map, cell and connection pages, sources, search, light/dark | It replaces the old HTML with nothing lost |
| 4. Modelling | Compare, model builder, JSON/CSV export, then NetPyNE | An exported small network loads in NetPyNE with the right units |
| 5. Thinking | Hypotheses, published-model comparison, figure export | Notes survive a reload and an export/import round trip |

Phase 2 waits for phase 1. The old files stay until phase 3 is accepted.

## Main risks

- **Unsupported connections.** 19 of 61 connection rows are wrongly cited, partly supported or without a source.
- **False precision.** Most values come from young animals in slices. The app must show conditions beside the number, not behind a click.
- **Gaps in the model builder.** Many connections have no measured strength or probability. The builder must leave them blank rather than fill in a default.

## Decisions

Decided on 31 December 2026: accuracy before anything else; mouse data first, with rat data flagged and used only to fill gaps.

Open questions are kept in the "On hold" list in [AGENTS.md](../AGENTS.md).
