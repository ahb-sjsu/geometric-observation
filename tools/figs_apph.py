"""Figure for Appendix H (the campaign record). The counts are read from the appendix text itself."""

import os
import re

from figkit import INK, INK2, INK3, ROOT, SERIES, Axes, Canvas, reg

CHAPTER = "chapters/appendix_h_campaign_record.md"


def fig_H_1():
    text = open(os.path.join(ROOT, CHAPTER), encoding="utf-8").read()
    block = text[text.index("| Label in the Class column | Rows |"):text.index("The graded freshness registrations")]
    rows = [(a.strip().strip("`"), int(b)) for a, b in re.findall(r"^\| (.+?) \| (\d+) \|$", block, re.M)]
    total = sum(v for _, v in rows)
    assert total == int(re.search(r"and (\d+) experiment rows", text).group(1))
    p = reg(CHAPTER, "H.1",
            f"The {total} experiment rows of the campaign's status ledger, counted by the label in their Class "
            "column (the table above). The labels are the campaign's own. A row labelled [demonstrated-in-model] "
            "passed sealed bars in a model or simulator, and a row labelled [refuted] is a sealed claim that failed.",
            "## H.2 The tracks")
    c = Canvas(720, 60 + 34 * len(rows) + 50, "The campaign record by class: passes in models, with the failures counted")
    top = max(v for _, v in rows)
    ax = Axes(c, 270, 50, 380, 34 * len(rows), (0, top * 1.08), (0, len(rows)), (0, 20, 40, 60), (), "experiment rows")
    colour = {"[refuted]": SERIES[3], "[demonstrated-in-model]": SERIES[0], "[proved]": SERIES[4],
              "[replicated]": SERIES[4], "[predicted]": SERIES[2], "[exploratory]": SERIES[5]}
    for i, (name, v) in enumerate(rows):
        y = ax.y0 + 34 * i + 8
        c.text(ax.x0 - 10, y + 13, name, 11.5, "end", INK)
        c.hrect(ax.x0, y, ax.X(v) - ax.x0, 18, colour.get(name, INK3), title=f"{name}: {v}")
        c.text(ax.X(v) + 8, y + 13, str(v), 11.5, "start", INK2)
    c.save(p)
