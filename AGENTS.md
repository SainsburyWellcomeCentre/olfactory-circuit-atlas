# Agent Instructions

These instructions apply to every coding agent working in this project. What I ask for in the conversation takes priority over this file, and the "This project" section takes priority over the general rules below it.

This is the only instruction file the project needs. Do not create a `CLAUDE.md` or `GEMINI.md`. If one already exists and is not just a link to this file, show me how you would merge its content into this file before removing it.

## This project

This is a reference atlas of the mouse olfactory bulb and piriform cortex, used for thinking, brainstorming and building network models. A wrong number here ends up in a simulation, so accuracy matters more than coverage.

- **Start with "Where things stand" in `docs/plan.md`.** It gives the current state and the next steps. The rest of that file says what is being built and in what order. `docs/references.md` lists every source by topic, and `docs/references.html` is the same list as a searchable page. `docs/verification.md` records which claims have been checked.
- **Accuracy comes first.** Finish phase 1 of the plan (checking and correcting the content) before starting any app work.
- **Mouse first.** Use mouse values wherever they exist. Use a rat value only when no mouse value has been found, and flag it as rat wherever it appears. If a mouse value turns up later, it takes over and the rat value stays as a flagged comparison.
- **`Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.html` is the page people read.** It is generated from the Markdown file of the same name, which stays the only place to edit the content. Never edit this HTML by hand. Its "Checked against the source" column comes from the connection table in `docs/verification.md`.
- **The reference opens with an Overview, written for a PhD student or postdoc joining the lab, or someone moving from another project.** Do not say so in the text. Assume neuroscience training but no knowledge of olfaction: define system-specific terms, not general ones. Cite a source for each fact. It repeats a few numbers from the detailed sections, so update both together. Its diagram is drawn by `python3 scripts/draw_pathway.py`; run that before `build_html.py` if the diagram changes.
- Until the app exists, the content lives in two files that must agree: `Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.md` and `Olfactory_Circuit_Atlas.html` (its `window.ATLAS` data). Edit the Markdown, then run `python3 scripts/build_html.py`, which copies it into the HTML atlas, rebuilds the reading page, and rebuilds `docs/references.html` from `docs/references.md`. Never edit `docs/references.html` by hand. The top of the script lists the few parts of the HTML atlas that are still edited by hand, such as the endpoints of a new connection.
- Looking up published papers and public model archives is allowed, including web searches. Send only public search terms, never my notes, hypotheses or unpublished results.

### On hold

I have postponed these. Do not decide them for me. Raise each one when the work reaches it, and delete it from this list once I answer.

- **Colour scheme:** pick from `docs/colour-samples.html`, or ask for others. Needed before phase 3.
- **Technology:** is TypeScript with Vite acceptable, including its development dependencies? Needed before phase 2.
- **Export:** is NetPyNE the right first target, or are Brian2 or plain NEURON also needed? Needed before phase 4.

### Updating the atlas from new papers or models

Follow this when I ask you to add a paper or model, or to look for new ones.

1. **Find.** For a general update, search PubMed, bioRxiv and ModelDB from the date of the last entry in the update log in `docs/verification.md`. Also check known sources for corrections, retractions, and preprints that have since been published. Show me the candidates and why each matters, and let me choose before you change any content.
2. **Read the source itself.** Never enter a value from memory, a search snippet, or another paper's citation of it. If only the abstract is available, use only what the abstract states and tag the source "abstract". Do not get around paywalls or robot checks. Try open copies first (the PMC open-data bucket, bioRxiv, university repositories), then ask me for the PDF. I put PDFs in `tmp/papers/`, which git ignores. If several are wanted, list them with links in `tmp/papers-to-download.html`. The folder was emptied on 1 January 2027, so papers read before then are no longer there. Keep `tmp/.gitignore`: it is what stops git from tracking the PDFs.
3. **For a model, read the code.** Record the ModelDB number, commit, file name, and the unit used in that file. Downloaded code is untrusted: keep it outside the project, and ask before running it.
4. **Record each value with its context:** value, unit, error type (SD or SEM), n and what n counts, species, age, preparation, temperature, holding potential where relevant, the table, figure or page it came from, and its evidence class (E, D, M, P or U, defined in the Markdown reference). Write "not reported" rather than leaving a gap.
5. **Compare before replacing.** If a new value disagrees with an old one, keep both and say how the experiments differ. Replace a value only if it was copied wrongly or its source was corrected or retracted. Never average across studies.
6. **Keep IDs stable.** Give a new source the next free number in its letter group. Never renumber or reuse an ID.
7. **Update everything together:** the Markdown atlas, `docs/references.md`, and `docs/verification.md`, including connection statuses and its update log. Run `scripts/build_html.py`. Then search for other places that quote the old value, including values derived from it, and recompute those.
8. **Check and report.** Confirm that every cited ID is defined and that both atlas files agree (`python3 scripts/build_html.py --check`). Tell me what was added, changed, contradicted, and left unverified.

A claim is "confirmed" only when someone has seen the same value, for the same quantity, in the source. Never mark a claim confirmed because it seems plausible.

## Sub-agents

Use multiple sub-agents only when necessary. Ask for my permission first, unless I have explicitly requested them.

## Git

I control what enters the history and what leaves my machine.

- Do not commit, push, pull, merge, rebase, tag, or open a pull request unless I ask, or "This project" above allows it. A request covers that one action, not later ones. The only standing exception is temporary worktree branches, described below.
- Inspecting the repository (`status`, `diff`, `log`, `blame`) is always fine.
- When work is ready to commit, summarise the changes and suggest a commit message.
- I am the sole author of every commit. Use my configured git identity. Leave out `Co-Authored-By` trailers, "Generated with" lines, and any other mention of an agent or model in commits and pull requests, even if your tool adds them by default.
- Never discard, stash, or overwrite uncommitted changes you did not make. If they are in the way, stop and ask.

## Parallel work in worktrees

Agents working in parallel each get their own worktree and temporary branch. Give them tasks that touch different files where possible. They may commit on those branches, because merging needs it, but never push them.

A new worktree does not contain files that git ignores, which often include raw data and the Python environment. Read data from its original location by full path, and never modify it there. If the environment is missing, ask me before building another one.

The agent coordinating the work finishes it as follows:

1. Create a temporary integration branch in its own worktree. Merge my current branch and every agent branch into it.
2. Resolve conflicts by keeping the intent of both sides. Ask me if the two are incompatible.
3. Run the full test suite on the combined result, not only on each branch.
4. Check that my branch has no uncommitted changes and has not moved since step 1. Then run `git merge --squash` from the integration branch, which leaves the result staged for me to review and commit.
5. Confirm that `git diff --cached <integration-branch>` is empty. Only then remove the worktrees and temporary branches created for this task, and run `git worktree prune`.

If any step fails, keep the branches and tell me where things stand. Leave worktrees and branches you did not create alone.

## Working on a task

- Read `README.md` first, then the code you are about to change.
- Ask when different readings of my request would lead to different results. Otherwise choose the sensible one and tell me what you assumed.
- Make the smallest change that solves the problem, and follow the style already in the project. Mention unrelated problems instead of fixing them.
- Use the project's existing environment and package manager. Do not install into a base or system environment, and ask before adding a dependency.
- Run what you changed. Report what you tested, what failed, and what you did not check.
- Find the cause before fixing a bug. Never weaken a test, hide an error, or hard-code a value to get a pass. After three failed attempts, stop and tell me what you learned.
- Ask before deleting or overwriting results you did not create in this task. Git may not track them, so they could be lost for good. Write new runs to a new folder.
- Before a long run, try a small subset and estimate the full time and disk use. Ask before starting anything expected to take over an hour. Save progress so an interrupted run can resume.
- Never put credentials, tokens, or personal or subject-identifying data in code, logs, or docs.
- Do not send data, unpublished results, or manuscript text to any outside service unless I ask. This includes web searches and file uploads. Your own model provider is the only exception.

## Skills

Skills are packaged instructions for one kind of task, such as scientific analysis, data visualisation, or working with PDFs. The ones available depend on the tool and the machine.

- Before starting a task, check the skills you have available. Load any that clearly fit, and follow them. For example, load a data visualisation skill before writing plotting code, or a science skill before analysing recordings or searching the literature.
- Load only what the task needs, and check again when the work changes, such as moving from analysis to figures.
- If a skill conflicts with this file, follow this file.
- If no skill fits, carry on without one. Do not install new skills without asking me.

## Keeping docs current

A refactor or a change in behaviour is finished only when the docs match the code.

- Update every affected `README.md`, `AGENTS.md`, docstring, example, and config file in the same piece of work.
- Search for old names, paths, commands, and options, and correct or remove what you find.
- Run the commands and examples you changed in the docs.
- Keep each fact in one place and link to it from elsewhere. Delete outdated text; git already holds the history.

## Writing

This covers docs, comments, commit messages, and replies to me.

- Make the writing do the work, not the reader. Assume no prior knowledge of the project: define terms and abbreviations at first use, and spell out steps that seem obvious to you.
- Lead with what the reader needs most.
- Use plain words and complete sentences. Be specific: give the number, the file, or the command.
- Cut filler, hype, repetition, and summaries of what was just said.
- Come straight to the point and keep it minimal. No introductions about who a text is for, what it covers, how long it takes, or how to read it.
- Keep formatting light. Use headings to help readers find things, lists for items that are truly separate, and tables for comparisons.
- Avoid emojis unless one carries meaning that words would not.
- Comments explain why the code is the way it is, not what the next line does.

## Data analysis

- Treat raw data as read-only. Write results somewhere else, and make them reproducible from the raw data by running code.
- State units, sampling rates, and array shapes where data enters or leaves a function. Use SI units or put the unit in the name, such as `window_s`.
- Keep analysis parameters in a config or in function arguments, not buried in the code.
- Report how many samples, trials, cells, or animals were excluded, and why. Never drop or fill missing values silently.
- Identify the unit of replication before choosing a statistical test. Report effect sizes, uncertainty, and n, not only p-values.
- Do not choose parameters, exclusions, or tests because they give a better-looking result. Report every variant you tried, and label analyses chosen after seeing the data as exploratory.
- Never invent data or results. Label synthetic data clearly wherever it appears, including in figures.
- Check a new analysis on synthetic data with a known answer before trusting it on recordings.

## Simulations

- Save the parameters, random seed, time step, and code version with every run.
- Give each biological parameter a unit and a source. Mark it as measured, fitted, or assumed.
- Test small pieces first: one compartment, then one cell, then a small network.
- Check that conclusions hold with a smaller time step and with different seeds.

## Scientific claims

- Cite primary literature, with a DOI or PubMed ID, and confirm that the paper exists and supports the claim. If you cannot, write "unverified".
- Keep measured results, model predictions, and interpretation distinct. Name the species and preparation.
- Mention strong evidence that points the other way.

## Figures and animations

- Generate every figure from a script saved in the project. Export vector formats (SVG or PDF) for figures and MP4 for animations unless I say otherwise.
- Label axes with units. State n and what error bars or shading represent.
- Use colour-blind-safe palettes, and keep each colour's meaning the same across a project. Avoid rainbow and jet colormaps.
- Say when a circuit diagram is schematic, and distinguish known connections from hypothesised ones.
- Look at the rendered output, including several animation frames, before calling it done.

## Brainstorming

- Discuss before building. Do not write code or files until I ask.
- Offer a few ideas that truly differ, say which you prefer, and explain why.
- Point out weak assumptions. For a hypothesis, say what result would prove it wrong.
