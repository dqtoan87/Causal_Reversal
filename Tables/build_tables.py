#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild every computed table of the paper and the supplement, and the numbers of the main text, from Result/.

Needs Python and NumPy only: no data, no training. It also runs the assertions that tie the statements of the text to the
stored results, so a changed result stops the build. Six supplementary tables hold text only (notation, settings, file
lists and similar) and are not computed; table_index.json lists them with generator null.

Run from anywhere:   python3 Tables/build_tables.py            writes the three output files next to this script
                     python3 Tables/build_tables.py --check    rebuilds them in memory and compares them with the stored files
Outputs: main_tables.md (Tables 1 and 2), supplementary_tables.md (computed Tables S), main_text_numbers.json."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paper_numbers as PN  # noqa: E402
import supplementary_tables as ST  # noqa: E402

MAIN = [("1", "primary", "Learned contrasts and sign separation for the six primary comparisons."),
        ("2", "psi_est", "Plug-in tipping floors of the estimated lower endpoint for color variegation, under three estimates of *q*.")]


def build():
    PN.check_claims()
    with open(os.path.join(HERE, "table_index.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    index = meta["tables"]
    num = {e["key"]: e["number"] for e in index}
    ref = lambda x: re.sub(r"\{\{T:(\w+)\}\}", lambda m: num[m.group(1)], x)
    main = "\n\n".join(f"**TABLE {n}. {cap}**\n\n{ref(PN.TABLE[key]())}" for n, key, cap in MAIN) + "\n"
    computed = [e for e in index if e["generator"]]
    supp = "\n\n".join(f"**TABLE {e['number']}. {ref(e['caption'])}**\n\n{ref(ST.TABLES[e['generator']]())}" for e in computed) + "\n"
    statements = [ref(f()) for f in map(ST.NUMS.get, meta["statements"])]                   # each one asserts its own numbers
    assert "{{" not in main + supp + "".join(statements)
    text = json.dumps(PN.values(), ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    print(f"{len(MAIN)} main tables, {len(computed)} of {len(index)} supplementary tables, {len(PN.values())} numbers of the main text, "
          f"{len(statements)} result statements of the supplement")
    return {"main_tables.md": main, "supplementary_tables.md": supp, "main_text_numbers.json": text}


def main():
    out, bad = build(), []
    for name, text in out.items():
        path = os.path.join(HERE, name)
        if "--check" in sys.argv[1:]:
            with open(path, encoding="utf-8") as fh:
                bad += [name] if fh.read() != text else []
        else:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
    if "--check" in sys.argv[1:]:
        print("differs from the stored files: " + ", ".join(bad) if bad else "identical to the stored files")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
