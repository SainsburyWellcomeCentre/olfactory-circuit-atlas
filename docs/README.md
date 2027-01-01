# Documents

**To read the reference, open [Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.html](../Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.html) in a browser.** It starts with an overview, followed by the detailed reference: cells, connections, measurements, models and sources, with a filter, links to every paper, and a note beside each connection saying whether it was checked against its source. The [circuit atlas](../Olfactory_Circuit_Atlas.html) shows the same content as an interactive diagram.

- [plan.md](plan.md): what the app will be, how its data is stored, and the order of work.
- [references.html](references.html): every source, grouped by topic, with links to read each paper. Open it in a browser to search, or to filter by species, model or year.
- [references.md](references.md): the same list as plain text. Edit this one; the HTML page is generated from it.
- [colour-samples.html](colour-samples.html): four colour schemes to choose from, in light and dark. Open it in a browser.
- [verification.md](verification.md): which atlas claims have been checked against their sources, what was wrong, and what is still unchecked.

The reference is edited in [Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.md](../Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.md), not in the HTML. After editing that file, `references.md` or `verification.md`, run `python3 scripts/build_html.py` from the project folder. It rebuilds the reading page, `references.html` and the data inside the circuit atlas, and needs only Python.

How to add a new paper or model is described in the "This project" section of [AGENTS.md](../AGENTS.md).
