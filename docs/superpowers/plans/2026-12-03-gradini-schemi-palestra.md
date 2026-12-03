# Gradini, schemi, palestra e pubblicazione — piano di implementazione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Completare ogni lezione con Gradino 0 e Ripasso, aggiungere il catalogo degli schemi e la palestra
(~100 esercizi), chiudere le lacune sintattiche e preparare il repository per GitHub Pages, con controlli
automatici che garantiscano che ogni esercizio usi solo ciò su cui lo studente si è già allenato.

**Architecture:** Si estende l'architettura esistente: sorgenti HTML in `site/`, codice in `code/`, un solo
file generato da `site/build.py` con `site/template.html`. I nuovi controlli sono script Python senza
dipendenze in `tools/novice/`, collegati al `Makefile`. Prima strumenti e metadati, poi i contenuti.

**Tech Stack:** Python 3 (solo libreria standard, `unittest`), gcc (C89), bash, JavaScript nel template,
Playwright già installato per il test della palestra, GitHub Actions per Pages.

**Spec:** `docs/superpowers/specs/2026-12-03-gradini-schemi-palestra-design.md`

## Global Constraints

- Tutte le regole di `CLAUDE.md` e `site/SPEC_esercizi.md` valgono anche per i contenuti nuovi (C89 rigoroso,
  indentazione 3 spazi, prosa italiana senza elenchi puntati nelle lezioni, niente tono scherzoso).
- Ogni soluzione: `gcc -std=c89 -pedantic -Wall -Wextra -Werror`, casi "Prova con" esatti carattere per carattere.
- Ogni testo di esercizio: cosa si legge e in che formato, cosa si stampa, casi limite, almeno un esempio,
  blocco "Prova con" con 2-3 casi di cui almeno uno limite.
- Gradini: `0,1,2,3,F,R`. Id esercizio: `NN.G.K` nelle lezioni (NN = numero del file, es. `08`, `02b`),
  `P.NNN` nella palestra.
- Palestra senza blocchi: nessun esercizio nascosto o disabilitato per mancanza di prerequisiti.
- Python degli strumenti: solo libreria standard; ogni script che legge file del progetto si invoca con `python3 -I`.
- Non modificare mai `dist/` a mano.
- Commit: messaggi in italiano, **senza** righe di co-autore (preferenza dello studente).
- Licenze: `LICENSE` MIT (codice, script, template); `LICENSE-contenuti` CC BY-SA 4.0 (testi).
- Fonte dei temi d'esame: "testi d'esame del corso di Fondamenti di Informatica, Politecnico di Milano".

## Review Focus

1. Esercizio che cita in `data-usa` un esercizio successivo o inesistente → `make check-deps` fallisce con id e file (test in Task 3).
2. Schema usato in una lezione precedente a quella che lo introduce → `check-deps` fallisce (test in Task 5).
3. localStorage non disponibile (navigazione privata) → palestra e lezioni funzionano, solo senza memoria (test Playwright in Task 8).
4. Filtri della palestra che non danno risultati → messaggio "nessun esercizio con questi filtri", non pagina vuota (test in Task 8).
5. Link diretto `#palestra`, `#schema-ID` o `#P.017` aperto da zero → apre la vista giusta (test in Task 8).

---

### Task 1: Strumenti di verifica nel repository e laboratorio spostato a 02b

**Files:**
- Create: `tools/novice/` copiando da `/tmp/claude-0/-home-user/135d11d0-6687-5800-ba4e-dc24f0c7bf9a/scratchpad/tool/` i file `ctok.py extract.py prose.py student_view.py dictionary.py check.py gate.py vocab.json explained_A.json explained_B.json explained_C.json explained_D.json`
- Create: `tools/novice/test_ctok.py`, `tools/novice/README.md` (cosa fa ogni script, 10 righe)
- Rename: `site/ch/03b_lab.html` → `site/ch/02b_lab.html`; se esiste `site/ex/03b_lab.html` idem; `code/ex/03b_*` → `code/ex/02b_*` e riferimenti
- Modify: meta della lab (`"n":"2b"`), `site/ch/02_programma.html` (frase: gli esercizi si compilano dopo il laboratorio, lezione 2b), chiavi `03b_lab` → `02b_lab` in `explained_*.json`
- Modify: `Makefile` (target `check-syntax`, `novice-views`), `.gitignore` (`tools/novice/build/`)

**Interfaces:**
- Produces: tutti gli script accettano `--root PROJECT_DIR` (default: due livelli sopra lo script) e scrivono in `tools/novice/build/` (`used.json`, `prose/`, `student/`, `report_check.md`). `check.py` esce con codice 1 se esiste almeno una voce `MAI` o `DOPO` nel codice (non in prosa).
- Produces: `gate.check_code(root: str, lesson: str, src: str) -> tuple[dict, dict]` = (rifiutati, imitati), feature → riga; il `main` di `gate.py` la usa.

- [ ] **Step 1:** Copiare i file, sostituire i percorsi fissi (`sys.argv`, `T`) con `--root` e la cartella `build/`.
- [ ] **Step 2: test** `test_ctok.py` con `unittest`: `features("for (i = n; i >= 0; i--) x = a % b;")` contiene `kw:for`, `op:--`, `op:>=`, `op:%`; `features('int *p = &x; y = *p * 2;')` contiene `op:*decl`, `op:&addr`, `op:*deref`, `op:*mul`; `features('printf("%5.2f %ld\\n", x, n);')` contiene `fmt:%f`, `fmt:width`, `fmt:precision`, `fmt:%ld`, `esc:\\n`; `features('a[i] = 0;')` non contiene `op:]`.
- [ ] **Step 3:** `python3 -I -m unittest tools/novice/test_ctok.py` → OK.
- [ ] **Step 4:** Rinominare il laboratorio e aggiornare riferimenti (`grep -rn "03b" site code tools CLAUDE.md`): nessun risultato residuo.
- [ ] **Step 5:** `make build` → `ok … lezioni`; aprendo `dist/` la lab compare dopo la 02 nella mappa.
- [ ] **Step 6:** `make check-syntax` gira e produce `tools/novice/build/report_check.md` (fallisce: atteso, le lacune si chiudono nel Task 4). `make test` → tutti ok.
- [ ] **Step 7: Commit** `git add -A && git commit -m "Strumenti di verifica nel repository, laboratorio spostato a 02b"`

### Task 2: Metadati degli esercizi e loro lettura

**Files:**
- Create: `tools/novice/exmeta.py`, `tools/novice/test_exmeta.py`
- Modify: tutti i `site/ex/*.html` e la scala in `site/ch/20_file.html`: attributi `data-id`, `data-g`, `data-usa` su ogni `<div class="ex">` (`data-schemi=""` per ora)
- Modify: `site/SPEC_esercizi.md` (sezione "Metadati": formato attributi, gradini 0 e R)

**Interfaces:**
- Produces: `exmeta.load(root) -> list[Ex]`, con `Ex` = dict `{id, g, usa: list[str], schemi: list[str], lez: list[str], file, ordine: int, titolo, prova: list[tuple[str,str]], codice: list[str]}`. `ordine` è la posizione nell'ordine di pagina (lezioni in ordine di file, poi palestra). `codice` = percorsi `code/...c#snip` delle soluzioni (dalle `<!--code:-->` dentro `<details>`). Le `prova` hanno `↵` già convertito in `\n`.

- [ ] **Step 1: test** `test_exmeta.py` su un HTML minimo in una cartella temporanea: due esercizi `08.1.1` e `08.2.1` (con `data-usa="08.1.1"`) → `load` restituisce 2 elementi, `ordine` crescente, `usa == ["08.1.1"]`, una `prova` `("3↵1 2 3", "3 2 1")` diventa `("3\n1 2 3", "3 2 1")`.
- [ ] **Step 2:** Eseguire, verificare che fallisce; implementare; eseguire → OK.
- [ ] **Step 3:** Annotare le scale esistenti. `data-usa` si ricava dai riferimenti nel testo ("parti da 1.2", "Si costruisce con: 1.3, 2.2") convertendoli in id completi; un piccolo script ausiliario può proporli, ma ogni annotazione va controllata leggendo il testo.
- [ ] **Step 4:** `python3 -I tools/novice/exmeta.py --root .` stampa il numero di esercizi per lezione; nessuna scala ha esercizi senza `data-id`.
- [ ] **Step 5: Commit** `"Metadati degli esercizi nelle scale"`

### Task 3: Controllo delle dipendenze (`make check-deps`)

**Files:**
- Create: `tools/novice/check_deps.py`, `tools/novice/test_check_deps.py`
- Modify: `Makefile` (`check-deps`; `all: test check-syntax check-deps audit build`)

**Interfaces:**
- Consumes: `exmeta.load`, `gate.check_code`, `schemi.load` (Task 5; finché non esiste, assenza = nessuno schema dichiarato è valido → errore se `data-schemi` non vuoto)
- Produces: `check_deps.problemi(root) -> list[str]` (una riga leggibile per problema); `main` stampa e esce 1 se la lista non è vuota.

Regole: (a) ogni id in `usa` esiste e ha `ordine` minore; (b) ogni schema esiste e la sua lezione di introduzione è ≤ lezione dell'esercizio (palestra: la massima in `lez`); (c) il codice di ogni soluzione non ha rifiuti da `check_code` rispetto alla stessa lezione; (d) id duplicati.

- [ ] **Step 1: test** con progetto finto: `usa` verso esercizio successivo → messaggio contiene `08.1.1` e "successivo"; `usa` inesistente → "inesistente"; id duplicato → "duplicato"; soluzione con `i--` nella lezione 05 quando `op:--` non è spiegato né mostrato → "op:--".
- [ ] **Step 2:** Fallisce; implementare; passa.
- [ ] **Step 3:** `make check-deps` sul progetto reale: le violazioni rimaste riguardano solo la sintassi (chiuse nel Task 4); annotarne l'elenco nel commit.
- [ ] **Step 4: Commit** `"Controllo delle dipendenze tra esercizi"`

### Task 4: Chiudere le lacune sintattiche e le correzioni editoriali

**Files:**
- Modify: `site/ch/02_programma.html` (`#include`, `<stdio.h>`, `int main()`, `return 0;`, `%`), `site/ch/04_decisioni.html` (`default`), `site/ch/05_cicli.html` (`++ -- += -=`, con riquadro PERCHÉ sulla differenza `i++` in un `for`), `site/ch/08_array.html` (`scanf("%d", &V[i])`, cicli annidati), `site/ch/15_struct.html` (`sizeof` come anticipo dichiarato, oppure toglierlo dall'esempio), `site/ch/18_dinamica.html` (`<stdlib.h>`, `malloc(n * sizeof(T))` usato come array), `site/ch/20_file.html` (`%ld`, `\"`), `site/ch/09_algarray.html` (nota pari/dispari coerente col codice; prosa del codice d'ordinamento coerente col frammento mostrato), lezioni 06 07 09 10 16 17 21 (rimandi ad appunti/slide/numeri esterni → numeri di questo sito o eliminati), problemi finali di 06 07 11 (non ricalcare l'esempio svolto), `code/...` del tracciamento in 13 (togliere il commento con la risposta)
- Modify: `tools/novice/explained_*.json` (nuove voci con citazioni letterali), test `code/ex/test_NN.sh` toccati

- [ ] **Step 1:** Scrivere le spiegazioni (paragrafi brevi, ogni regola col suo perché, come da `CLAUDE.md`).
- [ ] **Step 2:** Aggiungere le citazioni a `explained_*.json`; `python3 -I tools/novice/check.py` non scarta citazioni.
- [ ] **Step 3:** `make check-syntax` → esce 0 (nessun `MAI`/`DOPO` nel codice).
- [ ] **Step 4:** `make check-deps` → 0 problemi. `make test` → tutti ok. `make audit` → leggere eventuali segnalazioni.
- [ ] **Step 5: Commit** `"Chiuse le lacune sintattiche e i rimandi al materiale esterno"`

### Task 5: Catalogo degli schemi

**Files:**
- Create: `site/schemi/ID.html` (15-20 schede), `code/schemi/ID.c` (snippet verificati con `main` di prova), `code/schemi/test.sh`, `tools/novice/schemi.py`, `tools/novice/test_schemi.py`
- Modify: `site/build.py` (legge `site/schemi/`, genera `<template id="S-ID">` e `SCHEMI` JSON con `{id, nome, lez, usatoDa: [id esercizio]}`), `site/template.html` (route `#schemi` = elenco; `#schema-ID` = scheda con, in fondo, gli esercizi che lo usano come link; pulsante "Schemi" accanto alla mappa), lezioni (rimando alla scheda dove lo schema compare la prima volta), `data-schemi` di tutte le scale

**Interfaces:**
- Produces: meta della scheda: prima riga `<!--schema {"id":"massimo","nome":"Massimo e minimo","lez":"06_metodo"}-->`; `schemi.load(root) -> dict[id, {nome, lez}]`. Link a un esercizio: `#NN_lezione` + ancora `ex-<data-id>` (aggiungere `id="ex-08.2.1"` in build).

- [ ] **Step 1: test** `test_schemi.py`: scheda con `lez` inesistente → errore; `check_deps` con esercizio della lezione 05 che dichiara uno schema introdotto in 09 → messaggio "schema … introdotto in 09".
- [ ] **Step 2:** Fallisce; implementare `schemi.py` e il collegamento in `check_deps`; passa.
- [ ] **Step 3:** Scrivere le schede (quando riconoscerlo, stato, inizio, passo, fine, codice, errori tipici) e il codice in `code/schemi/`; `bash code/schemi/test.sh` → tutti ok.
- [ ] **Step 4:** Annotare `data-schemi` su tutte le scale; `make check-deps` → 0.
- [ ] **Step 5:** Build e prova a mano: `#schemi` elenca le schede; `#schema-massimo` mostra gli esercizi che lo usano; i link portano all'esercizio.
- [ ] **Step 6: Commit** `"Catalogo degli schemi"`

### Task 6: Gradino 0 in ogni lezione

Da eseguire in quattro lotti indipendenti, ciascuno con il suo commit: 01-04 (con 02b), 05-09, 10-14, 15-20.

**Files:** per ogni lezione `site/ex/NN_id.html` (sezione `<h3 class="step">Gradino 0 · base base</h3>` prima del Gradino 1), `code/ex/NN_0_K.c`, `code/ex/test_NN.sh`; per 01 e 03 esercizi su carta senza codice.

- [ ] **Step 1:** 4-6 esercizi per lezione: un solo elemento nuovo per volta, programma di poche righe, metadati completi.
- [ ] **Step 2:** Aggiungere i casi al `test_NN.sh`; `bash code/ex/test_NN.sh` → TUTTI I TEST PASSATI.
- [ ] **Step 3:** `make check-syntax check-deps` → 0.
- [ ] **Step 4:** Collaudo: `python3 -I tools/novice/gate.py . NN_id 0.K soluzione` scritta **senza** guardare la soluzione ufficiale (subagente con la sola vista studente) → passa per ogni esercizio del lotto.
- [ ] **Step 5: Commit** `"Gradino 0: lezioni NN-MM"`

### Task 7: Ripasso cumulativo (lezioni 05-20)

Lotti: 05-09, 10-14, 15-20. **Files:** `site/ex/NN_id.html` (sezione `<h3 class="step">Ripasso</h3>` dopo il problema finale), `code/ex/NN_R_K.c`, `test_NN.sh`.

- [ ] **Step 1:** 2-3 esercizi per lezione che mescolano la lezione corrente con almeno una lezione precedente non adiacente; `data-usa` e `data-schemi` dichiarati; nel testo una riga "Ti servono: …" con link.
- [ ] **Step 2:** test della lezione → ok; `make check-syntax check-deps` → 0.
- [ ] **Step 3:** Collaudo con studente vincolato come nel Task 6.
- [ ] **Step 4: Commit** `"Ripasso: lezioni NN-MM"`

### Task 8: Motore della palestra

**Files:**
- Modify: `site/build.py` (legge `site/palestra/*.html`, genera `<template id="P-…">` e `PALESTRA` JSON `{id, titolo, g, lez, schemi}`), `site/template.html` (route `#palestra` e `#P.NNN`, pulsante "Palestra" in testata)
- Create: `site/palestra/000_prova.html` (esercizio di esempio, poi sostituito), `tools/novice/test_palestra.js` (Playwright)

**Interfaces:**
- Consumes: formato esercizio del Task 2 con `data-lez`; dentro l'esercizio tre blocchi `<div class="ind1">`, `<div class="ind2">`, `<details class="sol">`.
- Produces: localStorage chiavi `c89p:fatto:P.NNN` = `'1'`, `c89p:aiuto:P.NNN` = `'1'|'2'|'3'` (ultimo aiuto aperto), lette/scritte solo tramite `S`.

Vista: lista compatta (titolo, difficoltà, chip lezioni e schemi → link, segno "fatto"); filtri per lezione, schema, difficoltà, fatto/da fare; contatore "N esercizi"; nessun blocco. Pagina esercizio: testo, Prova con, pulsanti Indizio 1 → Indizio 2 → Soluzione (ognuno appare dopo il precedente), "Segna come fatto", precedente/successivo nella lista filtrata.

- [ ] **Step 1: test Playwright** (`node tools/novice/test_palestra.js dist/C89_piramide.html`): apre `#palestra` → almeno 1 voce; filtro difficoltà inesistente → testo "nessun esercizio con questi filtri"; apre `#P.000` direttamente → titolo visibile; Indizio 2 non visibile prima di Indizio 1; "Segna come fatto" + ricarica → resta fatto; con `localStorage` che lancia eccezioni (`addInitScript` che ridefinisce `Storage.prototype.getItem/setItem` per lanciare) la pagina si apre senza errori in console.
- [ ] **Step 2:** Fallisce; implementare; passa. Aggiungere al `Makefile` il target `test-ui`.
- [ ] **Step 3:** Controllare a 375 px di larghezza (schermata): niente scorrimento orizzontale.
- [ ] **Step 4: Commit** `"Palestra: motore, filtri, indizi"`

### Task 9: Contenuti della palestra (~100 esercizi)

Lotti: lezioni 02-07, 08-11, 12-15, 16-19, 20 + misti d'esame (livello F). Ogni lotto è un commit.

**Files:** `site/palestra/NNN_slug.html`, `code/palestra/NNN.c`, `code/palestra/test.sh` (stesso formato di `test_NN.sh`, legge i Prova con dal file della palestra); `Makefile`: `test` include `code/palestra/test.sh`.

- [ ] **Step 1:** Per ogni lezione 02-20 almeno 3 esercizi con difficoltà diverse; almeno un terzo del totale misto; livello F nello stile delle simulazioni della lezione 21, con la riga di fonte quando deriva da un tema reale. Indizio 1 = schema con link; Indizio 2 = stato e passo; soluzione con ragionamento prima del codice.
- [ ] **Step 2:** `bash code/palestra/test.sh` → ok; `make check-syntax check-deps` → 0.
- [ ] **Step 3:** Rimuovere `000_prova.html` nell'ultimo lotto; `make test-ui` → ok.
- [ ] **Step 4: Commit** `"Palestra: esercizi lezioni NN-MM"`

### Task 10: Pubblicazione su GitHub

**Files:**
- Create: `LICENSE` (MIT), `LICENSE-contenuti` (CC BY-SA 4.0, testo ufficiale), `.github/workflows/pages.yml` (su push a `main`: installa gcc, esegue `make all`, pubblica `dist/C89_piramide.html` come `index.html` con `actions/upload-pages-artifact` e `actions/deploy-pages`)
- Modify: `README.md` (per chi non conosce l'autore: a cosa serve, link al sito, come usarlo — mappa, gradini, schemi, palestra —, uso offline aprendo il file, comandi `make`, come contribuire, licenze in due righe), `CLAUDE.md` (nuovi strumenti, gradini 0/R, schemi, palestra, target make), riga di fonte in `site/ch/21_esame.html`

- [ ] **Step 1:** Scrivere i file. Il workflow esegue anche `make test-ui` se Playwright è disponibile, altrimenti lo salta senza fallire.
- [ ] **Step 2:** `make all` in locale → esce 0.
- [ ] **Step 3: Commit** `"Pubblicazione: README, licenze, GitHub Pages"`. La creazione del repository e il push su GitHub li fa lo studente (o si chiedono esplicitamente prima di farli).

### Task 11: Collaudo finale con lo studente vincolato

- [ ] **Step 1:** Rigenerare le viste (`make novice-views`); due subagenti con la sola vista studente risolvono, per ogni lezione, 0.1, l'ultimo esercizio del Gradino 0, F e R.1, più 20 esercizi della palestra scelti a caso (seme registrato), passando ciascuno da `gate.py`.
- [ ] **Step 2:** Esito atteso: nessun BLOCKED, nessun rifiuto per costrutti mai spiegati. Ogni problema trovato diventa una correzione con il suo commit.
- [ ] **Step 3:** Rapporto finale in `docs/superpowers/collaudo-2026.md` (tabella per lezione, esercizi provati, esito).
