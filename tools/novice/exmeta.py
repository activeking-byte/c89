#!/usr/bin/env python3
"""Metadati degli esercizi: legge le scale (site/ex, o site/ch se la scala sta nella lezione) e la palestra.

Uso: python3 -I tools/novice/exmeta.py [--root RADICE]   (stampa il numero di esercizi per lezione)
API: load(root) -> list[Ex]; Ex = dict con id, g, usa, schemi, lez, file, ordine, titolo, prova, codice, blocchi
(blocchi: quali tra ind1, ind2, sol sono presenti, per la palestra).
"""
import argparse
import glob
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dictionary import DEFAULT_ROOT

_START = re.compile(r'<div class="ex(?: [^"]*)?"([^>]*)>')
_END = re.compile(r'<div class="ex[ "]|<h[23][ >]|<div class="sum"')
_ATTR = re.compile(r'(data-[a-z]+)="([^"]*)"')


def _testo(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def _lista(v):
    return [x.strip() for x in (v or "").split(",") if x.strip()]


def _blocchi(testo):
    """Per ogni esercizio: (attributi, testo del blocco)."""
    for m in _START.finditer(testo):
        fine = _END.search(testo, m.end())
        yield dict(_ATTR.findall(m.group(1))), testo[m.end():fine.start() if fine else len(testo)]


def _prova(blocco):
    m = re.search(r'<div class="prova">(.*?)\n</div>', blocco, re.S)
    casi = []
    if m:
        for r in re.finditer(r"<div>(.*?)</div>", m.group(1), re.S):
            cs = re.findall(r"<code>(.*?)</code>", r.group(1), re.S)
            if len(cs) >= 2 and "→" in r.group(1):
                casi.append(tuple(html.unescape(re.sub("<[^>]+>", "", c)).replace("↵", "\n") for c in cs[:2]))
    return casi


def _esercizi(testo, file, lez_file, ordine):
    out = []
    for attr, blocco in _blocchi(testo):
        et = re.search(r'<div class="et">(.*?)</div>', blocco, re.S)
        titolo = et.group(1) if et else ""
        titolo = _testo(re.sub(r"^\s*<span>.*?</span>", "", titolo, flags=re.S))
        if "data-id" not in attr:
            raise ValueError("%s: esercizio senza data-id (%s)" % (file, titolo))
        codice = []
        for d in re.finditer(r"<details[^>]*>.*?</details>", blocco, re.S):
            codice += re.findall(r"<!--code:([\w./]+#\w+)(?:\|.*?)?-->", d.group(0))
        out.append({
            "id": attr["data-id"], "g": attr.get("data-g", ""),
            "usa": _lista(attr.get("data-usa")), "schemi": _lista(attr.get("data-schemi")),
            "lez": _lista(attr["data-lez"]) if "data-lez" in attr else lez_file,
            "file": file, "ordine": ordine + len(out), "titolo": titolo,
            "prova": _prova(blocco), "codice": codice,
            "blocchi": [b for b in ("ind1", "ind2", "sol") if re.search(r'class="%s"' % b, blocco)],
        })
    return out


def _leggi(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def load(root=None):
    root = root or DEFAULT_ROOT
    site = os.path.join(root, "site")
    ex = []
    for ch in sorted(glob.glob(os.path.join(site, "ch", "*.html"))):
        nome = os.path.basename(ch)
        exf = os.path.join(site, "ex", nome)
        src = exf if os.path.exists(exf) else ch
        ex += _esercizi(_leggi(src), os.path.relpath(src, root), [nome.split("_")[0]], len(ex))
    for p in sorted(glob.glob(os.path.join(site, "palestra", "*.html"))):
        ex += _esercizi(_leggi(p), os.path.relpath(p, root), [], len(ex))
    return ex


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=DEFAULT_ROOT)
    a = ap.parse_args(argv)
    try:
        ex = load(a.root)
    except ValueError as e:
        print("ERRORE:", e)
        return 1
    conta = {}
    for e in ex:
        k = e["id"].split(".")[0]
        conta[k] = conta.get(k, 0) + 1
    for k, n in conta.items():
        print("%-4s %d" % (k, n))
    print("totale", len(ex))
    return 0


if __name__ == "__main__":
    sys.exit(main())
