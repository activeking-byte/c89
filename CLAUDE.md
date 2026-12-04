# C89 a piramide — progetto di studio per Fondamenti di Informatica

Pagina di studio interattiva (un unico file HTML, tema scuro) per il corso di Fondamenti di Informatica
del Politecnico di Milano, linguaggio **ANSI C89**, esame scritto su carta con 4-5 esercizi.
L'utente è lo studente che la usa: scrive in italiano e tutto il contenuto è in italiano.

Risultato finale: `dist/C89_piramide.html`, generato da `site/build.py`. Non modificare mai a mano il
file in `dist/`: si modificano le sorgenti e si ricompila.

## Comandi

```
make build                 # genera dist/C89_piramide.html
make test                  # compila ed esegue tutte le soluzioni contro i casi "Prova con"
make audit                 # controlla che nessuna lezione usi concetti spiegati dopo
make trace NAME=t05_somma INPUT="4 7 2 -1"   # rigenera una traccia passo-passo (serve gdb)
make all                   # test + check-syntax + check-deps + audit + build
make test-ui               # prova la palestra nel browser (serve node + playwright; non è in all)
```

Requisiti: python3, gcc, bash; gdb solo per rigenerare le tracce; valgrind per i test delle lezioni 18-19
(se manca, quei test vanno adattati). Le tracce già generate sono incluse in `site/tr/*.c.json`.

## Struttura

- `site/template.html` — CSS e JavaScript della pagina: mappa a piramide, una lezione per volta con
  routing su `#id`, stepper delle tracce, quiz, widget dei bit (`.bw`), progresso in localStorage.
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
- `site/audit.py` — controllo dell'ordine dei concetti. Produce falsi positivi (es. `else if`,
  moltiplicazioni lette come puntatori): leggere le righe segnalate prima di cambiare qualcosa.
- `site/SPEC_esercizi.md` — specifica completa delle scale di esercizi: leggerla prima di scriverne.
- `code/` — tutto il codice C mostrato nella pagina. `c00…c10` esempi originali (funzioni con main di prova),
  `pre/` versioni con solo `main` per le lezioni 1-11, `lab/` lezione di laboratorio,
  `ex/NN_G_K.c` soluzioni delle scale (G = gradino 1/2/3/F), `ex/test_NN.sh` test per lezione.

## Regole del contenuto (richieste esplicite dello studente)

1. **Piramide dei prerequisiti.** Ogni lezione usa solo ciò che è stato spiegato prima. Niente funzioni
   diverse da main prima della lezione 12, niente puntatori prima della 13, niente `typedef`/`struct`/`->`
   prima della 15, niente `string.h` prima della 10, niente malloc prima della 18, niente file/argc/argv
   prima della 20. Lo studente se ne accorge e lo segnala: non fare eccezioni senza dichiararle nel testo.
2. **Teoria non invasiva ma profonda.** Paragrafi brevi; ogni regola si ricava dal suo perché in pochi
   passaggi (riquadri `<div class="pq"><b>PERCHÉ …</b>…</div>`). Niente spiegazioni superficiali o
   "maccheroniche", niente frasi ad effetto, niente tono scherzoso.
3. **Esercizi a scala.** Gradino 1 mattoni (un concetto alla volta), gradino 2 combinare (riusa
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
- La pagina pubblicata come artifact su claude.ai è una copia di `dist/C89_piramide.html`; da qui la si
  apre direttamente nel browser.
