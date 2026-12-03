# C89 a piramide: gradini completi, schemi, palestra e pubblicazione

Data: 2026-12-03. Progetto: `c89-piramide` (pagina di studio per Fondamenti di Informatica, Politecnico di
Milano, ANSI C89, esame scritto su carta). Leggere prima `CLAUDE.md` e `site/SPEC_esercizi.md`: le regole
lì restano valide e questo documento le estende.

## Perché

Lo studente vuole pubblicare il progetto su GitHub per amici **dello stesso corso** (stesso esame su carta).
Deve funzionare per chi programma da un mese: la padronanza nasce dal sentirsi sicuri sugli esercizi
elementari di ogni argomento e dal riconoscere gli schemi logici che si ripetono e "salvano" all'esame.
Ogni argomento nuovo deve aggiungere sicurezza su quelli vecchi, non farli dimenticare.

Un test eseguito il 2026-12-03 (agente "principiante" più controllo meccanico con studente vincolato; strumenti
in `tools/novice/`, vedi sotto) ha mostrato che il materiale basta per risolvere gli esercizi, ma con
lacune sintattiche (costrutti copiati dagli esempi e mai spiegati) e senza un posto dove gli schemi siano
raccolti.

## Obiettivi

1. **Gradini completi in ogni lezione**: Gradino 0 (base base) → 1 → 2 → 3 → problema finale → Ripasso.
2. **Ripasso cumulativo**: esercizi che mescolano argomenti precedenti usando solo ciò su cui lo studente
   si è già allenato.
3. **Schemi con un nome**: un catalogo di schemi di soluzione ricorrenti, ciascuno con una scheda e
   l'elenco degli esercizi che lo usano.
4. **Palestra**: una pagina a parte con un paniere di circa 100 esercizi nuovi, filtrabili, con indizi
   a strati e soluzione, stato fatto/da fare.
5. **Lacune chiuse**: ogni costrutto usato è spiegato prima (o nella stessa lezione).
6. **Pubblicabile**: README per chi non conosce l'autore, sito su GitHub Pages, licenza.

## Non obiettivi

Compilatore online, account o sincronizzazione tra dispositivi, versione in inglese, contenuti per corsi
diversi da questo.

## Anti-obiettivi (fallimento anche se "funziona")

- Un esercizio che richiede qualcosa su cui lo studente non si è allenato (sintassi non spiegata, schema
  mai visto, esercizio prerequisito inesistente o successivo).
- Testi vaghi in cui ci si perde: ogni testo dice cosa si legge, in che formato, cosa si stampa, i casi limite,
  con un esempio (già regola di `SPEC_esercizi.md`).
- Pagina che sommerge: chi apre una lezione deve capire subito da dove partire.
- Blocchi o percorsi obbligati nella palestra: ognuno parte da dove si sente sicuro.
- Tono scherzoso, frasi ad effetto, elenchi puntati nella prosa delle lezioni (regole già in `CLAUDE.md`).

## Approcci considerati

- **A. Tutto dentro le lezioni** (gradino 0 e ripasso aggiunti a ogni lezione, schemi come pagina della
  piramide). Riusa `build.py`, test, stile; un solo file su GitHub Pages. Limite: pagina più grande, ripasso
  per schema scomodo.
- **B. A + Palestra**: vista separata con tutti gli esercizi filtrabili e progressi nel browser.
- **C. Rifare il sito con un generatore statico (MkDocs).** Scartato: obbliga a riscrivere mappa a piramide,
  stepper delle tracce e quiz.

**Scelta dello studente: A per le lezioni, più la palestra di B, ma con esercizi propri (non la raccolta
di quelli delle lezioni).** I gradini nelle lezioni restano il percorso principale; la palestra è a parte.

## Decisioni prese con lo studente

- Gradino 0 sotto l'attuale gradino 1: una sola cosa nuova per volta, programmi brevi.
- Esercizi di ripasso che coprono più gradini/argomenti, purché tutto ciò che serve sia già stato allenato.
- Palestra: pagina dedicata, ~100 esercizi **nuovi**, lista selezionabile, si possono svolgere o no, indizi
  e soluzione.
- Palestra **senza blocchi**: si parte da dove si vuole; ogni esercizio mostra le competenze che richiede
  (lezioni e schemi, come link) così chi è in difficoltà sa dove tornare.
- Pubblico: amici dello stesso corso; esame su carta e materiale del corso restano al centro.

## Il progetto

### 1. Metadati degli esercizi (base di tutto il resto)

Ogni `<div class="ex">` (lezioni e palestra) porta attributi:

```html
<div class="ex" data-id="08.2.1" data-g="2" data-schemi="massimo,scansione" data-usa="08.1.1,08.1.3">
```

- `data-id`: `LEZ.G.K` per le lezioni (`G` = 0,1,2,3,F,R), `P.NNN` per la palestra.
- `data-g`: gradino (0,1,2,3,F,R); nella palestra la difficoltà usa la stessa scala 0-3 più F (livello esame).
- `data-schemi`: id degli schemi usati (vedi §3).
- `data-usa`: esercizi su cui si appoggia esplicitamente (solo lezioni; il testo li cita già a parole,
  "parti da 1.2").
- Palestra in più: `data-lez="05,08"` = lezioni di cui servono i contenuti.

Le scale esistenti vanno annotate con questi attributi (i riferimenti testuali "parti da 1.2" già presenti
danno `data-usa`).

### 2. Gradino 0 e Ripasso nelle lezioni

- **Gradino 0 · base base** (4-6 esercizi), prima del Gradino 1: ogni esercizio introduce un solo elemento
  della lezione in un programma di poche righe (es. lezione 05: stampare 1..5 con un `for` fisso; stessa cosa
  con `while`; contare fino a n letto). Il Gradino 1 attuale resta com'è.
- **Ripasso** (2-3 esercizi), dopo il problema finale, dalla lezione 05 in poi: mescola la lezione corrente con
  almeno una lezione precedente non adiacente; dichiara `data-usa` e `data-schemi`.
- Lezioni su carta (01, 03): Gradino 0 su carta; Ripasso solo dove ha senso.
- Formato, "Prova con", soluzione con ragionamento prima del codice, file `code/ex/NN_G_K.c` e
  `code/ex/test_NN.sh`: come `SPEC_esercizi.md` (estendere la specifica con G = 0 e R).

### 3. Catalogo degli schemi

- Nuovo file per schema in `site/schemi/ID.html` con meta (`id`, `nome`, `lez` = lezione in cui viene
  introdotto). Scheda breve: quando riconoscerlo (la frase del testo d'esame che lo tradisce), stato,
  inizializzazione, passo, fine, codice tipo (snippet verificato in `code/schemi/`), errori tipici.
  Sotto, generato in build: elenco degli esercizi (lezioni e palestra) che lo usano.
- Partenza suggerita (il costruttore la consolida leggendo le lezioni, specialmente 06, 07, 09, 11, 16, 17):
  contatore, accumulatore, massimo/minimo, lettura fino a terminatore, flag "esiste/per ogni", confronto
  con il precedente, scambio, scansione con due indici, ricerca lineare, ricerca binaria, ordinamento per
  selezione, fusione, scansione di matrice per righe/colonne/diagonale, caso base + passo ricorsivo,
  parametro di accumulo nella ricorsione, scorrimento di lista, inserimento/cancellazione in lista,
  lettura di file fino a EOF. Obiettivo 15-20 schemi; ognuno introdotto in una lezione precisa.
- Nelle lezioni, dove uno schema compare la prima volta, un rimando breve alla sua scheda.
- Nella mappa a piramide: voce "Schemi" accanto alla mappa (non un livello della piramide).

### 4. Palestra

- Route `#palestra` nella stessa pagina (un unico file resta l'obiettivo per Pages e per l'uso offline).
- Sorgenti: `site/palestra/NNN_slug.html`, un esercizio per file, con i metadati del §1.
  Soluzioni in `code/palestra/NNN.c`, test in `code/palestra/test.sh`.
- ~100 esercizi distribuiti su tutte le lezioni 02-20; per ogni lezione almeno 3, con difficoltà da 0 a F;
  almeno un terzo misti (più lezioni). Livello F = tema d'esame, stile delle simulazioni della lezione 21.
- Vista: lista compatta (titolo, difficoltà, chip delle lezioni e degli schemi richiesti, stato). Filtri:
  lezione, schema, difficoltà, fatto/da fare. Nessun blocco. Clic su un chip di lezione o di schema apre
  quella lezione/scheda.
- Ogni esercizio: testo, "Prova con", poi tre pulsanti in sequenza: **Indizio 1** (quale schema, con
  link), **Indizio 2** (stato e passo: variabili e cosa succede a ogni giro), **Soluzione** (ragionamento
  poi codice). Stato fatto/da fare e indizi usati salvati in localStorage (oggetto `S` già presente in
  `template.html`; tutte le letture/scritture protette da try/catch come già avviene).

### 5. Chiudere le lacune trovate dal test

Dal rapporto del 2026-12-03 (dettaglio in `tools/novice/report_check.md`):
`#include`/`stdio.h`/`return 0` (spiegare in 02), `%` (spiegarlo nella 02), `++ -- += -=` (05), `default` (04), `sizeof` usato nella 15 prima della 18,
`stdlib.h` e `malloc(n * sizeof(T))` come array (18), `%ld` e `\"` (20), `scanf("%d", &V[i])` (08),
ordine del laboratorio (diventa 02b, vedi "Decisioni dopo la revisione"),
nota della 09 in contraddizione col codice (pari/dispari), rimandi ad appunti/slide/numeri di lezione del
corso esterno (06, 07, 09, 10, 16, 17, 21: tradurre nei numeri di questo sito o togliere),
problemi finali di 06, 07, 11 che ricalcano l'esempio svolto, commento che dà la risposta in 13.

### 6. Verifica (estende `make all`)

- Portare in `tools/novice/` gli strumenti già scritti (`ctok.py`, `extract.py`, `prose.py`,
  `student_view.py`, `dictionary.py`, `check.py`, `gate.py`, `explained_*.json`, `vocab.json`) oggi in
  `/tmp/.../scratchpad/tool/` (copiarli nel progetto all'inizio del lavoro).
- `make check-deps` (nuovo): per ogni esercizio, (a) `data-usa` punta a esercizi esistenti e precedenti
  nell'ordine di pagina; (b) ogni schema in `data-schemi` è introdotto in una lezione ≤ di quella
  dell'esercizio (nella palestra: ≤ della massima in `data-lez`); (c) il codice della soluzione passa
  `gate.py` rispetto alla lezione (palestra: la massima in `data-lez`) senza rifiuti.
- `make check-syntax`: `check.py` senza voci "MAI"/"DOPO" nel codice (le "PARZIALE" vanno rese complete).
  Quando si aggiungono spiegazioni, aggiornare `explained_*.json` con citazioni vere (lo script le verifica).
- Tutte le soluzioni nuove: `gcc -std=c89 -pedantic -Wall -Wextra -Werror` e casi "Prova con" esatti.
- Collaudo finale: rieseguire lo studente vincolato (`gate.py`) su Gradino 0 e Ripasso di ogni lezione e su
  un campione di 20 esercizi della palestra.

### 7. Pubblicazione su GitHub

- README per chi non conosce l'autore: a cosa serve, come si usa (link al sito Pages, poi "parti dalla
  mappa, segui i gradini, la palestra per allenarti"), come si compila in locale, come contribuire.
- GitHub Pages: pubblicare `dist/C89_piramide.html` come `index.html` (workflow che esegue `make build`
  oppure cartella `docs/` aggiornata da `make`). Scelta lasciata al costruttore.
- Licenze: vedi "Decisioni dopo la revisione".

## Lasciato al costruttore

Elenco definitivo degli schemi; testi degli esercizi; aspetto grafico della palestra (coerente con
`template.html`, tema scuro); ordine di esecuzione dei lavori, purché §1 e §6 (metadati e controlli)
vengano prima dei contenuti nuovi; meccanismo di pubblicazione su Pages.

## Decisioni dopo la revisione

- **Visibilità**: repository **pubblico**, sito su GitHub Pages aperto a chiunque abbia il link. I temi
  d'esame e le simulazioni restano com'erano, perché sono già pubblici. Accanto a essi (lezione 21 e
  palestra, se se ne riusano) va una riga di fonte: "testi d'esame del corso di Fondamenti di Informatica,
  Politecnico di Milano".
- **Licenze** (scelta di Claude; lo studente non aveva preferenze): MIT per codice C, script e
  `template.html` (`LICENSE`); CC BY-SA 4.0 per i testi delle lezioni, gli esercizi e le schede
  (`LICENSE-contenuti`). Il README spiega la divisione in due righe.
- **Laboratorio** (scelta di Claude): `03b_lab` diventa `02b_lab` e va subito dopo la 02; la 02 dice che gli
  esercizi si compilano dopo il laboratorio. Aggiornare i `req` delle lezioni che dipendevano dalla 03b e
  l'ordine in tutti gli strumenti. Va fatto **prima** di costruire i controlli del §6.
- **`%`** (scelta di Claude): spiegato nella lezione 02, non tolto dagli esercizi.
