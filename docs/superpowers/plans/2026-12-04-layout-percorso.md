# Layout a percorso: piano di implementazione

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** riorganizzare l'interfaccia del sito come percorso a tappe (home, lezione in 3 tappe, schemi, palestra), con contrasto alto e animazioni leggere, senza toccare i contenuti.

**Architecture:**
- `site/build.py` divide ogni lezione in tre blocchi, `capire`, `vedere` e `allenarsi`, e li emette nel `<template>` della lezione come `<section data-tappa="...">`.
- `site/template.html` (CSS e JS) mostra una tappa alla volta, con scrollspy, barra delle tappe e home a percorso.
- I test Playwright verificano route, navigazione e larghezza 375 px.

**Tech Stack:** Python 3 (standard library), HTML/CSS/JS senza dipendenze, Playwright per i test UI.

**Spec:** `docs/superpowers/specs/2026-12-04-layout-percorso-design.md`

## Global Constraints

- Il risultato è un unico file `dist/C89_piramide.html`: nessuna risorsa esterna a runtime, nessun font esterno.
- Le route esistenti restano valide: `#<lezione>`, `#<lezione>/ex-<ID>`, `#schemi`, `#schema-<ID>`, `#palestra`, `#P.NNN`, `#mappa`. A queste si aggiungono `#<lezione>/capire`, `#<lezione>/vedere`, `#<lezione>/allenarsi`.
- Tutto il salvataggio passa da `S`. Le chiavi esistenti sono `c89v2:<id>`, `c89p:fatto:`, `c89p:aiuto:`; la nuova è `c89v2:tappa:<id>`.
- Al massimo due "Avanti" per lezione. Nessun blocco sulle lezioni.
- Palette:

  | Elemento | Colore |
  |---|---|
  | fondo | #141821 |
  | superfici | #1c2230 / #252c3c |
  | testo | #fff |
  | testo secondario | #d5d9e1 |
  | "sei qui" | #ffcc33 |
  | "fatto" | #3ddc84 |
- Tutte le animazioni sono disattivate sotto `prefers-reduced-motion: reduce`.
- A 375 px non c'è scorrimento orizzontale.
- `make all` e `make test-ui` restano verdi.
- I commit sono in italiano, senza righe di attribuzione, con autore `activeking-byte <activeking-byte@users.noreply.github.com>`.

## Review Focus

- **Lezione senza traccia (01, 02b) o senza scala (21):** la tappa vuota non compare, né nella barra né come "Avanti".
- **Deep link `#lezione/ex-ID` alla prima apertura:** si apre la tappa 3, il gradino che contiene l'esercizio viene aperto e l'esercizio è visibile.
- **localStorage che lancia eccezioni:** la home e le tappe funzionano lo stesso, con lo stato in memoria.
- **Tutte le lezioni fatte:** "Continua da qui" non si rompe e propone l'esame o il ripasso.
- **Link interni:** lo scan di tutti gli `href="#..."` e `data-go` dà 0 link rotti, anche dentro le tappe nascoste.

---

### Task 1: build divide le lezioni in tappe

**Files:**
- Modify: `site/build.py`
- Modify: `site/schemi/*.html`, per aggiungere il campo `"cosa"` nell'intestazione `<!--schema ...-->`
- Test: `tools/novice/test_tappe.py`

**Interfaces:**
- Produces: `split_tappe(html: str) -> dict[str, str]`, con chiavi `capire`, `vedere`, `allenarsi`. I valori sono stringhe, eventualmente vuote. Il contenuto viene diviso così:

  | Contenuto | Tappa |
  |---|---|
  | dalla scala inserita in poi (il primo `<h3 class="step">`, o `<h2>Esercizi</h2>`) | `allenarsi` |
  | le sezioni `<h2>` che contengono `<!--trace:`, più la sezione `<h2>Verifica` | `vedere` |
  | tutto il resto | `capire` |
  | il primo `<div class="sum">…</div>` | spostato in fondo a `vedere`, oppure a `capire` se `vedere` è vuota |

  Il marcatore esplicito `<!--tappa:N-->` in una sezione prevale sulla regola.
- Produces: il template della lezione contiene `<section data-tappa="capire|vedere|allenarsi">…</section>`, solo per le tappe non vuote. In `allenarsi` ogni gradino è racchiuso in `<details class="gr" open?>` con `<summary>` uguale al testo del suo `h3.step`.
- Produces: il JSON `SCHEMI` ha in più il campo `cosa: str`.

- [ ] **Step 1:** Scrivere i test in `test_tappe.py`:
  - `test_lezione_con_traccia`: per 08_array, `vedere` contiene `trace:` e `Verifica`, `allenarsi` contiene `Gradino 0`, `capire` contiene `Idea chiave` o il primo `<h2>`.
  - `test_lezione_senza_traccia`: per 01_macchina, `vedere` contiene solo la sintesi oppure è vuota secondo la regola, e nessuna eccezione.
  - `test_21_senza_allenarsi`: `allenarsi == ""`.
  - `test_nessun_contenuto_perso`: per ogni lezione, il testo concatenato delle tre tappe, senza i tag, è uguale al testo della lezione con la scala.
  - `test_schemi_cosa`: tutte e 20 le schede hanno `cosa` non vuoto e di al massimo 10 parole.
- [ ] **Step 2:** Eseguire `python3 -I -m unittest discover -s tools/novice -p 'test_tappe.py'`. Esito atteso: FAIL.
- [ ] **Step 3:** Implementare `split_tappe` e l'emissione delle `<section>`. Scrivere le 20 frasi `cosa`, ciascuna una frase concreta su cosa fa lo schema, per esempio "Contare quanti dati rispettano una condizione".
- [ ] **Step 4:** I test passano e `make all` esce con 0.
- [ ] **Step 5:** Commit "Build: lezioni divise in tre tappe, campo cosa negli schemi".

### Task 2: interfaccia (home a percorso, lezione a tappe, schemi, palestra, contrasto, animazioni)

**Files:**
- Modify: `site/template.html`
- Test: `tools/novice/test_palestra.js`, esteso; si può rinominare in `test_ui.js` aggiornando il Makefile

**Interfaces:**
- Consumes: le `<section data-tappa>` e il campo `SCHEMI[].cosa` del Task 1.
- Produces: le route `#<id>/capire|vedere|allenarsi`. `#<id>` da solo apre la tappa salvata in `c89v2:tappa:<id>`, altrimenti la prima presente.

La vista va costruita come nella bozza https://claude.ai/artifact/L54muiEobfJry2B1GE5oud e come descrive la spec.

**Barra in alto:** Percorso, Schemi, Palestra, più "N di 22 lezioni" con la barra di avanzamento.

**Home:**
- un blocco "Prossima tappa" con il pulsante "Continua da qui →";
- tre riquadri: Schemi, Palestra, Esame (lezione 21);
- il percorso verticale con le lezioni raggruppate per livello, dal livello 1 in alto.

**Lezione:**
- barra laterale sticky con le tappe presenti e le sezioni `h2`/`h3.step` della tappa corrente, con scrollspy tramite IntersectionObserver;
- un pulsante "Avanti: <Tappa> →" in fondo a ogni tappa tranne l'ultima;
- in fondo all'ultima tappa, "Lezione completata · vai alla prossima →": imposta `c89v2:<id>` e va alla prossima lezione non fatta.

**Telefono (< 760 px):** la barra laterale diventa una striscia orizzontale sticky con le sole tappe.

**Schemi:**
- un riquadro "A cosa servono" con il testo della bozza;
- le righe raggruppate per lezione, ognuna con nome, `cosa` e "N esercizi".

**Palestra:**
- l'introduzione scende a 2 righe;
- il resto dell'introduzione va in `<details><summary>Come funziona</summary>`.

**Animazioni:** la tappa "sei qui" pulsa, la barra di avanzamento cresce, le schede si sollevano al passaggio del mouse, i contenuti entrano in dissolvenza.

- [ ] **Step 1:** Aggiungere i test a `test_palestra.js`:
  - `#array/vedere` mostra solo `section[data-tappa=vedere]`.
  - `#array` alla prima visita apre `capire`.
  - Cliccare "Avanti" porta a `vedere`; un secondo clic porta ad `allenarsi`.
  - "Lezione completata" porta a `#array`+1 o alla prossima non fatta, e il contatore passa da 0 a 1.
  - Ricaricando la home, "Continua da qui" punta alla lezione successiva.
  - Dopo aver aperto `#bit/vedere` e averla lasciata, "Continua da qui" (se `bit` non è fatta) riapre `vedere`.
  - `#array/ex-08.2.1` al primo caricamento apre `allenarsi` con il `details` dell'esercizio aperto, e l'elemento `#ex-08.2.1` è nel viewport.
  - `#esame` non ha la tappa `allenarsi` e non mostra "Avanti" verso di essa.
  - Con localStorage che lancia eccezioni, home e tappe si aprono senza errori in console.
  - Lo scan di tutti gli `href="#..."` e `data-go` dà 0 link rotti.
  - A 375 px `scrollWidth <= 375` su home, `#array/capire`, `#array/allenarsi`, `#schemi` e `#palestra`.
- [ ] **Step 2:** Eseguire `make test-ui`. Esito atteso: FAIL sui test nuovi.
- [ ] **Step 3:** Implementare il CSS e il JS nel template. Riscrivere la palette con le variabili della spec e rimuovere i grigi a basso contrasto.
- [ ] **Step 4:** Verificare che `make test-ui` e `make all` escano con 0.
- [ ] **Step 5:** Fare gli screenshot a 1280 px e a 375 px di home, lezione (tutte e 3 le tappe), schemi e palestra, e guardarli. Controllare a mano che lo scrollspy evidenzi la sezione visibile.
- [ ] **Step 6:** Commit "Interfaccia: percorso a tappe".

### Task 3: README e documentazione

**Files:**
- Modify: `README.md` (sezione "Come si usa" con percorso e tappe; link al sito `https://activeking-byte.github.io/c89/` al posto del segnaposto), `CLAUDE.md` (marcatore `<!--tappa:N-->`, campo `cosa` degli schemi, nuove route)

- [ ] **Step 1:** Aggiornare i testi.
- [ ] **Step 2:** `make all` esce con 0.
- [ ] **Step 3:** Commit "Documentazione: layout a percorso".
