"""Test di check_deps. Uso: python3 -I -m unittest discover -s tools/novice -p 'test_*.py'"""
import json
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_deps


def scrivi(root, rel, testo):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(testo)


def ex(i, usa="", schemi="", codice=""):
    det = "<details><summary>S</summary><!--code:%s--></details>" % codice if codice else ""
    return ('<div class="ex" data-id="%s" data-g="1" data-usa="%s" data-schemi="%s">'
            '<div class="et"><span>x</span>T</div>%s</div>\n' % (i, usa, schemi, det))


def progetto(root, esercizi_08="", esercizi_05="", snippet=None):
    scrivi(root, "site/ch/05_cicli.html", esercizi_05)
    scrivi(root, "site/ch/08_array.html", esercizi_08)
    for les in ("05_cicli", "08_array"):
        scrivi(root, "tools/novice/build/prose/%s.txt" % les, "Niente di spiegato qui.")
    scrivi(root, "tools/novice/build/used.json", json.dumps([]))
    if snippet is not None:
        scrivi(root, "code/ex/s.c", "/*@snip main*/\n%s\n/*@end*/\n" % snippet)


class DipendenzeTest(unittest.TestCase):
    def prob(self, **kw):
        with tempfile.TemporaryDirectory() as root:
            progetto(root, **kw)
            return check_deps.problemi(root)

    def test_pulito(self):
        self.assertEqual(self.prob(esercizi_08=ex("08.1.1") + ex("08.2.1", usa="08.1.1")), [])

    def test_usa_successivo(self):
        p = self.prob(esercizi_08=ex("08.1.1", usa="08.3.1") + ex("08.3.1"))
        self.assertEqual(len(p), 1)
        self.assertIn("08.1.1", p[0])
        self.assertIn("successivo", p[0])

    def test_usa_inesistente(self):
        p = self.prob(esercizi_08=ex("08.1.1", usa="08.9.9"))
        self.assertEqual(len(p), 1)
        self.assertIn("inesistente", p[0])

    def test_id_duplicato(self):
        p = self.prob(esercizi_08=ex("08.1.1") + ex("08.1.1"))
        self.assertTrue(any("duplicato" in r and r.startswith("08.1.1") for r in p))

    def test_schema_senza_catalogo(self):
        p = self.prob(esercizi_08=ex("08.1.1", schemi="massimo"))
        self.assertTrue(any("massimo" in r and "inesistente" in r for r in p))

    def test_soluzione_con_sintassi_non_spiegata(self):
        p = self.prob(esercizi_05=ex("05.1.1", codice="ex/s.c#main"),
                      snippet="int main(void) { int i = 3; i--; return 0; }")
        self.assertTrue(any(r.startswith("05.1.1") and "op:--" in r and "05_cicli" in r for r in p), p)

    def test_snippet_mancante(self):
        p = self.prob(esercizi_05=ex("05.1.1", codice="ex/s.c#nonc"), snippet="int x;")
        self.assertTrue(any("nonc" in r for r in p))

    def test_esercizio_senza_codice_tollerato(self):
        self.assertEqual(self.prob(esercizi_05=ex("05.1.1")), [])


class SchemiTest(unittest.TestCase):
    def prob(self, catalogo, **kw):
        stub = types.ModuleType("schemi")
        stub.load = lambda root: catalogo
        with tempfile.TemporaryDirectory() as root:
            progetto(root, **kw)
            with mock.patch.dict(sys.modules, {"schemi": stub}):
                return check_deps.problemi(root)

    def test_schema_introdotto_dopo(self):
        p = self.prob({"x": {"nome": "X", "lez": "08_array"}}, esercizi_05=ex("05.1.1", schemi="x"))
        self.assertEqual(len(p), 1)
        self.assertTrue(p[0].startswith("05.1.1") and "introdotto" in p[0] and "08" in p[0], p)

    def test_schema_stessa_lezione_o_prima(self):
        cat = {"x": {"nome": "X", "lez": "05_cicli"}}
        self.assertEqual(self.prob(cat, esercizi_05=ex("05.1.1", schemi="x"),
                                   esercizi_08=ex("08.1.1", schemi="x")), [])

    def test_schema_lezione_sconosciuta(self):
        p = self.prob({"x": {"nome": "X", "lez": "99_boh"}}, esercizi_05=ex("05.1.1", schemi="x"))
        self.assertEqual(len(p), 1)
        self.assertIn("sconosciut", p[0])


if __name__ == "__main__":
    unittest.main()
