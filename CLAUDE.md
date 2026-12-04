# C89 a piramide — progetto di studio per Fondamenti di Informatica

Pagina di studio interattiva (un unico file HTML, tema scuro) per il corso di Fondamenti di Informatica
del Politecnico di Milano, linguaggio **ANSI C89**, esame scritto su carta con 4-5 esercizi.
L'utente è lo studente che la usa: scrive in italiano e tutto il contenuto è in italiano.

Risultato finale: `dist/C89_piramide.html`, generato da `site/build.py`. Non modificare mai a mano il
file in `dist/`: si modificano le sorgenti e si ricompila.

## Comandi

```
make build                 # genera dist/C89_piramide.html
make test                  # soluzioni (code/ex/test_NN.sh), schemi (code/schemi/test.sh), palestra (code/palestra/test.sh)
make audit                 # controlla che nessuna lezione usi concetti spiegati dopo
make novice-views          # rigenera tools/novice/build (used.json, prose/, student/)
make check-syntax          # test di tools/novice + check.py: il codice mostrato non usa costrutti non spiegati
make check-deps            # check_deps.py: dipendenze tra esercizi (usa), schemi, codice di soluzioni e schede
make trace NAME=t05_somma INPUT="4 7 2 -1"   # rigenera una traccia passo-passo (serve gdb)
make all                   # test + check-syntax + check-deps + audit + build
make test-ui               # prova la palestra nel browser (serve node + playwright; non è in all)
```

Requisiti: python3, gcc, bash; gdb solo per rigenerare le tracce; valgrind per i test delle lezioni 18-19
(se manca, quei test vanno adattati). Le tracce già generate sono incluse in `site/tr/*.c.json`.
I workflow GitHub (`.github/workflows/pages.yml`) eseguono `make all` e pubblicano `dist/` su Pages.

## Struttura

- `site/template.html` — CSS e JavaScript della pagina: home a percorso, una lezione per volta divisa in tre
  tappe (route `#id`, `#id/capire|vedere|allenarsi`, `#id/ex-ID` apre allenarsi; tappa ricordata in
  `c89v2:tappa:<id>`), stepper delle tracce, quiz, widget dei bit (`.bw`), progresso in localStorage.
- `site/ch/NN_id.html` — una lezione per file, in ordine di nome. La prima riga è
  `<!--meta {"id","n","lv","t","min","req","goal"}-->`: `req` sono gli id delle lezioni prerequisito,
  `lv` il livello nella piramide (1-6).
- `site/ex/NN_id.html` — la scala di esercizi della lezione. In fase di build sostituisce la sezione
  `<h2>Esercizi</h2>…` del file in `ch/` (fino a `<div class="sum">`). La lezione 20 ha la scala dentro
  `ch/20_file.html`.
- Segnaposto nelle lezioni:
  - `<!--code:PERCORSO.c#nome|Didascalia-->` include il frammento tra `/*@snip nome*/` e `/*@end*/`
    di `code/PERCORSO.c` (es. `ex/08_1_1.c#main`, `pre/p_switch.c#main`, `c08_listedinamiche.c#cancella`).
  - `<pre class="c">…</pre>` codice inline (non verificato automaticamente: tenerlo breve e verificarlo a mano).
  - `<!--trace:NOME|Titolo|{"riga":"nota"}-->` stepper della traccia `site/tr/NOME.c.json`; le chiavi
    delle note sono numeri di riga del sorgente `site/tr/NOME.c` (riga che sta per essere eseguita).
- `site/trace.sh`, `gdbtrace.py`, `post.py`, `nobuf.h`, `regen.sh` — generano le tracce eseguendo i
  programmi in gdb: righe, variabili (con "?" per i valori indeterminati), pila delle chiamate,
  heap (nodi N1, N2…, "liberato" dopo free), output.
- Divisione in tappe (`split_tappe` in `site/build.py`): scala → allenarsi; sezioni `<h2>` con `<!--trace:` e
  "Verifica" → vedere; il resto → capire; il primo `<div class="sum">` va in fondo a vedere. Un
  `<!--tappa:N-->` dentro una sezione `<h2>` (N = 1, 2, 3) forza la tappa (usato in 20_file).
- `site/schemi/*.html` — schede degli schemi ricorrenti (l'intestazione `<!--schema …-->` richiede `"cosa"`, ≤10 parole); il codice sta in `code/schemi/` e `code/schemi/test.sh`
  lo compila (C89, zero avvisi) e ne verifica l'uscita (valgrind se c'è).
- `site/palestra/NNN_*.html` — esercizi della palestra (id `P.NNN`), con indizi e soluzione; il codice sta in
  `code/palestra/NNN.c` (frammento `/*@snip main*/` = programma intero). Nessun esercizio è bloccato.
- `site/audit.py` — controllo dell'ordine dei concetti. Produce falsi positivi (es. `else if`,
  moltiplicazioni lette come puntatori): leggere le righe segnalate prima di cambiare qualcosa.
- `site/SPEC_esercizi.md` — specifica completa delle scale di esercizi: leggerla prima di scriverne.
- `code/` — tutto il codice C mostrato nella pagina. `c00…c10` esempi originali (funzioni con main di prova),
  `pre/` versioni con solo `main` per le lezioni 1-11, `lab/` lezione di laboratorio,
  `ex/NN_G_K.c` soluzioni delle scale (G = gradino 1/2/3/F), `ex/test_NN.sh` test per lezione.

## Strumenti (`tools/novice/`, solo libreria standard, si lanciano con `python3 -I`)

- `ctok.py`, `extract.py`, `prose.py`, `student_view.py`: vista dello studente (solo ciò che la prosa ha già
  spiegato); `dictionary.py` con `explained_*.json` e `vocab.json`.
- `check.py` (make check-syntax): esce con 1 se il codice mostrato usa feature `MAI` o `DOPO` spiegate.
- `check_deps.py` (make check-deps): coerenza di `usa`, schemi e codice di soluzioni e schede.
- `exmeta.py`: metadati degli esercizi (id, gradino, `usa`, `schemi`, lezione, prova) per scale e palestra; è anche l'unico parser dei casi "Prova con" della palestra (`code/palestra/test.sh` lo importa). `data-bin="1"` segna gli esercizi che partono da un file binario prodotto altrove (il cancello ne salta i casi).
- `schemi.py`: lettura delle schede degli schemi.
- `gate.py ID SOL.c` (es. `08.2.1`, `20.0.3`, `P.017`): trova l'esercizio con `exmeta.load` (scale, lezione 20, palestra: la
  lezione è il massimo di `data-lez`), rifiuta soluzioni con costrutti non spiegati, compila in C89 e prova i casi
  "Prova con" (anche con file e `argv`); serve a collaudare con lo studente vincolato. La vista studente
  (`build/student/NN_*.txt`) include schede degli schemi e palestra, senza soluzioni.
- `test_palestra.js`: prova nel browser (make test-ui).

## Formato dei test

`code/ex/test_NN.sh` (uno per lezione) e `code/palestra/test.sh` estraggono dall'HTML i casi "Prova con" e li
confrontano carattere per carattere con l'uscita. Una riga è
`<div><code>input</code> (<code>nome</code>: <code>contenuto</code>, …) → <code>uscita</code> (<code>nome</code>: <code>contenuto</code>)</div>`:
`—` = nessun input, `↵` = a capo, il nome `argv` contiene gli argomenti, un file non nominato non esiste;
ogni caso gira in una cartella vuota e i file sono confrontati byte per byte. Un `.c` senza casi fa fallire
il test, e ogni caso dell'HTML deve essere provato dallo script (controllo inverso, `code/ex/copertura_html.py`). Dettagli in `site/SPEC_esercizi.md`.

## Regole del contenuto (richieste esplicite dello studente)

1. **Piramide dei prerequisiti.** Ogni lezione usa solo ciò che è stato spiegato prima. Niente funzioni
   diverse da main prima della lezione 12, niente puntatori prima della 13, niente `typedef`/`struct`/`->`
   prima della 15, niente `string.h` prima della 10, niente malloc prima della 18, niente file/argc/argv
   prima della 20. Lo studente se ne accorge e lo segnala: non fare eccezioni senza dichiararle nel testo.
2. **Teoria non invasiva ma profonda.** Paragrafi brevi; ogni regola si ricava dal suo perché in pochi
   passaggi (riquadri `<div class="pq"><b>PERCHÉ …</b>…</div>`). Niente spiegazioni superficiali o
   "maccheroniche", niente frasi ad effetto, niente tono scherzoso.
3. **Esercizi a scala.** Gradini `0,1,2,3,F,R`; id `NN.G.K` nelle lezioni (NN = numero del file, es. `08`,
   `02b`), `P.NNN` nella palestra. Gradino 0 (primo contatto, subito dopo la teoria), R (ripasso). Gradino 1 mattoni (un concetto alla volta), gradino 2 combinare (riusa
   esplicitamente il gradino 1), gradino 3 ragionare, problema finale di livello d'esame che dichiara
   da quali esercizi si costruisce. Ogni esercizio: testo completo con esempio, riquadro "Prova con"
   (input esatto → output esatto, con almeno un caso limite), soluzione con ragionamento prima del codice.
4. **Niente salti.** Non saltare pezzi di teoria né passaggi delle soluzioni; non usare un costrutto
   (anche solo un simbolo come `->`) prima di averlo spiegato.
5. **Codice C89 rigoroso**: dichiarazioni in cima ai blocchi, solo `/* */`, niente `for (int i…)`,
   niente bool, `int main()` con `return 0;`, indentazione 3 spazi.
6. **Tutto verificato.** Ogni soluzione compila con `gcc -std=c89 -pedantic -Wall -Wextra -Werror` e
   passa i suoi casi "Prova con" (i test confrontano l'output carattere per carattere con l'HTML);
   malloc sotto valgrind senza perdite. Dopo ogni modifica: `make all`.
7. Prosa in italiano corretto, senza elenchi puntati nel testo delle lezioni (tabelle sì).
8. Quando nel materiale del corso c'è un errore, segnalarlo in un riquadro `<div class="note">` con la
   correzione (la lezione 21 ne contiene la tabella completa).

## Stato e cose aperte

- La lezione 21 (esame) non ha una scala: contiene simulazioni, checklist ed errata.
- I generatori usati per produrre alcuni `test_NN.sh` non sono inclusi: se modifichi un caso "Prova con"
  nell'HTML, aggiorna a mano anche il test corrispondente.
- Nelle lezioni 18 e 19 i test richiedono valgrind.
- Pubblicazione: repository pubblico, GitHub Pages da workflow (`dist/C89_piramide.html` come `index.html`).
  Licenze: `LICENSE` MIT (codice, script, template), `LICENSE-contenuti` CC BY-SA 4.0 (testi).
- Fonte dei temi d'esame, da citare accanto a essi: "testi d'esame del corso di Fondamenti di Informatica,
  Politecnico di Milano".
- Commit in italiano, senza righe di co-autore (preferenza dello studente).
