"""Vista dello studente: come prose.py ma con il codice mostrato nella pagina e le soluzioni omesse.

Uso: python3 -I student_view.py [--root PROJECT_DIR] [--out OUTDIR]
Default: root = due livelli sopra lo script, out = tools/novice/build/student
Serve a rileggere una lezione come la vedrebbe chi la studia, senza le soluzioni.
"""
import argparse, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dictionary import build_dir, DEFAULT_ROOT

ap = argparse.ArgumentParser()
ap.add_argument("--root", default=DEFAULT_ROOT)
ap.add_argument("--out", default=None)
ARGS = ap.parse_args()
ROOT = os.path.abspath(ARGS.root)
OUT = ARGS.out or os.path.join(build_dir(ROOT), "student")
SITE = os.path.join(ROOT, "site")
os.makedirs(OUT, exist_ok=True)
for _f in os.listdir(OUT):
    if _f.endswith(".txt"):
        os.remove(os.path.join(OUT, _f))


def _splice(s, lad):
    a = s.find("<h2>Esercizi</h2>")
    b = s.find('<div class="sum">')
    if a < 0 or a > b:
        a = b
    return s[:a] + lad + "\n" + s[b:]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def code(m):
    src = open(os.path.join(ROOT, "code", m.group(1)), encoding="utf-8").read()
    mm = re.search(r"/\*@snip %s\*/\n(.*?)/\*@end\*/" % re.escape(m.group(2)), src, re.S)
    body = re.sub(r"[ \t]*/\*@(snip \w+|end)\*/\n?", "", mm.group(1)) if mm else ""
    return "\x00[codice: %s]\n%s\x00" % (m.group(3) or "", html.escape(body))


def trace(m):
    f = os.path.join(SITE, "tr", m.group(1) + ".c")
    body = re.sub(r'#include\s+"nobuf\.h"\n', "", open(f, encoding="utf-8").read()) if os.path.exists(f) else ""
    return "\x00[programma eseguibile passo passo nella pagina]\n%s\x00" % html.escape(body)


def to_text(h):
    h = re.sub(r"<details>.*?</details>", " [SOLUZIONE OMESSA] ", h, flags=re.S)
    h = re.sub(r"<!--code:([\w./]+)#(\w+)(?:\|(.*?))?-->", code, h)
    h = re.sub(r"<!--trace:(\w+).*?-->", trace, h, flags=re.S)
    h = re.sub(r"<!--.*?-->", " ", h, flags=re.S)
    h = re.sub(r'<pre class="c">(.*?)</pre>', lambda m: "\x00" + html.escape(html.unescape(re.sub("<[^>]+>", "", m.group(1)))) + "\x00", h, flags=re.S)
    h = re.sub(r"<code>(.*?)</code>", lambda m: "`" + m.group(1) + "`", h, flags=re.S)
    h = re.sub(r"</(p|div|h\d|tr|li|table)>", "\n", h)
    h = re.sub(r"<(td|th)[^>]*>", " | ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    parts = h.split("\x00")
    res = []
    for i, part in enumerate(parts):
        if i % 2:
            res.append("```c\n" + part.strip("\n") + "\n```")
        else:
            res.append("\n".join(norm(l) for l in part.split("\n") if norm(l)))
    return "\n".join(r for r in res if r)


for chfile in sorted(os.listdir(os.path.join(SITE, "ch"))):
    s = open(os.path.join(SITE, "ch", chfile), encoding="utf-8").read()
    exf = os.path.join(SITE, "ex", chfile)
    if os.path.exists(exf):
        lad = open(exf, encoding="utf-8").read()
        s = _splice(s, lad)
    meta = json.loads(re.match(r"<!--meta (.*?)-->\n", s, re.S).group(1))
    txt = "LEZIONE %s — %s\n\n%s\n" % (meta["n"], meta["t"], to_text(s))
    open(os.path.join(OUT, chfile.replace(".html", ".txt")), "w", encoding="utf-8").write(txt)
print("ok")
