# Agent Instructions

These instructions apply to every coding agent working in this project. What I ask for in the conversation takes priority over this file, and the "This project" section takes priority over the general rules below it.

This is the only instruction file the project needs. Do not create a `CLAUDE.md` or `GEMINI.md`. If one already exists and is not just a link to this file, show me how you would merge its content into this file before removing it.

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
