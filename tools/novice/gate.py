"""Cancello per lo studente vincolato.

Uso: python3 -I gate.py [--root PROJECT_DIR] LEZIONE ESERCIZIO SOLUZIONE.c
     (forma storica ancora valida: gate.py PROJECT_DIR LEZIONE ESERCIZIO SOLUZIONE.c)
Richiede build/used.json e build/prose: make novice-views.
Da codice: gate.check_code(root, lezione, sorgente) -> (rifiutati, imitati), feature -> riga.
  LEZIONE   nome del file senza estensione, es. 08_array
  ESERCIZIO numero come appare nella pagina, es. 2.1 oppure F
1. Rifiuta la soluzione se usa feature non spiegate nelle lezioni fino a LEZIONE inclusa.
2. Compila con gcc -std=c89 -pedantic -Wall -Wextra -Werror.
3. Esegue i casi "Prova con" dell'esercizio e confronta l'uscita carattere per carattere.
Esce con 0 solo se tutto passa.
"""
import argparse, html, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ctok import features
from dictionary import load, allowed_up_to, build_dir, DEFAULT_ROOT


def check_code(root, lesson, src):
    """Confronta le feature di src con quelle spiegate fino a LESSON.

    Ritorna (rifiutati, imitati), entrambi feature -> riga. Rifiutati: non spiegate e mai viste negli
    esempi; imitati: non spiegate ma presenti negli esempi (codice o tracce) delle lezioni fino a LESSON.
    Serve build/used.json e build/prose (make novice-views)."""
    order, _, present = load(root)
    if lesson not in present:
        sys.exit("dizionario mancante per " + lesson)
    allowed = allowed_up_to(order, lesson) | {"lit:string"}
    # costrutti visti negli esempi della lezione (non nelle soluzioni) fino a LESSON: imitabili
    seen = set()
    used_json = os.path.join(build_dir(root), "used.json")
    with open(used_json, encoding="utf-8") as f:
        used_all = json.load(f)
    for L in used_all:
        for f, us in L["used"].items():
            if any(u["kind"] in ("lezione:codice", "lezione:traccia") for u in us):
                seen.add(f)
        if L["file"][:-5] == lesson:
            break
    used = features(src)
    bad = {f: ln for f, ln in used.items() if f not in allowed and f not in seen}
    imit = {f: ln for f, ln in used.items() if f not in allowed and f in seen}
    return bad, imit


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    ap.add_argument("args", nargs="+", metavar="[PROJECT_DIR] LEZIONE ESERCIZIO SOLUZIONE.c")
    ns = ap.parse_args(argv)
    a = ns.args
    if len(a) == 4:  # forma storica: PROJECT_DIR per primo
        root, lesson, exid, sol = a
    elif len(a) == 3:
        root, (lesson, exid, sol) = ns.root or DEFAULT_ROOT, a
    else:
        ap.error("servono LEZIONE ESERCIZIO SOLUZIONE.c (con PROJECT_DIR opzionale in testa)")
    root = os.path.abspath(root)
    with open(sol, encoding="utf-8") as f:
        src = f.read()
    bad, imit = check_code(root, lesson, src)
    if imit:
        print("AVVISO: costrutti copiati dagli esempi ma mai spiegati fin qui: " + ", ".join(sorted(imit)))
    if bad:
        print("RIFIUTATA: usi costrutti non ancora spiegati nel corso:")
        for f, ln in sorted(bad.items(), key=lambda x: x[1]):
            print("   riga %d: %s   | %s" % (ln, f, src.splitlines()[ln - 1].strip()))
        return 2
    return run_cases(root, lesson, exid, sol)


def run_cases(root, lesson, exid, sol):
    # casi di prova
    p = os.path.join(root, "site", "ex", lesson + ".html")
    if not os.path.exists(p):
        p = os.path.join(root, "site", "ch", lesson + ".html")
    with open(p, encoding="utf-8") as f:
        h = f.read()
    blocks = re.split(r'<div class="ex(?: final)?"><div class="et"><span>', h)[1:]
    blk = next((b for b in blocks if b.startswith(exid + "<")), None)
    if blk is None:
        print("esercizio %s non trovato in %s" % (exid, p), file=sys.stderr)
        return 1
    pr = re.search(r'<div class="prova">(.*?)</div>\s*</div>', blk, re.S)
    cases = []
    if pr:
        for m in re.finditer(r"<div>(.*?)</div>", pr.group(1), re.S):
            cs = re.findall(r"<code>(.*?)</code>", m.group(1), re.S)
            if len(cs) >= 2 and "→" in m.group(1):
                cases.append(tuple(html.unescape(re.sub("<[^>]+>", "", c)) for c in cs[:2]))
    with tempfile.TemporaryDirectory() as tmp:
        exe = os.path.join(tmp, "a.out")
        c = subprocess.run(["gcc", "-std=c89", "-pedantic", "-Wall", "-Wextra", "-Werror", "-o", exe, sol, "-lm"],
                           capture_output=True, text=True)
        if c.returncode:
            print("NON COMPILA:\n" + c.stderr)
            return 3
        if not cases:
            print("COMPILA. Nessun caso 'Prova con' leggibile automaticamente: verifica a mano.")
            print(re.sub(r"<[^>]+>", "", pr.group(1)) if pr else "")
            return 0
        fail = 0
        for i, o in cases:
            inp = i.replace("↵", "\n") + "\n"
            exp = o.replace("↵", "\n")
            try:
                r = subprocess.run([exe], input=inp, capture_output=True, text=True, timeout=5, cwd=tmp)
                got = r.stdout + r.stderr
            except subprocess.TimeoutExpired:
                got = "<TIMEOUT>"
            ok = got.rstrip("\n") == exp.rstrip("\n")
            fail += not ok
            print(("OK      " if ok else "FALLITO ") + repr(i), "" if ok else "\n   atteso: %r\n   uscito: %r" % (exp, got))
        return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
