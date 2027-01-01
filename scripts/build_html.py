"""Rebuild the three generated HTML views from their Markdown sources.

    python3 scripts/build_html.py           # write all three files
    python3 scripts/build_html.py --check   # write nothing, exit 1 if any is out of date

Olfactory_Circuit_Atlas.html   data block and embedded download, from the Markdown atlas
docs/references.html           the whole page, from docs/references.md
Olfactory_Glomerulus_..._Reference.html   the whole page, from the Markdown atlas, plus each
                               connection's ID and checking status from docs/verification.md

Only the Python standard library is used. In the atlas HTML these parts are kept by
hand and not rebuilt: layout, drawing and script; each connection's ID, endpoints,
kind and motif; and the property lists of MC, tufted, SL, SP and interneuron cells.
"""
import base64
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS_MD = ROOT / "Olfactory_Glomerulus_and_Piriform_Cortex_Modeling_Reference.md"
ATLAS_HTML = ROOT / "Olfactory_Circuit_Atlas.html"
READER_HTML = ATLAS_MD.with_suffix(".html")
VERIFY_MD = ROOT / "docs" / "verification.md"
REFS_MD = ROOT / "docs" / "references.md"
REFS_HTML = ROOT / "docs" / "references.html"

CITE = re.compile(r"\[([A-Z]\d\d)\]\[\](?: \(rat\))?")
# HTML table name -> first header cell(s) that identify it in the Markdown
TABLES = {
    "Anatomical scale": "| Quantity | Value and status |",
    "Bulb measurements": "| Bulb measurement |",
    "Synaptic measurements": "| Measurement | Numerical value |",
    "Principal cell comparison": "| Principal cell property |",
    "Afferent parameters": "| Field | Empirical anchor",
    "Odor coding": "| Variable | Scientific constraint |",
    "Plasticity": "| Site/process |",
    "State physiology": "| Regime |",
    "State sweep priors": "| Control | Quiet wake |",
    "Parameter dictionary": "| Entity | Required fields",
    "Receptor priors": "| Mechanism | Initial prior",
    "Models and code": "| ID | Model/source |",
    "Stern model baseline": "| Property | Published value |",
    "Scaling": "| Phase | Suggested network |",
}
# Which rows of the juxtaglomerular table (section 2.3) belong to which cell record
JG_ROWS = {
    "ET": r"^ET ", "PG-ON": r"^PG-ON/PG-ET", "PG-ET": r"^PG-ON/PG-ET", "PG-CR": r"^CR\+ PG",
    "sSAC-DA": r"^DAT\+ SAC", "GC": r"^GC$", "EPL-PV": r"^EPL-PV", "dSAC": r"^dSAC",
}


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def table(md, start):
    """Headers and rows of the table whose header line begins with `start`."""
    lines = md.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(start)]
    if len(hits) != 1:
        raise SystemExit(f"expected one table starting {start!r}, found {len(hits)}")
    i, rows = hits[0], []
    for line in lines[i + 2:]:
        if not line.startswith("|"):
            break
        rows.append(split_row(line))
    headers = split_row(lines[i])
    bad = [r[0] for r in rows if len(r) != len(headers)]
    if bad:
        raise SystemExit(f"wrong number of columns under {start!r}: {bad}")
    return headers, rows


def strip_cites(text):
    return re.sub(r"\s+", " ", re.sub(r"(?:,? )?" + CITE.pattern + r"(?=[;:,.]|$)|" + CITE.pattern, "", text)).strip()


def cites(*texts):
    return list(dict.fromkeys(CITE.findall(" ".join(texts))))


def build_atlas(md, page):
    start = page.index("{", page.index("window.ATLAS"))
    data, length = json.JSONDecoder().raw_decode(page[start:])

    # Connections: pre, post, kind and motif are set by hand in the HTML; the words come from the Markdown.
    _, ob = table(md, "| Pre → post | Effect/receptor |")
    _, pcx = table(md, "| Pre → post | Sign/receptors |")
    edges = {e["id"]: e for e in data["edges"]}
    wanted = [(f"OB{i}", r) for i, r in enumerate(ob, 1)] + [(f"PCx{i}", r) for i, r in enumerate(pcx, 1)]
    if [k for k, _ in wanted] != list(edges):
        raise SystemExit(f"connection IDs differ: {set(k for k, _ in wanted) ^ set(edges)}")
    for key, (label, effect, where, last) in wanted:
        e = edges[key]
        e["label"], e["effect"] = label, effect
        if key.startswith("OB"):
            e["detail"], e["refs"] = where + " —", cites(last)
        else:
            e["detail"], e["refs"] = f"{where} — {strip_cites(last)}", cites(last)

    # Cells
    cells = {c["id"]: c for c in data["cells"]}
    for cid, name, location, role, refs in table(md, "| ID | Population & markers")[1]:
        cells[cid].update(name=name, location=location, role=role, refs=cites(refs))
    jg = table(md, "| Population / property |")[1]
    for cid, pattern in JG_ROWS.items():
        if cid in cells:
            cells[cid]["measurements"] = [r for r in jg if re.search(pattern, r[0])]
    for name, location, physiology, role in table(md, "| Population | Layer/structure |")[1]:
        match = [c for c in cells.values() if c["name"] == name]
        if len(match) != 1:
            raise SystemExit(f"no single HTML cell named {name!r}")
        match[0].update(location=location, role=strip_cites(f"{physiology} {role}"), refs=cites(physiology, role))
    for cid, name, location, role in table(md, "| ID | Type and likely molecular association |")[1]:
        for c in cells.values():
            if c["id"] == cid or c["name"] == cid:
                c.update(name=name, location=location, role=role)

    # Tables, sources, hypotheses
    tables = {}
    for name, head in TABLES.items():
        if head in md:
            headers, rows = table(md, head)
            tables[name] = {"headers": headers, "rows": rows}
    data["tables"] = tables
    urls = dict(re.findall(r"^\[([A-Z]\d\d)\]: (\S+)$", md, re.M))
    titles = dict(re.findall(r"^- \[([A-Z]\d\d)\]\[\] — (.+)$", md, re.M))
    for key, row in ((cites(r[0])[0], r) for r in tables["Models and code"]["rows"]):
        titles.setdefault(key, row[1])
    missing = set(urls) ^ set(titles) | set(CITE.findall(md)) - set(urls)
    if missing:
        raise SystemExit(f"sources without a link, a title or a definition: {sorted(missing)}")
    clean = lambda s: re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", CITE.sub(r"\1", s)).replace("*", "")
    data["sources"] = {k: {"url": u, "title": clean(titles[k])} for k, u in urls.items()}
    for k in rat_sources():
        if k in data["sources"]:
            data["sources"][k]["rat"] = True
    ideas = md[md.index("## 10.4"):md.index("## 10.5")]
    data["ideas"] = re.findall(r"^\d+\. .+$", ideas, re.M)

    page = page[:start] + json.dumps(data, ensure_ascii=False) + page[start + length:]
    embedded = base64.b64encode(md.encode()).decode()
    return re.sub(r"(data:text/markdown;charset=utf-8;base64,)[^\"]+", lambda m: m[1] + embedded, page)


def rat_sources():
    """IDs of sources whose references.md tag is rat only."""
    return re.findall(r"^- \*\*([A-Z]\d\d)\*\*.*\[rat[;,]", REFS_MD.read_text(), re.M)


# --- docs/references.html -------------------------------------------------------

def inline(text):
    """The little Markdown used in references.md, as HTML."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)


def species_group(tag):
    if tag.startswith("rat"):
        return "rat"
    if tag.startswith("mouse"):
        return "mouse"
    return "review" if tag.startswith("review") else "other"


def parse_references(md):
    """[(section title, description, [(subheading, [entry, ...])])]"""
    sections = []
    for block in re.split(r"^## (?=\d+\. )", md, flags=re.M)[1:]:
        title, _, body = block.partition("\n")
        groups, intro = [["", []]], []
        for line in body.split("\n"):
            if line.startswith("### "):
                groups.append([line[4:], []])
            elif line.startswith("- "):
                groups[-1][1].append(line[2:])
            elif line.strip():
                intro.append(line)
        sections.append((title, " ".join(intro), groups))
    return sections


PAPER = re.compile(r"(?:\*\*(?P<id>\w+)\*\* )?(?P<authors>.+?) \((?P<year>\d{4})\)\. (?P<title>.+?)\. \*(?P<journal>.+?)\*\. (?P<rest>.+)$")


def entry_html(line, used):
    key = re.match(r"\*\*(\w+)\*\* ", line)
    key = key[1] if key else ""
    tags = re.findall(r"\[([^\[\]]*)\](?!\()", line)
    tag = tags[-1] if tags else ""
    kind = {"M": "model", "D": "dataset"}.get(key[:1], "paper") if key != "M10" else "paper"
    species = "model" if kind == "model" or tag.startswith("model") else species_group(tag)
    m = PAPER.match(line) if kind == "paper" else None
    links = re.findall(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", line)
    pmid = re.search(r"PMID (\d+)", line)
    if m:
        url = links[0][1]
        buttons = [("PubMed", f"https://pubmed.ncbi.nlm.nih.gov/{pmid[1]}/")] if pmid else []
        buttons = [("DOI" if "doi.org" in url else "Open", url)] + buttons
        main = (f'<h4><a href="{html.escape(url)}">{html.escape(m["title"])}</a></h4>'
                f'<p>{html.escape(m["authors"])} ({m["year"]}). <i>{html.escape(m["journal"])}</i></p>')
        after = line[line.rindex("]") + 1:].strip()
        note = f"<p>{inline(after)}</p>" if after else ""
        year = m["year"]
    else:
        buttons = []
        text = line[len(key) + 5:] if key else line
        text = re.sub(r" \[" + re.escape(tag) + r"\]$", "", text) if tag else text
        main, note = f"<p class=free>{inline(text)}</p>", ""
        y = re.search(r"\((\d{4})\)", line)
        year = y[1] if y else ""
    use = ""
    if used.get(key):
        use = ("<details><summary>Cited for %d connection%s</summary><ul>%s</ul></details>" % (
            len(used[key]), "" if len(used[key]) == 1 else "s",
            "".join(f"<li><b>{i}</b> {html.escape(l)}</li>" for i, l in used[key])))
    btn = "".join(f'<a class=b href="{html.escape(u)}">{n}</a>' for n, u in buttons)
    cls = ' class="sp rat"' if species == "rat" else " class=sp"
    return (f'<li class=e data-s="{species}" data-y="{year}"{f" id={key}" if key else ""}>'
            f"<div class=id>{key or '–'}</div><div>{main}{note}<div class=m>{btn}"
            f"{f'<span{cls}>{html.escape(tag)}</span>' if tag else ''}</div>{use}</div></li>")


def build_references(md, atlas_page):
    start = atlas_page.index("{", atlas_page.index("window.ATLAS"))
    data = json.JSONDecoder().raw_decode(atlas_page[start:])[0]
    used = {}
    for e in data["edges"]:
        for r in e["refs"]:
            used.setdefault(r, []).append((e["id"], e["label"]))
    nav, body, count = [], [], {}
    for n, (title, intro, groups) in enumerate(parse_references(md), 1):
        items = []
        for sub, lines in groups:
            if not lines:
                continue
            rendered = [entry_html(l, used) for l in lines]
            for r in rendered:
                s = re.search(r'data-s="(\w+)"', r)[1]
                count[s] = count.get(s, 0) + 1
            items.append((f"<h3>{html.escape(sub)}</h3>" if sub else "") + f"<ul class=list>{''.join(rendered)}</ul>")
        total = sum(len(g[1]) for g in groups)
        nav.append(f'<li><a href="#t{n}">{html.escape(title.split(". ", 1)[1])}</a> <span>{total}</span></li>')
        body.append(f"<section id=t{n}><h2>{html.escape(title)}</h2><p class=intro>{inline(intro)}</p>{''.join(items)}</section>")
    names = {"mouse": "Mouse", "rat": "Rat", "review": "Review", "model": "Model", "other": "Other"}
    checks = "".join(f'<label><input type=checkbox value={k} checked> {v} <span>{count[k]}</span></label>'
                     for k, v in names.items() if k in count)
    return (TEMPLATE.replace("@TOTAL@", str(sum(count.values()))).replace("@NAV@", "".join(nav))
            .replace("@CHECKS@", checks).replace("@BODY@", "".join(body)))


TEMPLATE = """<!doctype html>
<!-- Generated from docs/references.md by scripts/build_html.py. Do not edit by hand. -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>References: olfactory circuit atlas</title><style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#191a1b);--ink:light-dark(#1b1c1d,#e6e6e4);--soft:light-dark(#5d6063,#a2a5a8);--line:light-dark(#d9dbdd,#383b3e);--link:light-dark(#1a5796,#86b7ea);--rat:light-dark(#8a4b00,#e9ae62)}
*{box-sizing:border-box}html{scroll-padding-top:5.5rem}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--link);text-underline-offset:2px}a:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:2px solid var(--link);outline-offset:2px}
.wrap{max-width:1160px;margin:auto;padding:0 24px}header{padding:32px 0 12px}h1{font-size:28px;line-height:1.2;margin:0 0 8px}header p{margin:0;max-width:70ch;color:var(--soft)}
.bar{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line)}.bar .wrap{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;padding-top:12px;padding-bottom:12px}
input[type=search]{flex:1 1 260px;font:inherit;padding:7px 10px;border:1px solid var(--soft);border-radius:4px;background:transparent;color:inherit}select{font:inherit;padding:6px;border-radius:4px}
fieldset{border:0;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px}label{white-space:nowrap}label span,nav span{color:var(--soft);font-size:13px;font-variant-numeric:tabular-nums}
.cols{display:grid;grid-template-columns:250px minmax(0,1fr);gap:44px;align-items:start}nav{position:sticky;top:84px;max-height:calc(100vh - 100px);overflow:auto;font-size:14px;padding:22px 0}
nav ol{margin:0;padding-left:22px}nav li{margin:0 0 7px}nav a{color:inherit;text-decoration:none}nav a:hover{text-decoration:underline}
section{padding-top:22px}h2{font-size:21px;margin:0 0 2px}h3{font-size:16px;margin:20px 0 0}.intro{margin:0 0 8px;color:var(--soft);max-width:70ch}
.list{list-style:none;margin:0;padding:0}.e{display:grid;grid-template-columns:48px minmax(0,1fr);gap:10px;padding:14px 0;border-top:1px solid var(--line)}.id{font-weight:600;font-variant-numeric:tabular-nums}
h4{font-size:16px;font-weight:600;line-height:1.4;margin:0}.e p{margin:2px 0;font-size:15px;color:var(--soft)}.e p.free{color:var(--ink)}.m{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14px;margin-top:4px}.sp{color:var(--soft)}.rat{color:var(--rat);font-weight:600}
details{font-size:14px;margin-top:4px}summary{cursor:pointer;color:var(--soft)}details ul{margin:4px 0 0;padding-left:20px}[hidden]{display:none!important}#none{padding:30px 0}
@media(max-width:820px){.cols{display:block}nav{position:static;max-height:none;padding-bottom:0}.wrap{padding:0 16px}.bar{position:static}html{scroll-padding-top:1rem}}
@media print{.bar,nav{display:none}.cols{display:block}}
</style></head><body>
<div class="wrap"><header><h1>References</h1><p>@TOTAL@ papers, model archives and datasets, by topic.</p></header></div>
<div class="bar"><div class="wrap"><input type="search" id="q" placeholder="Search title, author, ID or connection" aria-label="Search references"><fieldset aria-label="Type of source">@CHECKS@</fieldset><select id="o" aria-label="Order"><option value="t">By topic</option><option value="n">Newest first</option><option value="a">Oldest first</option></select><span id="c" role="status"></span></div></div>
<div class="wrap cols"><nav aria-label="Topics"><ol>@NAV@</ol></nav><main><p id="none" hidden>No reference matches. Clear the search or tick more source types.</p>@BODY@<section id="flat" hidden><h2>All references by year</h2><ul class="list"></ul></section></main></div>
<script>
const $=s=>document.querySelector(s),all=[...document.querySelectorAll('.e')].map(el=>({el,home:el.parentNode,text:el.textContent.toLowerCase()})),topics=[...document.querySelectorAll('section:not(#flat)')],flat=$('#flat');
function update(){const words=$('#q').value.toLowerCase().split(/\\s+/).filter(Boolean),on=new Set([...document.querySelectorAll('fieldset input:checked')].map(x=>x.value)),order=$('#o').value;let n=0;
 const list=order==='t'?all:[...all].sort((a,b)=>(order==='n'?-1:1)*((+a.el.dataset.y||0)-(+b.el.dataset.y||0)));
 for(const x of list){const ok=on.has(x.el.dataset.s)&&words.every(w=>x.text.includes(w));x.el.hidden=!ok;n+=ok;(order==='t'?x.home:flat.querySelector('ul')).append(x.el)}
 flat.hidden=order==='t'||!n;topics.forEach(s=>{s.hidden=order!=='t'||!s.querySelector('.e:not([hidden])');s.querySelectorAll('h3').forEach(h=>h.hidden=!h.nextElementSibling.querySelector('.e:not([hidden])'))});
 $('nav').style.visibility=order==='t'?'':'hidden';$('#none').hidden=n>0;$('#c').textContent=n+' shown'}
$('#q').oninput=update;$('#o').onchange=update;document.querySelectorAll('fieldset input').forEach(x=>x.onchange=update);update();
</script></body></html>
"""


# --- the Markdown atlas as a page to read ----------------------------------------

EVIDENCE = {"E": "Experimental finding", "D": "Derived by arithmetic from published values", "M": "Published model parameter",
            "P": "Proposed modeling choice, not a measurement", "U": "Unknown, or no source found"}


def slug(text):
    return re.sub(r" ", "-", re.sub(r"[^\w\- ]", "", text.lower()).strip())


def rich(text, titles, rat):
    """Inline Markdown of the atlas as HTML."""
    held = []

    def hold(s):
        held.append(s)
        return f"\x00{len(held) - 1}\x00"

    def cite(m):
        k = m[1]
        label = f"{k} (rat)" if k in rat else k
        return hold(f'<a class="c{" r" if k in rat else ""}" href="#{k}" title="{html.escape(titles.get(k, k))}">{label}</a>')

    text = re.sub(r"`([^`]+)`", lambda m: hold(f"<code>{html.escape(m[1], quote=False)}</code>"), text)
    text = CITE.sub(cite, text)
    text = re.sub(r"\[([^\]]+)\]\((#[^)]+|https?://(?:[^()\s]|\([^()\s]*\))+)\)",
                  lambda m: hold(f'<a href="{html.escape(m[2])}">') + m[1] + hold("</a>"), text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?=\S)([^*]+?)(?<=\S)\*(?![\w*])", r"<i>\1</i>", text)
    while "\x00" in text:
        text = re.sub(r"\x00(\d+)\x00", lambda m: held[int(m[1])], text)
    return text


def badge(cell):
    """Mark the evidence letter that opens a table cell, or stands in brackets in it."""
    mark = lambda k: f'<abbr class="ev ev{k}" title="{EVIDENCE[k]}">{k}</abbr>'
    cell = re.sub(r"^([EDMPU])(?=$|[ ,;:])", lambda m: mark(m[1]), cell)
    return re.sub(r"\(([EDMPU])(?=[),])", lambda m: "(" + mark(m[1]), cell)


def build_reader(md, verify):
    rat = set(rat_sources())
    urls = dict(re.findall(r"^\[([A-Z]\d\d)\]: (\S+)$", md, re.M))
    plain = lambda s: re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", CITE.sub(r"\1", s)).replace("*", "")
    titles = {k: plain(v) for k, v in re.findall(r"^- \[([A-Z]\d\d)\]\[\] — (.+)$", md, re.M)}
    for row in table(md, TABLES["Models and code"])[1]:
        titles.setdefault(cites(row[0])[0], plain(row[1]))
    status = {m[0]: (m[1].strip(), m[2].strip()) for m in
              re.findall(r"^\| ((?:OB|PCx)\d+) \|[^|]*\|([^|]*)\|([^|]*)\|$", verify, re.M)}
    fmt = lambda s: rich(s, titles, rat)
    body_md = md[:md.index("### Linked citation definitions")]
    body_md = re.sub(r"^## Contents\n.*?^---\n", "", body_md, flags=re.S | re.M)
    lines = body_md.split("\n")
    title, subtitle = lines[0][2:], lines[1][3:]
    out, nav, i = [], [], 2
    chapter = section = False
    special = re.compile(r"(#{1,3} |!\[|\||[-*] |\d+\. |    |---$)")

    def close_section():
        return "</section>" if section else ""

    while i < len(lines):
        line = lines[i]
        h = re.match(r"(#{1,3}) (.+)", line)
        if h:
            level, text = len(h[1]), h[2]
            sid = slug(text)
            out.append(close_section())
            if level == 1:
                out.append(("</div>" if chapter else "") + "<div class=ch>")
                chapter = True
                nav.append([sid, text, []])
            elif level == 2 and nav:
                nav[-1][2].append((sid, text))
            elif not nav or not chapter:
                nav.append([sid, text, []])
            out.append(f'<section id="{sid}"><h{level + 1}>{fmt(text)}</h{level + 1}>')
            section = True
        elif line.startswith("|"):
            headers, rows = split_row(line), []
            right = [c.endswith(":") for c in split_row(lines[i + 1])]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            prefix = {"| Pre → post | Effect/receptor |": "OB", "| Pre → post | Sign/receptors |": "PCx"}
            prefix = next((v for k, v in prefix.items() if line.startswith(k)), "")
            al = lambda n: " class=n" if right[n] else ""
            head = "".join(f"<th{al(n)}>{fmt(c)}</th>" for n, c in enumerate(headers))
            trs = []
            for n, row in enumerate(rows, 1):
                cells = "".join(f"<{'th scope=row' if c == 0 else 'td'}{al(c)}>{badge(fmt(v))}</{'th' if c == 0 else 'td'}>"
                                for c, v in enumerate(row))
                rid = ""
                if prefix:
                    key = f"{prefix}{n}"
                    if key not in status:
                        raise SystemExit(f"{key} has no row in {VERIFY_MD.name}")
                    word, basis = status[key]
                    cells += (f'<td><span class="st st{word[0]}">{html.escape(word)}</span>'
                              f"<small>{html.escape(basis.replace('`', ''))}</small></td>")
                    cells = cells.replace("<th scope=row>", f"<th scope=row><small>{key}</small> ", 1)
                    rid = f' id="{key}"'
                own = re.fullmatch(r"\[([A-Z]\d\d)\]\[\]", row[0])
                if own:
                    rid = f' id="{own[1]}"'
                    cells = cells.replace(f'href="#{own[1]}"', f'href="{html.escape(urls[own[1]])}"', 1)
                trs.append(f"<tr{rid}>{cells}</tr>")
            if prefix:
                head += "<th>Checked against the source</th>"
            wide = " wide" if len(headers) > 6 else ""
            out.append(f'<div class="t{wide}" tabindex=0><table><thead><tr>{head}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')
            continue
        elif line.startswith("!["):
            alt, path = re.fullmatch(r"!\[(.*)\]\((.+)\)", line).groups()
            svg = (ROOT / path).read_text().replace("<svg ", f'<svg role="img" aria-label="{html.escape(alt)}" ', 1)
            out.append(f"<figure tabindex=0>{svg}</figure>")
        elif line.startswith("    "):
            block = []
            while i < len(lines) and lines[i].startswith("    "):
                block.append(lines[i][4:])
                i += 1
            out.append(f"<pre tabindex=0>{html.escape(chr(10).join(block), quote=False)}</pre>")
            continue
        elif re.match(r"(- |\d+\. )", line):
            tag = "ul" if line.startswith("-") else "ol"
            items = []
            while i < len(lines) and re.match(r"- " if tag == "ul" else r"\d+\. ", lines[i]):
                text = re.sub(r"^(- |\d+\. )", "", lines[i])
                own = re.match(r"\[([A-Z]\d\d)\]\[\] — ", text)
                if own:
                    k = own[1]
                    text = text[own.end():]
                    linked = (f'<li id="{k}"><a class="c{" r" if k in rat else ""}" href="{html.escape(urls[k])}">'
                              f'{k}{" (rat)" if k in rat else ""}</a> {fmt(text)} <a href="{html.escape(urls[k])}">Open paper</a></li>')
                    items.append(linked)
                else:
                    items.append(f"<li>{fmt(text)}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        elif line.strip() and line != "---":
            block = []
            while i < len(lines) and lines[i].strip() and not (block and special.match(lines[i])):
                block.append(lines[i].rstrip() + ("<br>" if lines[i].endswith("  ") else ""))
                i += 1
            text = fmt(" ".join(block)).replace("&lt;br&gt;", "<br>")
            out.append(f"<p>{text}</p>")
            continue
        i += 1
    out.append(close_section() + ("</div>" if chapter else ""))
    page = "".join(out)
    dead = set(re.findall(r'href="#([^"]+)"', page)) - set(re.findall(r'id="([^"]+)"', page))
    if dead:
        raise SystemExit(f"links to nowhere in the reading page: {sorted(dead)}")
    menu = "".join(f'<li><a href="#{s}">{html.escape(t)}</a>' + ("<ul>" + "".join(
        f'<li><a href="#{a}">{html.escape(b)}</a></li>' for a, b in subs) + "</ul>" if subs else "") + "</li>" for s, t, subs in nav)
    key = "".join(f'<span><abbr class="ev ev{k}">{k}</abbr> {v}</span>' for k, v in EVIDENCE.items())
    return (READER.replace("@TITLE@", html.escape(title)).replace("@SUB@", html.escape(subtitle))
            .replace("@NAV@", menu).replace("@KEY@", key).replace("@BODY@", page))


READER = """<!doctype html>
<!-- Generated from the Markdown atlas by scripts/build_html.py. Do not edit by hand. -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@</title><style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#191a1b);--ink:light-dark(#1b1c1d,#e6e6e4);--soft:light-dark(#5d6063,#a2a5a8);--line:light-dark(#d9dbdd,#383b3e);--fill:light-dark(#f3f4f5,#232527);--link:light-dark(#1a5796,#86b7ea);--rat:light-dark(#8a4b00,#e9ae62);--good:light-dark(#1d6547,#7fcaa5)}
*{box-sizing:border-box}html{scroll-padding-top:5rem}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--link);text-underline-offset:2px}:focus-visible{outline:2px solid var(--link);outline-offset:2px}
.wrap{max-width:1500px;margin:auto;padding:0 28px}header{padding:32px 0 14px}h1{font-size:30px;line-height:1.2;margin:0 0 6px}header p{margin:0;color:var(--soft)}
.bar{position:sticky;top:0;z-index:4;background:var(--bg);border-bottom:1px solid var(--line)}.bar .wrap{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;padding-top:11px;padding-bottom:11px}
input{flex:0 1 380px;font:inherit;padding:7px 10px;border:1px solid var(--soft);border-radius:4px;background:transparent;color:inherit}.key{display:flex;flex-wrap:wrap;gap:3px 16px;font-size:13px;color:var(--soft)}
.cols{display:grid;grid-template-columns:270px minmax(0,1fr);gap:48px;align-items:start}nav{position:sticky;top:70px;max-height:calc(100vh - 80px);overflow:auto;font-size:14px;line-height:1.4;padding:24px 4px}
nav ul{list-style:none;margin:0;padding:0}nav>ul>li{margin-bottom:13px}nav>ul>li>a{font-weight:600}nav ul ul{margin-top:5px;padding-left:12px}nav ul ul li{margin-bottom:5px}nav a{color:inherit;text-decoration:none}nav a:hover{text-decoration:underline}nav a.on{color:var(--link);text-decoration:underline}
main{padding:24px 0 80px}p,main>section>ul,section>ul,section>ol{max-width:82ch}p{margin:0 0 14px}li{margin-bottom:7px}
h2{font-size:26px;line-height:1.25;margin:52px 0 14px;padding-top:20px;border-top:2px solid var(--ink)}h3{font-size:20px;line-height:1.3;margin:36px 0 10px}h4{font-size:17px;margin:28px 0 8px}
.t{overflow:auto;max-height:82vh;margin:14px 0 24px;border:1px solid var(--line);border-radius:4px}table{border-collapse:separate;border-spacing:0;width:100%;font-size:14.5px;line-height:1.5}
th,td{text-align:left;vertical-align:top;padding:9px 13px;border-bottom:1px solid var(--line);min-width:110px}tbody tr:last-child>*{border-bottom:0}thead th{position:sticky;top:0;z-index:2;background:var(--fill)}tbody th{font-weight:600;background:var(--bg);position:sticky;left:0;z-index:1;max-width:270px}
thead th:first-child{left:0;z-index:3}.n{text-align:right;font-variant-numeric:tabular-nums}.wide th,.wide td{min-width:76px;padding:8px 10px}
figure{margin:14px 0 8px;overflow:auto}figure svg{display:block;width:100%;min-width:820px;max-width:1120px}
pre{overflow:auto;background:var(--fill);padding:16px;border-radius:4px;font-size:13.5px;line-height:1.5}code{font-size:.92em}small{display:block;font-size:12.5px;color:var(--soft);font-weight:400}
.c{font-size:.84em;white-space:nowrap;text-decoration:none;border:1px solid var(--line);border-radius:3px;padding:0 4px}.c:hover{border-color:var(--link)}.r{color:var(--rat)}
.ev{display:inline-block;min-width:1.5em;text-align:center;font-size:.84em;font-weight:600;text-decoration:none;border:1px solid var(--soft);border-radius:3px;line-height:1.35}.evP,.evU{border-style:dashed}.evU{color:var(--rat)}
.st{font-weight:600}.stS{color:var(--good)}.stP,.stU,.stF{color:var(--rat)}:target{background:light-dark(#fff4cf,#453a16)}tr:target>*{background:light-dark(#fff4cf,#453a16)}
[hidden]{display:none!important}
@media(max-width:900px){.cols{display:block}nav{position:static;max-height:none;padding-bottom:0}nav ul ul{display:none}.wrap{padding:0 16px}.bar{position:static}html{scroll-padding-top:1rem}tbody th{position:static}.t{max-height:none}}
@media print{.bar,nav{display:none}.cols{display:block}.t{overflow:visible;max-height:none;border:0}thead th,tbody th{position:static}body{font-size:11px}table{font-size:9px}th,td{min-width:0!important;padding:3px 5px}tr{break-inside:avoid}}
</style></head><body>
<div class="wrap"><header><h1>@TITLE@</h1><p>@SUB@</p></header></div>
<div class="bar"><div class="wrap"><input type="search" id="q" placeholder="Filter by cell, connection, value or source" aria-label="Filter the reference"><span id="c" role="status"></span><div class="key">@KEY@</div></div></div>
<div class="wrap cols"><nav aria-label="Contents"><ul>@NAV@</ul></nav><main><p id="none" hidden>Nothing matches. Clear the filter to see everything.</p>@BODY@</main></div>
<script>
const $=s=>document.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)],q=$('#q');
const units=$$('main tbody tr,main section>p,main section>pre,main section li').map(el=>({el,text:el.textContent.toLowerCase()}));
function filter(){const w=q.value.toLowerCase().split(/\\s+/).filter(Boolean);let n=0;for(const u of units){const ok=w.every(x=>u.text.includes(x));u.el.hidden=!ok;n+=ok}
 $$('main .t').forEach(t=>t.hidden=!t.querySelector('tbody tr:not([hidden])'));$$('main section').forEach(s=>s.hidden=w.length>0&&!s.querySelector('tbody tr:not([hidden]),p:not([hidden]),pre:not([hidden]),li:not([hidden])'));
 $$('main .ch').forEach(c=>{const open=c.querySelector('section:not([hidden])');c.hidden=!open;if(open&&w.length)c.querySelector('section').hidden=false});$('#none').hidden=n>0;$('#c').textContent=w.length?n+' matching':''}
q.oninput=filter;
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&q.value){q.value='';filter()}});
const links=new Map($$('nav a').map(a=>[decodeURIComponent(a.hash.slice(1)),a]));
const seen=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting&&links.has(e.target.id)){links.forEach(a=>a.classList.remove('on'));links.get(e.target.id).classList.add('on')}},{rootMargin:'-80px 0px -75% 0px'});$$('main section').forEach(s=>seen.observe(s));
</script></body></html>
"""


def main():
    md = ATLAS_MD.read_text()
    atlas = build_atlas(md, ATLAS_HTML.read_text())
    built = {ATLAS_HTML: atlas, REFS_HTML: build_references(REFS_MD.read_text(), atlas),
             READER_HTML: build_reader(md, VERIFY_MD.read_text())}
    stale = [p for p, new in built.items() if not p.exists() or p.read_text() != new]
    if "--check" in sys.argv:
        print("out of date: " + ", ".join(p.name for p in stale) if stale else "all three files are up to date")
        raise SystemExit(bool(stale))
    for p in stale:
        p.write_text(built[p])
    print("rebuilt: " + (", ".join(p.name for p in stale) or "nothing had changed"))


if __name__ == "__main__":
    main()
