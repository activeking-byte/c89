# Collaudo finale con lo studente vincolato (2026)

## Metodo

- Le viste sono state rigenerate con `make novice-views`. Ogni studente riceve solo `tools/novice/build/student/NN_*.txt`: lezione, scala con gradino 0 e ripasso, schede degli schemi, palestra fino a quella lezione, nessuna soluzione.
- Due studenti vincolati (due subagenti), uno per metà del corso: A lezioni 01-10, B lezioni 11-20. Per ogni lezione: 0.1, l'ultimo esercizio del gradino 0, F e R.1 (dove esiste). Totale 76 esercizi di lezione.
- Più 20 esercizi della palestra, scelti con `random.seed(2026)` e `random.sample` sui 101 id ordinati (P.001..P.101); i primi 10 estratti ad A, gli altri 10 a B. Estratti, in ordine: P.016, P.041, P.065, P.066, P.083, P.014, P.029, P.077, P.080, P.072, P.054, P.101, P.074, P.071, P.094, P.100, P.099, P.063, P.097, P.076.
- Ogni soluzione passa da `tools/novice/gate.py ID SOL.c`: rifiuta i costrutti mai spiegati fino a quella lezione, compila in C89 senza avvisi ed esegue i casi "Prova con".
- Assegnazioni in `.superpowers/sdd/2026-12-03-gradini-schemi-palestra/collaudo-assignments.md`; log degli studenti con le lacune, riportati qui in sintesi.
- Esito iniziale: A 42 PASS e 4 BLOCKED, B 47 PASS e 3 MANUAL, su 96 esercizi. Nessuna soluzione ha ricevuto AVVISO; un solo RIFIUTATA (`scanf` e `&` in 01.0.6, che era un esercizio su carta). Ogni lacuna è stata verificata sul sito prima di correggerla.

## Esiti per lezione

PASS = il cancello esce con 0 alla prima proposta valida. "Carta" = l'esercizio è su carta: dopo la correzione il cancello stampa "esercizio su carta: confronta con la soluzione" ed esce con 0. Tra parentesi l'esito prima delle correzioni, se diverso.

| Lezione | Esercizi provati | Esito finale |
|---|---|---|
| 01 macchina | 01.0.1, 01.0.6, 01.F.1 | tutti carta (0.6 e F.1 erano BLOCKED, 0.1 PASS dopo un secondo tentativo sul formato `a = 7`) |
| 02 programma | 02.0.1, 02.0.6, 02.F.1 | PASS; 02.F.1 corretta nel testo (arrotondamento) |
| 03 bit | 03.0.1, 03.0.6, 03.F.1 | tutti carta (0.1 e F.1 erano BLOCKED, 0.6 PASS al secondo tentativo) |
| 04 decisioni | 04.0.1, 04.0.6, 04.F.1 | PASS |
| 05 cicli | 05.0.1, 05.0.6, 05.F.1, 05.R.1 | PASS |
| 06 metodo | 06.0.1, 06.0.5, 06.F.1, 06.R.1 | PASS |
| 07 algoritmi | 07.0.1, 07.0.6, 07.F.1, 07.R.1 | PASS |
| 08 array | 08.0.1, 08.0.6, 08.F.1, 08.R.1 | PASS |
| 09 algarray | 09.0.1, 09.0.6, 09.F.1, 09.R.1 | PASS |
| 10 stringhe | 10.0.1, 10.0.6, 10.F.1, 10.R.1 | PASS; aggiunto l'esempio con `string.h` e `strcmp` |
| 11 matrici | 11.0.1, 11.0.6, 11.F.1, 11.R.1 | PASS; aggiunto il paragrafo sulle dimensioni lette |
| 12 funzioni | 12.0.1, 12.0.6, 12.F.1, 12.R.1 | PASS (12.0.6 ora carta, come 12.0.4) |
| 13 puntatori | 13.0.1, 13.0.6, 13.F.1, 13.R.1 | PASS (13.F.1 ora carta) |
| 14 parametri | 14.0.1, 14.0.6, 14.F.1, 14.R.1 | PASS; 14.F.1 corretta (ND, valore assoluto) |
| 15 struct | 15.0.1, 15.0.6, 15.F.1, 15.R.1 | PASS |
| 16 ricorsione | 16.0.1, 16.0.5, 16.F.1, 16.R.1 | PASS (16.0.1 ora carta) |
| 17 progric | 17.0.1, 17.0.6, 17.F.1, 17.R.1 | PASS (17.0.1 ora carta); aggiunto il suggerimento a 17.F.1 |
| 18 dinamica | 18.0.1, 18.0.6, 18.F.1, 18.R.1 | 18.0.1 e 18.0.6 carta (erano MANUAL); 18.F.1 PASS con testo corretto |
| 19 liste | 19.0.1, 19.0.6, 19.F.1, 19.R.1 | PASS |
| 20 file | 20.0.1, 20.0.7, 20.F.1, 20.R.1 | PASS; 20.0.7 resta SALTATO dal cancello (file binario, verifica a mano) |
| Palestra A | P.016, P.014, P.029, P.041, P.065, P.066, P.072, P.077, P.080, P.083 | PASS (tutte) |
| Palestra B | P.054, P.101, P.074, P.071, P.094, P.100, P.099, P.063, P.097, P.076 | PASS (tutte) |

Dopo le correzioni sono stati rieseguiti sulle soluzioni degli studenti: 02.F.1, 10.0.6, 10.R.1, 11.F.1, 12.0.1, 14.F.1, 17.F.1, 18.F.1, 19.0.6, 20.0.7, 20.F.1, P.077, P.080, P.099, P.101 (tutti exit 0) e i casi su carta di 01, 03, 12, 13, 16, 17, 18 (exit 0). Cancello sulle 475 soluzioni ufficiali di `code/ex` e `code/palestra`: exit 0 per tutte. `make all` esce con 0 e `make test-ui` passa.

## Lacune trovate e come sono state risolte

### Strumenti (gruppo A): commit 3fbb90c

Gli esercizi su carta o al terminale (62 prima della correzione) hanno righe "Prova con" che non sono ingresso e uscita di un programma, ma il cancello le trattava come casi: 01.0.6, 01.F.1, 03.0.1, 03.F.1 risultavano BLOCKED, 18.0.1 e 18.0.6 MANUAL, e 13.F.1, 16.0.1, 17.0.1 si superavano solo consegnando il programma già dato.

- Verifica di 03.0.1: i tre casi `2^5 → 32`, `2^0 → 1`, `2^8 → 256` hanno nell'HTML un `<sup>` che exmeta rimuove, quindi l'ingresso appariva come `25`, `20`, `28`. Sono righe di una tabella su carta, non tre uscite dello stesso ingresso: stesso difetto, stessa correzione.
- Scelta del segno: un attributo esplicito `data-carta="1"` sul `div.ex`, perché "nessun codice nella soluzione" non basta a decidere (alcuni esercizi hanno il programma dato nel testo) e il tipo di esercizio non coincide con la lezione (13, 16, 17, 18 mescolano carta e programmi). Aggiunto a 62 esercizi: tutta la 01, tutta la 03, tutta la 02b, 12.0.4, 12.0.6, 13.0.2, 13.0.3, 13.1.2, 13.F.1, 16.0.1, 17.0.1, 17.0.4, 18.0.1, 18.0.6, 18.1.3, 18.1.4, 18.2.4.
- `exmeta.load` espone `carta`; `exmeta.py` esce con 1 se un esercizio non ha codice nella soluzione e non è marcato (così un nuovo esercizio su carta non viene dimenticato).
- `gate.py`: per un esercizio su carta salta il controllo dei costrutti e i casi, compila in C89 il `.c` se c'è (exit 3 se non compila), stampa "esercizio su carta: confronta con la soluzione" ed esce con 0; accetta anche un `.txt` o un file assente.
- Documentato in `site/SPEC_esercizi.md` (sezione Metadati). Test unitari in `test_gate.py` (casi non eseguiti, `.txt`, `.c` che non compila, riga di comando senza controllo dei costrutti) e `test_exmeta.py` (attributo e controllo).
- Risolve anche, perché erano effetti dello stesso difetto: il formato `'0'` con apici di 03.0.6, il formato `a = 7` contro `a=%d` della lezione 01 (la notazione `a = 7` è lo stato su carta, non un output) e il rifiuto di `scanf` in 01.0.6.

### Contenuti (gruppo B)

| Lacuna | Verifica | Correzione | Commit |
|---|---|---|---|
| 02.F.1: arrotondamento a centesimi e inesattezza di `0.29 * 100` | `0.29 * 100` vale 28,999999999999996 e il cast dà 28; la lezione 02 non lo diceva e il rinvio a 3.2 era solo nella soluzione | paragrafo in lezione 02 (somma di 0,5 prima del troncamento, decimali inesatti); suggerimento di 02.F.1 corretto; il commento nel codice citava 3.85, che in `double` è esatto, e ora cita 0.29 | 053a6cf |
| `#include <string.h>` e `strcmp(W, "fine")` mai mostrati | confermato: solo la tabella nominava string.h | esempio completo in lezione 10, compilato in C89 senza avvisi | 053a6cf |
| "già scritti": che cosa consegna lo studente | confermato: non detto né nelle scale né nella palestra | frase nell'introduzione delle scale 12-17 e 19 (copia il testo fornito, aggiungi gli `#include`, scrivi la parte richiesta prima di chi la usa) e nell'introduzione della palestra (programma completo in un solo file; il codice "già scritto" non è riportato, va rifatto come nelle lezioni) | 3427445 |
| Matrici con dimensioni lette (11.F.1, 11.R.1) | la lezione 08 vieta variabili come dimensioni e la 11 non diceva che fare | paragrafo in lezione 11: dimensioni massime e uso delle prime r righe e c colonne | 3427445 |
| 14.F.1: matrice da 3,6 MB | la soluzione ufficiale usa `ND` = 100; nessuna lezione insegna pila e `static` per questo; 3,6 MB sulla pila non sono comunque un errore su Linux | il testo chiede `ND` = 100 per le prove e dizionari di al più 100 parole (il valore d'esame è dichiarato) | 3427445 |
| Valore assoluto (14.F.1, P.101) | nessuna lezione lo insegna; le soluzioni usano `if (d < 0) d = -d;` | indicato nel testo di 14.F.1 e nell'indizio 2 di P.101 | 3427445 |
| 17.F.1: indizio criptico | "restituisce il valore che essa stessa ha letto" senza dire come si usa | aggiunto un suggerimento (n, m restituito dalla chiamata successiva, confronto dopo la chiamata) | 3427445 |
| 18.F.1: NULL per un parametro array | la tabella della lezione 14 dà `int *V` come equivalente di `int V[]` | richiamo nel testo che `int C[]` è un puntatore e si confronta con NULL | 3427445 |
| 20.0.7: come si crea `valore.bin` | confermato | "crea prima valore.bin con il programma di 0.6" | 3427445 |
| 20.F.1: nomi e formato | `Input`, `Pesanti`, `Leggeri` senza estensione; "come in 3.1" riguarda un formato diverso | nomi dichiarati, formato descritto (parola di al più 19 caratteri e reale), file unico | 3427445 |
| F1/F2 nelle lezioni 15 e 17 | il sito mostra `F1` e `F2`; la confusione era nella notazione `NN.F.1` dell'assegnazione | nessuna modifica: la corrispondenza è già in SPEC (F1 = NN.F.1, F2 = NN.F.2) | non necessario |

### Non sono problemi (gruppo C)

- La palestra estratta a caso richiede lezioni fino alla 20: è atteso, il campione è casuale e la palestra è senza blocchi.
- La forma del comando in `assign.md` (`--root . sol/...`) è accettata dal cancello.

## Ciò che resta aperto

- 20.0.7, 20.2.3 e 20.3.2 (`data-bin="1"`) restano SALTATI dal cancello: richiedono un file binario preesistente, prodotto dagli esercizi indicati nel testo. Si verificano a mano. Gli altri esercizi che nominano file `.bin` (per esempio P.086, 20.1.5) sono eseguiti.
- `check.py` segnala ancora 17 feature PARZIALE (usate in un esempio prima della lezione che le spiega, per lo più nelle tracce della lezione 1 e nel codice delle lezioni 2, 10, 12, 15, 18 e 20; elenco in `tools/novice/build/report_check.md`, che `make check-syntax` rigenera): sono note e non bloccanti, non vanno confuse con le voci MAI/DOPO, che sono 0.
- Lacune minori segnalate dagli studenti e non corrette perché risolvibili con il testo già presente o perché il rimedio sarebbe un'altra lezione: l'idioma "stampa senza spazio finale" (08.F.1) non compare negli esempi; la gestione degli estremi della finestra di tre valori in 06.F.1 è solo in prosa; la ricorrenza di 16.0.5 va ricavata dalla descrizione; `scanf("%10s", M[i])` su una riga di matrice di caratteri (P.094) e `stdin` in `fgets` (P.099) sono dedotti da esempi vicini; i caratteri accentati nelle stringhe di `printf` (P.094) funzionano ma non sono commentati; la dichiarazione di un secondo `FILE *` in 20.F.1 richiede di metterla in cima, come per ogni dichiarazione in C89.
- Il numero di costrutti "ammessi ma mai spiegati" segnalato dall'audit (33 righe) non è cambiato: sono falsi positivi noti.
- Collaudo svolto su 96 esercizi di 529 (palestra compresa); le lezioni sono tutte coperte da quattro o cinque esercizi ciascuna, non da tutti.
