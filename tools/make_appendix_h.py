"""Generate Appendix H, "The Campaign Record", from the observation-theory-campaigns repository.

    python tools/make_appendix_h.py [--campaigns ../observation-theory-campaigns]

The appendix is a transcription, not a summary. It copies, without rewording:
  - the track tables of the campaign's README.md (one row per track: question and status),
  - the README's status ledger (one row per experiment: class and evidence),
  - the seal ledger experiments/SEALS.md (registration, file, sealing commit, date; hashes omitted),
and it joins each sealed freshness registration with the verdict in its graded JSON file and
with the chapters of this book that cite it. Class labels are the campaign's own.

Only pictographic track icons are removed (the README says the letter codes always accompany
them), repository-relative links are made absolute, and dollar signs are escaped so the book's
math renderer leaves them alone. Rerun after the campaign repository changes, then run
`python tools/make_figures.py figs_apph` to put Figure H.1 back; the appendix records the commit
it was generated from.
"""

import argparse
import collections
import glob
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "chapters", "appendix_h_campaign_record.md")
URL = "https://github.com/ahb-sjsu/observation-theory-campaigns"

# Pictographic icons and their joiners. Check marks, crosses and the scales sign carry meaning in
# the status ledger and are kept.
ICON = re.compile("[\U0001F000-\U0001FAFF☀-⛿✀-✄⭐️‍]")
KEEP = {"⚖"}  # scales: "sealed verdict" rows


def clean(s: str) -> str:
    s = "".join(ch for ch in s if ch in KEEP or not ICON.fullmatch(ch))
    s = re.sub(r"\]\((?!https?:)([^)]+)\)", lambda m: f"]({URL}/blob/master/{m.group(1)})", s)
    s = s.replace("$", "\\$")
    return re.sub(r"  +", " ", s).replace("| **", "| **").strip()


def table_after(lines, start):
    """The first markdown table at or after line index `start`: (header cells, rows of cells)."""
    i = start
    while not lines[i].startswith("|"):
        i += 1
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append(lines[i])
        i += 1
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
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
    for k in range(t0, t1):
        if readme[k].startswith("### "):
            head, rows = table_after(readme, k)
            groups.append((clean(readme[k][4:]), head, rows))
    n_tracks = sum(len(g[2]) for g in groups)

    # ---- status ledger
    s0, s1 = section(readme, "## Status ledger")
    head, rows = table_after(readme, s0)
    assert head[:3] == ["Experiment", "Class", "Evidence"], head
    classes = collections.Counter()
    sealed_verdicts = 0
    for r in rows:
        tags = re.findall(r"`\[([a-z\- ]+)\]`", r[1])
        if tags:
            classes[tags[0]] += 1
        elif "sealed verdict" in r[1]:
            sealed_verdicts += 1
            classes["sealed verdict, no class label"] += 1
        else:
            classes["no class label (status in words)"] += 1

    # ---- seals
    seal_rows = []
    for line in seals:
        if line.startswith("| ") and not line.startswith("| Registration ID") and not line.startswith("|---"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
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
      "the campaign's own, copied without rewording. Only the pictographic track icons are removed.*")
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
    for title, head, grows in groups:
        w(f"### {title}")
        w("")
        L.extend(md_table([clean(h) for h in head], [[clean(c) for c in r] for r in grows]))
        w("")
    w("## H.3 The status ledger, one row per experiment")
    w("")
    w("Copied from the campaign README's section of the same name. A seal or registration identifier in a row "
      "means the row is governed by a document in the seal ledger (H.5).")
    w("")
    L.extend(md_table(["Experiment", "Class", "Evidence"], [[clean(c) for c in r[:3]] for r in rows]))
    w("")
    w("## H.4 The sealed freshness registrations and their verdicts")
    w("")
    w("These are the registrations Part VIII rests on (Chapters 19 to 23). The verdict and seal date are read from "
      "each graded file. The last column lists the chapters of this book whose text names the registration.")
    w("")
    frows = []
    for name in sorted(graded, key=lambda n: (graded[n][1], n)):
        v, sealed, path = graded[name]
        frows.append([name, sealed, f"**{v}**", f"[`{path}`]({URL}/blob/master/{path})", cited_in(name, chapters)])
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
      "what the programme has lost, read the `[refuted]` rows and the sealed verdicts in H.3. To regenerate the "
      "appendix after the campaign changes, run `python tools/make_appendix_h.py` and compare the diff.")
    w("")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print("tracks", n_tracks, "| experiment rows", len(rows), "| seals", len(seal_rows), "| graded", len(graded),
          "| classes", dict(classes), "| verdicts", dict(vc))
    print("wrote", OUT, sum(len(x.split()) for x in L), "words")


if __name__ == "__main__":
    main()
