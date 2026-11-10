r"""Convert paper/q1_parametric_algorithms.md to LaTeX.

Markdown subset used by the paper: ATX headings (#/##/###/####), display math
\[ ... \], inline math \( ... \), bold **, italic *, code spans, pipe tables,
ordered/unordered lists (with display math inside items).  Unicode is normalised
to ASCII LaTeX through placeholders so that escaping cannot damage it.
"""

import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "paper", "q1_parametric_algorithms.md")
BUILD = os.path.join(HERE, "out")
OUT = os.path.join(BUILD, "paper.tex")

TOKENS = {
    "\u2264": ("@LE@", r"$\le$"),
    "\u2294": ("@SQCAP@", r"$\sqcup$"),
    "\u00a7": ("@SECT@", r"\S"),
    "\u00e9": ("@EACUTE@", r"\'e"),
    "\u2013": ("@ENDASH@", "--"),
}
REV = {tok: tex for tok, tex in TOKENS.values()}

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=2.4cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,mathtools}
\usepackage{booktabs,longtable,array}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{microtype}
\usepackage[hidelinks]{hyperref}
\setlist{nosep,leftmargin=*}
\setlength{\parskip}{0.45em}
\setlength{\parindent}{0pt}
\emergencystretch=4em
\allowdisplaybreaks
"""


def normalise(text):
    for ch, (tok, _) in TOKENS.items():
        text = text.replace(ch, tok)
    return text


def restore(s):
    for tok, tex in REV.items():
        s = s.replace(tok, tex)
    return s


def inline(s):
    maths = []

    def keep(m):
        maths.append(m.group(1))
        return "@@M%d@@" % (len(maths) - 1)

    s = re.sub(r"\\\((.+?)\\\)", keep, s, flags=re.S)
    s = re.sub(r"(?<!\\)\$([^$]+)\$", lambda m: keep(_wrap(m)), s, flags=re.S)

    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}")]:
        s = s.replace(a, b)

    s = re.sub(r"`([^`]*)`", lambda m: r"\texttt{" + m.group(1).replace("\\_", "\\_\\allowbreak{}") + "}", s)
    s = re.sub(r"\*\*(.+?)\*\*", lambda m: r"\textbf{" + m.group(1) + "}", s, flags=re.S)
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", lambda m: r"\emph{" + m.group(1) + "}", s)

    for i, expr in enumerate(maths):
        s = s.replace("@@M%d@@" % i, "$" + expr.strip() + "$")
    return restore(s)


class _Wrap(object):
    def __init__(self, inner):
        self._inner = inner

    def group(self, n):
        return self._inner


def _wrap(m):
    return _Wrap(m.group(1).strip())


def is_table_row(line):
    return line.strip().startswith("|")


def table_cells(line):
    return [p.strip() for p in line.strip().strip("|").split("|")]


def is_sep_row(cells):
    return all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c != "")


def emit_table(rows):
    header, body = rows[0], rows[1:]
    n = len(header)
    width = 0.90 / n
    spec = "".join("p{%.3f\\textwidth}" % width for _ in range(n))
    out = [r"\begin{longtable}{" + spec + "}", r"\toprule"]
    out.append(" & ".join(inline(c) for c in header) + r" \\")
    out.append(r"\midrule")
    out.append(r"\endhead")
    for r in body:
        r = r + [""] * (n - len(r))
        out.append(" & ".join(inline(c) for c in r[:n]) + r" \\")
    out.append(r"\bottomrule")
    out.append(r"\end{longtable}")
    return "\n".join(out)


def read_math(lines, i):
    """lines[i] starts with \\[; return (content, next_index)."""
    block = []
    rest = lines[i].strip()[2:]
    while True:
        if rest.strip().endswith("\\]"):
            block.append(rest.strip()[:-2])
            i += 1
            break
        block.append(rest)
        i += 1
        rest = lines[i] if i < len(lines) else "\\]"
    return "\n".join(block).strip(), i


def emit_math(content):
    if "\\tag{" in content:
        return "\\begin{equation*}\n" + content + "\n\\end{equation*}"
    return "\\[\n" + content + "\n\\]"


def main():
    os.makedirs(BUILD, exist_ok=True)
    text = normalise(io.open(SRC, encoding="utf-8").read())
    lines = text.split("\n")

    title = subtitle = None
    body = []
    i = 0
    seen_section = False
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            level, head = len(m.group(1)), m.group(2).strip()
            if level == 1 and title is None:
                title = head
            elif level == 3 and not seen_section and subtitle is None:
                subtitle = head
            elif level == 2:
                seen_section = True
                body.append(r"\section*{%s}" % inline(head))
            elif level == 3:
                body.append(r"\subsection*{%s}" % inline(head))
            else:
                body.append(r"\subsubsection*{%s}" % inline(head))
            i += 1
            continue

        if stripped.startswith("\\["):
            content, i = read_math(lines, i)
            body.append(emit_math(content))
            continue

        if is_table_row(line):
            rows = []
            while i < len(lines) and is_table_row(lines[i]):
                cells = table_cells(lines[i])
                if not is_sep_row(cells):
                    rows.append(cells)
                i += 1
            body.append(emit_table(rows))
            continue

        m = re.match(r"^(\s*)(\d+\.|[-*])\s+(.*)$", line)
        if m:
            ordered = m.group(2) not in ("-", "*")
            env = "enumerate" if ordered else "itemize"
            items = []
            while i < len(lines):
                mm = re.match(r"^(\s*)(\d+\.|[-*])\s+(.*)$", lines[i])
                if mm:
                    items.append({"text": [mm.group(3)], "math": []})
                    i += 1
                elif lines[i].strip().startswith("\\["):
                    content, i = read_math(lines, i)
                    items[-1]["math"].append((len(items[-1]["text"]) - 1, content))
                elif lines[i].strip() and (
                        lines[i].startswith((" ", "\t")) or not items[-1]["text"]):
                    items[-1]["text"].append(lines[i].strip())
                    i += 1
                else:
                    break
            body.append("\\begin{%s}" % env)
            for it in items:
                pieces = []
                for idx, txt in enumerate(it["text"]):
                    pieces.append(inline(txt))
                    for pos, content in it["math"]:
                        if pos == idx:
                            pieces.append(emit_math(content))
                body.append("\\item " + " ".join(p for p in pieces if p))
            body.append("\\end{%s}" % env)
            continue

        if not stripped:
            i += 1
            continue

        para = [stripped]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#{1,4}\s|\\\[|\||\s*(\d+\.|[-*])\s)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        body.append(inline(" ".join(para)))
        body.append("")

    doc = [PREAMBLE]
    doc.append(r"\title{%s}" % inline(title or "Paper"))
    doc.append(r"\author{}")
    doc.append(r"\date{}")
    doc.append(r"\begin{document}")
    doc.append(r"\maketitle")
    if subtitle:
        doc.append(r"\begin{center}\large %s\end{center}" % inline(subtitle))
    doc.extend(body)
    doc.append(r"\end{document}")

    tex = "\n".join(doc)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(tex)
    print("wrote", OUT, len(tex), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
