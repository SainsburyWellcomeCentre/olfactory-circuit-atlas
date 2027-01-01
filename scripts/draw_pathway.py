"""Draw docs/figures/pathway.svg, the schematic in the overview.

    python3 scripts/draw_pathway.py

Run scripts/build_html.py afterwards: it copies the figure into the reading page.
Excitation is teal with an arrowhead and inhibition is pink with a flat bar, the same
meanings as in the circuit atlas, so the figure can be read without color.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "figures" / "pathway.svg"

BANDS = [  # x, y, width, height, layer label, label on the right
    (0, 46, 520, 168, "GL", False), (0, 214, 520, 104, "EPL", False),
    (0, 318, 520, 92, "MCL", False), (0, 410, 520, 124, "GCL", False),
    (590, 46, 470, 104, "L1a", True), (590, 150, 470, 64, "L1b", True),
    (590, 214, 470, 126, "L2", True), (590, 340, 470, 194, "L3", True),
]
BOXES = [  # x, y, width, height, lines, inhibitory
    (30, 108, 100, 44, ["OSN axons"], False), (200, 60, 110, 42, ["SAC"], True),
    (200, 154, 110, 44, ["ET"], False), (390, 108, 110, 44, ["PG"], True),
    (20, 244, 130, 44, ["PV cells"], True), (390, 244, 110, 44, ["TC"], False),
    (200, 344, 110, 44, ["MC"], False), (200, 446, 110, 44, ["GC"], True),
    (390, 446, 110, 44, ["dSAC"], True), (735, 58, 130, 42, ["HZ, NG"], True),
    (620, 248, 110, 44, ["SL"], False), (880, 248, 110, 44, ["SP"], False),
    (620, 400, 130, 44, ["fMP, rMP"], True),
]
EXCITE = [
    "M130 118L194 90", "M130 141L194 167", "M130 129H384", "M240 154V108", "M310 168L384 145", "M118 152L228 338",
    "M256 198V338", "M310 190L394 239", "M200 374L84 294", "M240 388V440",
    "M500 262H555V130H650V242", "M310 366H555V262", "M650 130H950V242", "M800 130V106",
    "M730 270H874", "M990 262C1030 250 1030 292 996 282", "M694 292V394", "M886 292L756 404",
    "M955 292V514H445V496", "M445 514H255V496",
]
INHIBIT = [
    "M278 102V148", "M446 152V238", "M402 152L300 338", "M138 288L194 350", "M272 446V394", "M390 468H316",
    "M735 79H696V242", "M865 79H910V242", "M656 400V298", "M750 424L920 298",
]


def box(x, y, w, h, lines, inhibitory):
    first = y + h / 2 + 5 - 9 * (len(lines) - 1)
    text = "".join(f'<text x="{x + w / 2}" y="{first + 18 * i}">{t}</text>' for i, t in enumerate(lines))
    return f'<rect class="fg-{"i" if inhibitory else "e"}" x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>{text}'


def main():
    parts = ['<text class="fg-h" x="0" y="30">Olfactory bulb</text><text class="fg-h" x="590" y="30">Piriform cortex</text>']
    for x, y, w, h, name, right in BANDS:
        parts.append(f'<rect class="fg-r" x="{x}" y="{y}" width="{w}" height="{h}"/>'
                     f'<text x="{x + w + 24 if right else x - 26}" y="{y + h / 2 + 5}">{name}</text>')
    # The mitral axon joins the tract without an arrowhead of its own.
    parts += [f'<path class="fg-pe{" fg-n" if d.endswith("V262") else ""}" d="{d}"/>' for d in EXCITE]
    parts += [f'<path class="fg-pi" d="{d}"/>' for d in INHIBIT] + [box(*b) for b in BOXES]
    parts.append('<text x="555" y="120">LOT</text><path class="fg-pe" d="M0 560H42"/><text class="fg-l" x="54" y="565">excites</text>'
                 '<path class="fg-pi" d="M140 560H182"/><text class="fg-l" x="194" y="565">inhibits</text>')
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="-56 0 1172 576" font-family="system-ui,-apple-system,'Segoe UI',sans-serif" font-size="15">
<style>
.fg-r{{fill:#f3f4f5;stroke:#d9dbdd}}.fg-e,.fg-i{{fill:#fff;stroke-width:1.6}}.fg-e{{stroke:#0b7660}}.fg-i{{stroke:#b03367}}
.fg-pe,.fg-pi{{fill:none;stroke-width:2}}.fg-pe{{stroke:#0b7660;marker-end:url(#fg-a)}}.fg-pi{{stroke:#b03367;marker-end:url(#fg-b)}}.fg-n{{marker-end:none}}
.fg-ma{{fill:#0b7660}}.fg-mb{{stroke:#b03367;stroke-width:2.4}}text{{fill:#1b1c1d;text-anchor:middle}}.fg-h{{font-weight:600;font-size:16px}}.fg-h,.fg-l{{text-anchor:start}}
@media(prefers-color-scheme:dark){{.fg-r{{fill:#232527;stroke:#383b3e}}.fg-e,.fg-i{{fill:#191a1b}}.fg-e,.fg-pe{{stroke:#62d9bc}}.fg-i,.fg-pi,.fg-mb{{stroke:#f39abb}}.fg-ma{{fill:#62d9bc}}text{{fill:#e6e6e4}}}}
</style>
<defs><marker id="fg-a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path class="fg-ma" d="M0 0L10 5L0 10z"/></marker>
<marker id="fg-b" viewBox="0 0 4 14" refX="2" refY="7" markerWidth="4" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto"><path class="fg-mb" d="M2 0V14"/></marker></defs>
{chr(10).join(parts)}
</svg>
""")


if __name__ == "__main__":
    main()
