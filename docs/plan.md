# App plan

Status: proposal, 31 December 2026. Nothing here has been built. **Accuracy comes first: no app work starts until phase 1 is finished.**

## Where things stand

Updated 1 January 2027. The planned checks of phase 1 are done, with two small gaps listed below. All 88 cited papers have been read, corrections and new papers are in, and the wording of the cell, coding, plasticity and state tables has been checked. Of 63 connections, 53 are supported, 7 partly supported and 3 have no source.

Next steps, in order:

1. Close the two gaps that need PDFs: the sleep-staging bands in `S01`, and a few descriptive words from `C03` and `C06`. See "Not checked" in [verification.md](verification.md).
2. Leave OB18, PCx14 and PCx23 marked unknown unless a source turns up.
3. Phase 2 then needs a decision on the technology (see "On hold" in [AGENTS.md](../AGENTS.md)).

Update this section whenever a step is finished.

## Goal

Turn the single HTML atlas into an app you can use for three things:

- **Reference:** find a cell type, connection or number and see at once where it came from and how far to trust it.
- **Thinking:** compare values that disagree, spot gaps, and keep hypotheses next to the evidence.
- **Building models:** select parameters, check units and scaling, and export them for a simulation with their sources attached.

It will not run simulations. It prepares and documents their inputs.

## What is wrong with the current version

- The same content sits in the Markdown reference, its HTML reading edition and the HTML atlas. `scripts/build_html.py` builds the HTML from the Markdown, but a few parts of the HTML atlas are still edited by hand.
- Numbers are stored as sentences ("70.7 ± 9.5 pA (n=29)"), so they cannot be sorted, converted or exported.
- Age and preparation are often missing. Rat sources are flagged, but only as text.
- Nothing shows whether a number has been checked. [verification.md](verification.md) lists the claims still unsupported.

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
| 1. Finish checking | Done: new sources, corrections, rat flags. Done: wording check of the tables. Left: two small gaps listed in verification.md | Every E and M value is confirmed, corrected, or visibly marked unchecked |
| 2. Data | Move content into the data files with automatic checks | Checks pass, and every row of the old files is accounted for |
| 3. Core app | Map, cell and connection pages, sources, search, light/dark | It replaces the old HTML with nothing lost |
| 4. Modelling | Compare, model builder, JSON/CSV export, then NetPyNE | An exported small network loads in NetPyNE with the right units |
| 5. Thinking | Hypotheses, published-model comparison, figure export | Notes survive a reload and an export/import round trip |

Phase 2 waits for phase 1. The old files stay until phase 3 is accepted.

## Main risks

- **Unsupported connections.** 10 of 63 connection rows are only partly supported or have no source.
- **False precision.** Most values come from young animals in slices. The app must show conditions beside the number, not behind a click.
- **Gaps in the model builder.** Many connections have no measured strength or probability. The builder must leave them blank rather than fill in a default.

## Decisions

Decided on 31 December 2026: accuracy before anything else; mouse data first, with rat data flagged and used only to fill gaps.

Open questions are kept in the "On hold" list in [AGENTS.md](../AGENTS.md).
