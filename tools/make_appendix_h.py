"""Generate Appendix H, "The Campaign Record", from the observation-theory-campaigns repository.

    python tools/make_appendix_h.py [--campaigns ../observation-theory-campaigns]

The appendix is a transcription, not a summary. It copies, without rewording:
  - the track tables of the campaign's README.md (one row per track: question and status),
  - the README's status ledger (one row per experiment: class and evidence),
  - the seal ledger experiments/SEALS.md (registration, file, sealing commit, date; hashes omitted),
and it joins each sealed freshness registration with the verdict in its graded JSON file and
with the chapters of this book that cite it. Class labels are the campaign's own.

The track icons are kept as the README prints them, repository-relative links are made absolute,
and dollar signs are escaped so the book's math renderer leaves them alone. The tracks and the status ledger are laid out as cards, one per
track and one per experiment, with the ledger grouped by track. A card's colour is the class
label in its row, in the palette of the book's figures (CLASS_COLOUR, which Figure H.1 also
uses); the colour is presentation only and adds nothing to the row. Rerun after the campaign
repository changes, then run `python tools/make_figures.py figs_apph` to put Figure H.1 back;
the appendix records the commit it was generated from.
"""

import argparse
import collections
import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgfig import BORDER, INK2, INK3, SERIES, SURFACE  # noqa: E402  the palette of the book's figures

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "chapters", "appendix_h_campaign_record.md")
URL = "https://github.com/ahb-sjsu/observation-theory-campaigns"

# The first character of a track icon (the README marks every track with one, e.g. 🎲 GD).
ICON = re.compile("[\U0001F000-\U0001FAFF☀-⛿✀-✄⭐]")

# The colour of each class label. Figure H.1 (tools/figs_apph.py) imports these, so the bars of
# the figure and the cards of the ledger cannot drift apart.
CLASS_COLOUR = {"demonstrated-in-model": SERIES[0], "refuted": SERIES[3], "proved": SERIES[4],
                "replicated": SERIES[4], "predicted": SERIES[2], "exploratory": SERIES[5]}
OTHER_COLOUR = INK3  # a sealed verdict without a label, or a status in words
VERDICT_COLOUR = {"PASS": SERIES[0], "FAIL": SERIES[3]}

# A class label as the README writes it: in backticks, or (one row) with escaped brackets.
LABEL = re.compile(r"`\[([a-z\- ]+)\]`|\\\[([a-z\- ]+)\]\\")


def clean(s: str) -> str:
    s = re.sub(r"\]\((?!https?:)([^)]+)\)", lambda m: f"]({URL}/blob/master/{m.group(1)})", s)
    s = s.replace("$", "\\$")
    return re.sub(r"  +", " ", s).replace("| **", "| **").strip()


def split_row(line: str) -> list:
    """The cells of a markdown table row. An escaped pipe (\\|) stays inside its cell."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def table_after(lines, start):
    """The first markdown table at or after line index `start`: (header cells, rows of cells)."""
    i = start
    while not lines[i].startswith("|"):
        i += 1
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append(lines[i])
        i += 1
    cells = [split_row(r) for r in rows]
    return cells[0], [c for c in cells[2:]]


def section(lines, title):
    i = next(k for k, line in enumerate(lines) if line.startswith(title))
    j = next((k for k in range(i + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
    return i, j


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def cited_in(reg_id: str, chapters: dict) -> str:
    pat = re.compile(re.escape(reg_id) + r"(?![\w-])")
    hits = [name for name, text in chapters.items() if pat.search(text)]
    return ", ".join(hits) if hits else "not cited"


# ---- presentation: badges and cards (inline HTML and attr_list, both kept by the book's build)

def rgba(colour: str, alpha: float) -> str:
    r, g, b = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
    return f"rgba({r},{g},{b},{alpha})"


def badge(text: str, colour: str, small: bool = False) -> str:
    size = ".72em" if small else ".8em"
    return (f'<span style="background:{colour};color:{SURFACE};border-radius:999px;padding:.08em .6em;'
            f'font-family:Inter,sans-serif;font-weight:600;font-size:{size};white-space:nowrap">{text}</span>')


def card(lines: list, colour: str, tint: float = 0.07) -> list:
    """One paragraph, its lines joined by line breaks, with a coloured rule down its left side."""
    style = (f"border-left:4px solid {colour};background:{rgba(colour, tint)};padding:.6em 1em;"
             "margin:.7em 0;border-radius:0 6px 6px 0")
    return ["<br>\n".join(lines), f'{{: style="{style}" }}', ""]


def label_of(class_cell: str) -> str:
    """The row's class for counting and colour: its first label, else one of two unlabelled kinds."""
    m = LABEL.search(class_cell)
    if m:
        return m.group(1) or m.group(2)
    if "sealed verdict" in class_cell:
        return "sealed verdict, no class label"
    return "no class label (status in words)"


def colour_of(label: str) -> str:
    return CLASS_COLOUR.get(label, OTHER_COLOUR)


def badged(class_cell: str) -> str:
    """The Class cell with each label drawn as a badge in its colour; the words are unchanged."""
    def one(m):
        name = m.group(1) or m.group(2)
        return badge(f"[{name}]", colour_of(name))
    return LABEL.sub(one, class_cell)


def count_badges(counter: collections.Counter) -> str:
    parts = []
    for name, n in sorted(counter.items(), key=lambda kv: -kv[1]):
        text = f"[{name}] {n}" if name in CLASS_COLOUR else f"{name}: {n}"
        parts.append(badge(text, colour_of(name), small=True))
    return " ".join(parts)


def split_icon(cell: str) -> tuple:
    """(icon, rest) for a README cell that starts with a track icon, else ("", cell)."""
    head, _, rest = cell.strip().partition(" ")
    return (head, rest.strip()) if ICON.match(head) else ("", cell.strip())


def icon_key(cell: str) -> str:
    """The track icon of a raw README cell, without variation selectors, for matching."""
    return split_icon(cell)[0].replace("️", "")


def anchor(code: str) -> str:
    return "ledger-" + re.sub(r"[^a-z0-9]+", "-", code.lower()).strip("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--campaigns", default=os.path.join(os.path.dirname(ROOT), "observation-theory-campaigns"))
    a = ap.parse_args()
    C = a.campaigns
    commit = subprocess.run(["git", "-C", C, "log", "-1", "--format=%h %ad", "--date=short"],
                            capture_output=True, text=True, check=True).stdout.split()
    readme = open(os.path.join(C, "README.md"), encoding="utf-8").read().split("\n")
    seals = open(os.path.join(C, "experiments", "SEALS.md"), encoding="utf-8").read().split("\n")

    chapters = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "chapters", "ch*.md"))):
        m = re.match(r"ch(\d+)_", os.path.basename(p))
        if m and int(m.group(1)) > 0:
            chapters[f"Ch. {int(m.group(1))}"] = open(p, encoding="utf-8").read()

    # ---- tracks
    t0, t1 = section(readme, "## The thirty tracks")
    groups = []
    track_of_icon = {}  # icon -> track code
    track_icon = {}     # track code -> icon as the README prints it
    track_order = []    # track codes in the order of the track tables
    for k in range(t0, t1):
        if readme[k].startswith("### "):
            head, rows = table_after(readme, k)
            groups.append((clean(readme[k][4:]), head, rows))
            for r in rows:
                icon, code = split_icon(r[0])
                track_order.append(code)
                track_icon[code] = icon
                if icon:
                    track_of_icon[icon_key(r[0])] = code
    n_tracks = sum(len(g[2]) for g in groups)
    track_name = {split_icon(r[0])[1]: clean(r[1]) for _, _, rows in groups for r in rows}

    def label(code):  # a track's icon and letter code, as the README writes them
        return f"{track_icon.get(code, '')} {code}".strip()

    # ---- status ledger
    s0, s1 = section(readme, "## Status ledger")
    head, rows = table_after(readme, s0)
    assert head[:3] == ["Experiment", "Class", "Evidence"], head
    classes = collections.Counter()
    ledger = collections.OrderedDict()  # track code -> rows
    for r in rows:
        classes[label_of(r[1])] += 1
        code = track_of_icon.get(icon_key(r[0]))
        if code is None:
            m = re.search(r"\*\*([A-Z]+)", r[0])
            code = m.group(1) if m else "other"
            track_icon.setdefault(code, split_icon(r[0])[0])
        ledger.setdefault(code, []).append(r)
    ledger_order = [c for c in track_order if c in ledger] + [c for c in ledger if c not in track_order]
    track_classes = {c: collections.Counter(label_of(r[1]) for r in ledger[c]) for c in ledger}

    # ---- seals
    seal_rows = []
    for line in seals:
        if line.startswith("| ") and not line.startswith("| Registration ID") and not line.startswith("|---"):
            c = split_row(line)
            seal_rows.append((c[0], c[1], c[2], c[4]))  # id, file, commit, date (hash omitted)
    graded = {}
    for p in glob.glob(os.path.join(C, "analysis", "*", "*-graded.json")):
        d = json.load(open(p, encoding="utf-8"))
        name = os.path.basename(p)[: -len("-graded.json")]
        if "verdict" in d:
            graded[name] = (d["verdict"], d.get("sealed", ""), os.path.relpath(p, C).replace("\\", "/"))

    L = []
    w = L.append
    w("# Appendix H — The Campaign Record")
    w("")
    w(f"*Generated by `tools/make_appendix_h.py` from the public repository "
      f"[`observation-theory-campaigns`]({URL}) at commit `{commit[0]}` of {commit[1]}. It is a transcription: the rows below are "
      "the campaign's own, copied without rewording and with the campaign's track icons. They are laid out as cards "
      "coloured by their class label.*")
    w("")
    w("The chapters of this book cite the campaign's results where an argument needs them, a few at a time. This "
      "appendix lists the whole record in one place: every track, every experiment with the class its own "
      "repository gives it, and every sealed registration. It adds no claim and changes no class. Where a chapter "
      "of this book and a row below differ, the row is the campaign's statement and the chapter says what this "
      "book makes of it.")
    w("")
    w("Three cautions for a reader who starts here.")
    w("")
    w("- **The class labels are the campaign's, not this book's ledger.** The campaign defines them in its README: "
      "`[proved]` mathematics, `[replicated]` published benchmarks, `[demonstrated-in-model]` sealed bars passed, "
      "`[exploratory]` unsealed work, `[refuted]` a sealed claim failed. `[demonstrated-in-model]` is a statement "
      "about a model or a simulator and is not the `[demonstrated]` of this book's protocol. None of these rows "
      "is a row of `claims/LEDGER.md`.")
    w("- **Most tracks study physics-shaped models of restricted observation.** The campaign's README states that "
      "no result in the repository is evidence that physical spacetime is a projection.")
    w("- **Failures are rows like any other.** A refuted, void, vacuous or unevaluable verdict is printed as the "
      "campaign prints it.")
    w("")
    w("## H.1 The record in numbers")
    w("")
    w(f"The campaign has {n_tracks} tracks in {len(groups)} groups and {len(rows)} experiment rows in its status "
      f"ledger. Its seal ledger has {len(seal_rows)} entries, and {len(graded)} freshness registrations have a "
      "graded file with a verdict. By the label in the Class column, the experiment rows divide as follows.")
    w("")
    order = sorted(classes.items(), key=lambda kv: -kv[1])
    L.extend(md_table(["Label in the Class column", "Rows"], [[f"`[{k}]`" if " " not in k else k, str(v)] for k, v in order]))
    w("")
    vc = collections.Counter(v[0] for v in graded.values())
    w("The graded freshness registrations divide as " + ", ".join(f"{v} {k}" for k, v in sorted(vc.items())) + ".")
    w("")
    w("## H.2 The tracks")
    w("")
    w("One card per track: its letter code and short name, the experiments it has in the status ledger counted "
      "by class label (the link goes to them in H.3), the question it asks in one line, and its status in the "
      "campaign's words.")
    w("")
    for title, head, grows in groups:
        w(f"### {title}")
        w("")
        for r in grows:
            code = split_icon(r[0])[1]
            if code in ledger:
                n = len(ledger[code])
                ref = f"[{n} {'row' if n == 1 else 'rows'} in the ledger](#{anchor(code)}) {count_badges(track_classes[code])}"
            else:
                ref = f'<span style="color:{INK3}">no rows in the status ledger</span>'
            L.extend(card([f"{track_icon[code]} **{code}** {clean(r[1])} · {ref}".strip(),
                           f'<span style="color:{INK2};font-style:italic">{clean(r[2])}</span>',
                           clean(r[3])], BORDER, tint=0.25))
    w("## H.3 The status ledger, one row per experiment")
    w("")
    w("Copied from the campaign README's section of the same name. A seal or registration identifier in a row "
      "means the row is governed by a document in the seal ledger (H.5).")
    w("")
    legend = " ".join(badge(f"[{k}]", v) for k, v in CLASS_COLOUR.items() if k != "replicated")
    w("Each experiment is a card, and the cards are grouped by track in the order of H.2. The colour of a card's "
      "left edge and of its badge is the class label in its row, in the colours of Figure H.1: " + legend + ", with "
      f"`[replicated]` sharing the colour of `[proved]`. A {badge('grey', OTHER_COLOUR)} edge marks a sealed verdict "
      "without a label or a status written in words. The ✅, ✖, ❌ and ⚖ marks are the campaign's own.")
    w("")
    w("Tracks: " + " · ".join(f"[{label(c)}](#{anchor(c)})" for c in ledger_order))
    w("")
    for code in ledger_order:
        name = track_name.get(code, "not one of the tracks in H.2")
        w(f"### {label(code)}, {name} {{: #{anchor(code)} }}")
        w("")
        n = len(ledger[code])
        w(f"{n} {'row' if n == 1 else 'rows'}: {count_badges(track_classes[code])}")
        w("")
        for r in ledger[code]:
            L.extend(card([clean(r[0]), badged(clean(r[1])), clean(r[2])], colour_of(label_of(r[1]))))
    w("## H.4 The sealed freshness registrations and their verdicts")
    w("")
    w("These are the registrations Part VIII rests on (Chapters 19 to 23). The verdict and seal date are read from "
      "each graded file. The last column lists the chapters of this book whose text names the registration.")
    w("")
    frows = []
    for name in sorted(graded, key=lambda n: (graded[n][1], n)):
        v, sealed, path = graded[name]
        frows.append([name, sealed, badge(v, VERDICT_COLOUR.get(v, OTHER_COLOUR)),
                      f"[`{path}`]({URL}/blob/master/{path})", cited_in(name, chapters)])
    L.extend(md_table(["Registration", "Sealed", "Verdict", "Graded file", "Cited in"], frows))
    w("")
    w("A PASS is a pass of the registration's own bars on its own substrate, which the graded file names. "
      "Chapter 22 says which substrates are real systems, laboratories and simulators, and reports the one cell "
      "whose pass was later corrected in scope.")
    w("")
    w("## H.5 The seal ledger")
    w("")
    w("Every sealed document of the campaign, in the order sealed. The campaign's file also records the SHA-256 "
      f"of each sealed file, omitted here: see [`experiments/SEALS.md`]({URL}/blob/master/experiments/SEALS.md). "
      "A commit prefixed `ng:` is in the sibling repository where the cell was first sealed.")
    w("")
    L.extend(md_table(["Registration", "File", "Sealing commit", "Date", "Cited in"],
                      [[clean(i), f"`{f}`", f"`{c}`", d, cited_in(re.split(r"[ (]", i)[0], chapters)]
                       for i, f, c, d in seal_rows]))
    w("")
    w("## H.6 How to use this appendix")
    w("")
    w("To check a number in Chapters 19 to 23 or 29, find its registration in H.4 or H.5, open the graded or "
      "result file in the campaign repository, and read the field the chapter's Sources section names. To see "
      "what the programme has lost, read the `[refuted]` cards and the sealed verdicts in H.3. To regenerate the "
      "appendix after the campaign changes, run `python tools/make_appendix_h.py` and compare the diff.")
    w("")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print("tracks", n_tracks, "| experiment rows", len(rows), "| seals", len(seal_rows), "| graded", len(graded),
          "| classes", dict(classes), "| verdicts", dict(vc))
    print("ledger groups", [(c, len(ledger[c])) for c in ledger_order])
    print("wrote", OUT, sum(len(x.split()) for x in L), "words")


if __name__ == "__main__":
    main()
