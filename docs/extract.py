#!/usr/bin/env python3
"""Extract the result inventory of part_i/main.tex.

Reads the manuscript and its .aux and writes docs/results.json (consumed by the
interactive figures) and docs/results.md (the navigable inventory).  Nothing here is
hand-maintained: numbers come from the .aux, statements and provenance from the .tex,
and the dependency graph from the \\ref edges of each statement and its proof.

    python3 docs/extract.py            # from the repository root
    python3 docs/extract.py --check    # exit 1 if the committed output is stale, or if a
                                       # page of docs/ would not survive Liquid (see below)

It also keeps the page numbers printed on the figure pages (docs/interactive/*.html, the
<span data-page="label"> elements) equal to those of the .aux.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEX, AUX = ROOT / "part_i" / "main.tex", ROOT / "part_i" / "main.aux"
OUT_JSON, OUT_MD = ROOT / "docs" / "results.json", ROOT / "docs" / "results.md"
OUT_JS = ROOT / "docs" / "results.js"

KINDS = {"theorem": "Theorem", "proposition": "Proposition", "lemma": "Lemma",
         "corollary": "Corollary", "hypothesis": "Hypothesis", "definition": "Definition",
         "remark": "Remark", "srcfact": "Source Fact", "assumption": "Assumption"}
# A8 is the GJS package; its item (vi) is U_GJS (a named hypothesis of Theorem 12.2 until
# 30 October 2026, read off the printed GJS Theorem 1.1.11 from 31 October, retired on
# 7 November 2026, when Appendix D replaced it; no proof cites eq:UGJS since then).
GJS_LABEL, UGJS_EQ = "A:gjs", "eq:UGJS"
# GitHub Pages passes every page through Liquid before Markdown, fenced code blocks
# included, and reads two opening braces as the start of an output tag.  A statement may
# contain them (Assumption A1 does since 7 November 2026; the site then failed to build on
# every push until 11 November: "Variable '{{:}' was not properly terminated").  The
# generated body is therefore one raw block.  The tags sit in HTML comments, so that
# GitHub's own view of results.md does not print them.
RAW_OPEN, RAW_CLOSE = "<!-- {% raw %} -->", "<!-- {% endraw %} -->"


def balanced(text, i, open_ch, close_ch):
    """Return (content, index after the closing delimiter) for text[i] == open_ch."""
    depth, j = 0, i
    while j < len(text):
        if text[j] == open_ch:
            depth += 1
        elif text[j] == close_ch:
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced delimiter at %d" % i)


def load_numbers():
    nums = {}
    if not AUX.exists():
        sys.exit("part_i/main.aux is missing: build the manuscript first "
                 "(cd part_i && pdflatex main.tex), then re-run.")
    for lab, num, page in re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{(\d+)\}", AUX.read_text()):
        nums[lab] = {"number": num, "page": int(page)}
    return nums


def load_macros(tex):
    """KaTeX macro map, read from the manuscript's own preamble."""
    macros = {}
    for name, body in re.findall(r"\\newcommand\{\\(\w+)\}\{([^\n]*?)\}\s*$", tex, re.M):
        macros["\\" + name] = body
    for name, nargs, body in re.findall(r"\\newcommand\{\\(\w+)\}\[(\d)\]\{(.*?)\}\s*$", tex, re.M):
        macros["\\" + name] = body
    for name, op in re.findall(r"\\DeclareMathOperator\{\\(\w+)\}\{([^}]*)\}", tex):
        macros["\\" + name] = r"\operatorname{%s}" % op
    return macros


def sections(tex):
    out = []
    for m in re.finditer(r"\\(sub)?section\*?\{", tex):
        title, after = balanced(tex, m.end() - 1, "{", "}")
        lab = re.match(r"\s*\\label\{([^}]*)\}", tex[after:])
        out.append({"pos": m.start(), "level": 2 if m.group(1) else 1,
                    "title": title, "label": lab.group(1) if lab else None})
    return out


def section_of(secs, pos):
    cur = None
    for s in secs:
        if s["pos"] > pos:
            break
        if s["level"] == 1:
            cur = s
    return cur


def refs_in(s):
    out = []
    for m in re.finditer(r"\\(?:eq)?ref\{([^}]*)\}", s):
        out.extend(x.strip() for x in m.group(1).split(","))
    return out


def extract():
    tex = TEX.read_text()
    nums, macros, secs = load_numbers(), load_macros(tex), sections(tex)
    results, pat = [], re.compile(r"\\begin\{(%s)\}" % "|".join(KINDS))
    for m in pat.finditer(tex):
        kind, i = m.group(1), m.end()
        title = None
        if i < len(tex) and tex[i] == "[":
            title, i = balanced(tex, i, "[", "]")
        lab = re.match(r"\s*\\label\{([^}]*)\}", tex[i:])
        if not lab:
            continue                      # unnumbered (srcfactstar) or inline use
        label = lab.group(1)
        end = tex.index(r"\end{%s}" % kind, i)
        body = tex[i + lab.end():end]
        # provenance: % src: lines just above the environment, and inside it
        above = tex[max(0, m.start() - 400):m.start()].splitlines()[-4:]
        src = [l.strip()[2:].strip() for l in above + body.splitlines()
               if l.strip().startswith("% src:")]
        # the proof that follows, if any
        tail = tex[end:end + 6000]
        pm = re.match(r"\\end\{%s\}\s*(%%[^\n]*\n\s*)*\\begin\{proof\}" % kind, tail)
        proof = ""
        if pm:
            pstart = end + pm.end()
            proof = tex[pstart:tex.index(r"\end{proof}", pstart)]
        sec = section_of(secs, m.start())
        statement = "\n".join(l for l in body.splitlines() if not l.strip().startswith("%")).strip()
        results.append({
            "_span": (m.start(), end),
            "label": label, "kind": KINDS[kind], "title": title,
            "number": nums.get(label, {}).get("number"), "page": nums.get(label, {}).get("page"),
            "section": {"title": sec["title"], "number": nums.get(sec["label"], {}).get("number"),
                        "label": sec["label"]} if sec else None,
            "statement": statement, "provenance": sorted(set(src)),
            "uses": sorted({r for r in refs_in(body) if r != label}),
            "proof_uses": sorted({r for r in refs_in(proof) if r != label}),
            "has_proof": bool(proof),
        })

    # a statement printed inside an assumption (the Source Facts 2.2-2.4 inside A8) is an
    # item of that assumption: give it the edge its text does not spell out
    for r in results:
        for q in results:
            if q["kind"] == "Assumption" and q["_span"][0] < r["_span"][0] < q["_span"][1]:
                r["uses"] = sorted(set(r["uses"]) | {q["label"]})
    for r in results:
        del r["_span"]

    # transitive dependence on the GJS package and on U_GJS itself
    by_label = {r["label"]: r for r in results}
    def closure(label, seen=None):
        """Labels reachable from `label`.  Assumptions are leaves: they are hypotheses,
        not derived statements, so the chain stops at A1-A8 instead of running on into
        whatever their own text happens to reference."""
        seen = seen or set()
        r = by_label.get(label)
        if not r or (r["kind"] == "Assumption" and seen):
            return seen
        for e in set(r["uses"]) | set(r["proof_uses"]):
            if e not in seen:
                seen.add(e)
                closure(e, seen)
        return seen
    for r in results:
        dep = closure(r["label"])
        r["imports_A8"] = GJS_LABEL in dep or r["label"] == GJS_LABEL
        r["cites_UGJS"] = UGJS_EQ in dep
    return {"generated_from": {"tex": "part_i/main.tex", "aux": "part_i/main.aux"},
            "note": "Generated by docs/extract.py. Do not edit by hand.",
            "macros": macros, "results": results}


def markdown(data):
    rs = [r for r in data["results"] if r["number"]]
    order = {}
    for r in rs:
        s = r["section"]
        key = (s["number"] or "", s["title"] if s else "")
        order.setdefault(key, []).append(r)
    L = ["---", "title: Results", "---", "",
         RAW_OPEN, "",
         "# Result inventory", "",
         "Numbered results and assumptions of `part_i/main.tex`, in manuscript order.",
         "Appendix D also has a separately numbered series of auxiliary results (N).",
         "`docs/extract.py` generates this inventory from the source and its `.aux`.", "",
         "`imports A8` marks statements whose references reach the Glimm–Jaffe–Spencer",
         "assumptions. The main proof uses parallel clustering to obtain a common energy",
         "gap. Comparing spatial cutoffs gives the uniform sharp-time interaction moment.",
         "A compact-time filter bounds the local state error at the gap exponent.",
         "For general spacetime cutoffs, Theorem D.4 gives its explicit constant using",
         "transverse sharp-time clustering. Theorems D.5 and D.7 give other moment bounds",
         "by time smoothing and by clearing and restoring the interaction in a disk.",
         "`cites U_GJS` counts references to the retired moment inequality, including",
         "historical mentions. The revised main proof derives its moment bound.",
         "The [status page](status.md) describes the source assumptions.", "",
         "| # | kind | statement | section | p. | imports A8 | cites U_GJS |",
         "|---|---|---|---|---|---|---|"]
    for r in rs:
        s = r["section"]
        L.append("| `%s` | %s | %s | %s %s | %d | %s | %s |" % (
            r["number"], r["kind"], (r["title"] or "").replace("|", "\\|"),
            (s["number"] or "") if s else "", (s["title"] if s else "").replace("|", "\\|"),
            r["page"], "yes" if r["imports_A8"] else "-", "yes" if r["cites_UGJS"] else "-"))
    L += ["", "## Statements", ""]
    for (_, stitle), group in sorted(order.items()):
        L.append("### %s" % stitle)
        for r in group:
            L += ["", "#### %s %s%s" % (r["kind"], r["number"],
                                        " (%s)" % r["title"] if r["title"] else ""),
                  "", "`%s` &middot; page %d%s%s" % (
                      r["label"], r["page"],
                      " &middot; imports A8" if r["imports_A8"] else "",
                      " &middot; proof in the manuscript" if r["has_proof"] else ""), ""]
            L += ["```latex", r["statement"], "```", ""]
            if r["provenance"]:
                L.append("Provenance: " + "; ".join("`%s`" % p for p in r["provenance"]) + "")
            dep = [d for d in r["uses"] + r["proof_uses"] if d in {x["label"] for x in rs}]
            if dep:
                L.append("Uses: " + ", ".join("`%s`" % d for d in sorted(set(dep))))
    body = "\n".join(L) + "\n"
    if "endraw" in body:
        sys.exit("a statement contains the word 'endraw': the raw block of results.md would end early")
    return body + "\n" + RAW_CLOSE + "\n"


def site_excludes():
    """The entries of `exclude:` in docs/_config.yml, as paths relative to docs/."""
    out, on = [], False
    for line in (ROOT / "docs" / "_config.yml").read_text().splitlines():
        if re.match(r"exclude:\s*$", line):
            on = True
        elif on and re.match(r"\s+-\s+\S", line):
            out.append(re.sub(r"^\s+-\s+", "", line).strip().strip("\"'"))
        elif on and line.strip() and not line.lstrip().startswith("#"):
            on = False
    return out


def liquid_hazards():
    """Liquid delimiters outside a raw block, as 'file:line', and raw blocks left open, in
    the pages of docs/ that GitHub Pages renders: every Markdown file, and every HTML file
    with front matter (the others are copied through verbatim), except the paths excluded
    in docs/_config.yml.  One such delimiter can fail the whole site build, and nothing
    else in this repository runs Jekyll."""
    out, skip = [], site_excludes()
    for p in sorted((ROOT / "docs").rglob("*")):
        rel = p.relative_to(ROOT / "docs").as_posix()
        if not p.is_file() or p.suffix not in (".md", ".html"):
            continue
        if any(rel == e or rel.startswith(e.rstrip("/") + "/") for e in skip):
            continue
        text = p.read_text()
        if p.suffix == ".html" and not text.startswith("---"):
            continue
        raw = False
        for n, line in enumerate(text.splitlines(), 1):
            for m in re.finditer(r"\{%-?\s*(end)?raw\s*-?%\}|\{\{|\{%", line):
                if "raw" in m.group(0):
                    raw = not m.group(1)
                elif not raw:
                    out.append("%s:%d" % (p.relative_to(ROOT), n))
        if raw:
            out.append("%s: raw block not closed" % p.relative_to(ROOT))
    return out


PAGE_SPAN = re.compile(r'(<span data-page="([^"]+)">)[^<]*(</span>)')


def fill_pages(data):
    """The page numbers shown on the figure pages come from the .aux, not from the HTML:
    every <span data-page="label">...</span> under docs/interactive/ is filled with the page
    of that statement.  Returns {path: new text} for the files that change."""
    by, out = {r["label"]: r for r in data["results"]}, {}
    for p in sorted((ROOT / "docs" / "interactive").glob("*.html")):
        old = p.read_text()

        def sub(m):
            r = by.get(m.group(2))
            if not r or r["page"] is None:
                sys.exit("%s: data-page names an unknown label: %s" % (p.name, m.group(2)))
            return m.group(1) + str(r["page"]) + m.group(3)
        new = PAGE_SPAN.sub(sub, old)
        if new != old:
            out[p] = new
    return out


if __name__ == "__main__":
    data = extract()
    js, md = json.dumps(data, indent=1, ensure_ascii=False) + "\n", markdown(data)
    # The interactive graph imports this statically rather than fetching it, so there
    # is no loading state to race.  (It does NOT make the pages work from file://:
    # module scripts are blocked there by the origin rules, and the page renders an
    # empty frame.  Serve docs/ over http to try them locally.)
    mod = ("// Generated by docs/extract.py. Do not edit by hand.\n"
           "export const RESULTS = "
           + json.dumps([r for r in data["results"] if r["number"]],
                        separators=(",", ":"), ensure_ascii=False) + ";\n")
    if "--check" in sys.argv:
        stale = [p.name for p, new in ((OUT_JSON, js), (OUT_MD, md), (OUT_JS, mod))
                 if not p.exists() or p.read_text() != new]
        stale += ["interactive/" + p.name for p in fill_pages(data)]
        print("stale: " + ", ".join(stale) if stale else "up to date")
        hazards = liquid_hazards()
        if hazards:
            print("Liquid delimiters outside a raw block: " + ", ".join(hazards))
        sys.exit(1 if stale or hazards else 0)
    OUT_JSON.write_text(js); OUT_MD.write_text(md); OUT_JS.write_text(mod)
    for p, new in fill_pages(data).items():
        p.write_text(new)
        print("page numbers updated in docs/interactive/" + p.name)
    hazards = liquid_hazards()
    if hazards:
        sys.exit("Liquid delimiters outside a raw block: " + ", ".join(hazards))
    n = len(data["results"])
    print("%d statements -> docs/results.json, docs/results.md (%d import A8, %d cite U_GJS)"
          % (n, sum(r["imports_A8"] for r in data["results"]),
             sum(r["cites_UGJS"] for r in data["results"])))
