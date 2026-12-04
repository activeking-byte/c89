# Layout a percorso: design

## Perché

Lo studente (anche al primo mese di programmazione) trova il sito dispersivo:

- non capisce a cosa serve ogni cosa;
- la mappa parte dall'ultima lezione;
- le lezioni sono un'unica pagina lunghissima;
- la pagina degli schemi è una griglia fitta, grigio su nero.

L'obiettivo è che in ogni momento lo studente veda tre cose:

- dove si trova;
- cosa ha già fatto;
- qual è il prossimo passo.

Le informazioni devono essere concise. Qualche animazione leggera dà vita alla pagina.

## Obiettivi

- **Home come percorso a tappe**, sul modello di una linea della metro.
  - Un blocco grande "Prossima tappa: <lezione> → Continua da qui".
  - Sotto, tre riquadri di una riga: Schemi, Palestra, Esame.
  - Accanto, il percorso verticale dalla lezione 1 in alto in giù, raggruppato per livello. Il colore delle tappe:

    | Stato | Colore | Etichetta |
    |---|---|---|
    | Fatta | verde | — |
    | Attuale | giallo, pulsante | "sei qui" |
    | Da fare | neutro | minuti stimati |
- **Lezione in tre tappe:**
  - **1 Capire**: idea chiave e teoria.
  - **2 Vedere**: esempio passo passo e verifica.
  - **3 Allenarsi**: gradino 0, gradini 1-3, finale, ripasso.

  Regole:
  - Ogni tappa è una vista separata; dentro la tappa si scorre normalmente.
  - In fondo alla tappa c'è un solo pulsante: "Avanti: <tappa successiva> →".
  - Una barra laterale elenca le tappe e le sezioni della tappa corrente e si aggiorna da sola durante lo scorrimento (scrollspy).
  - Nella tappa 3 ogni gradino è un blocco richiudibile.
- **Barra in alto unica**: Percorso, Schemi, Palestra, più "N di 22 lezioni" con la barra di avanzamento. Sparisce la riga di pulsanti duplicata nella home.
- **Schemi**:
  - riquadro "A cosa servono" di due righe;
  - righe raggruppate per lezione, ciascuna con il nome, una frase su cosa fa e il numero di esercizi che lo usano.
- **Palestra**:
  - introduzione al massimo di 2 righe; le istruzioni lunghe vanno in un `<details>` "Come funziona";
  - lista più compatta.
- **Contrasto**: tema scuro mantenuto. Il testo secondario passa da grigio scuro a un grigio chiaro con rapporto di contrasto ≥ 7:1 sullo sfondo; il testo principale è bianco pieno.
- **Animazioni leggere**:
  - tappa attuale che pulsa;
  - barra di avanzamento che si riempie;
  - schede che si sollevano al passaggio del mouse;
  - contenuti che entrano in dissolvenza.

  Tutte si disattivano con `prefers-reduced-motion`.

## Non obiettivi

- Nessuna modifica ai contenuti delle lezioni, degli esercizi o della palestra, salvo i marcatori necessari per dividere le tappe.
- Niente tema chiaro.
- Niente blocchi sulle lezioni: tutto resta apribile.

## Anti-obiettivi (fallimento anche se funziona)

- Più di due clic "Avanti" per lezione.
- Una tappa che torna a essere un muro lungo come la lezione di oggi.
- Animazioni che distraggono dal testo o rallentano il telefono.
- Link interni rotti: oggi ce ne sono 405, tutti funzionanti.

## Vincoli

- Il sito resta un unico file HTML generato da `site/build.py` + `site/template.html`, senza dipendenze esterne a runtime.
- Le route esistenti continuano a funzionare:
  - `#lezione`
  - `#lezione/ex-ID`, che deve aprire la tappa 3 e scorrere all'esercizio
  - `#schemi`
  - `#schema-ID`
  - `#palestra`
  - `#P.NNN`
- Nuove route: `#lezione/capire`, `#lezione/vedere`, `#lezione/allenarsi`.
- Il salvataggio passa solo da `S` (chiavi esistenti `c89v2:`, `c89p:`).
- Ogni pagina funziona a 375 px senza scorrimento orizzontale.
- `make all` e `make test-ui` devono restare verdi. `test_palestra.js` va esteso alle nuove viste.

## Approcci considerati

- **Una parte per volta**, circa 8 schermate per lezione con "Avanti". Scartato: troppi clic (richiesta esplicita dello studente).
- **Pagina unica con sezioni richiudibili.** Scartato: chi apre tutto torna alla pagina lunga, e il percorso guidato si sente poco.
- **Tre tappe per lezione.** Scelto dallo studente: separa lo studio dall'esercizio con solo due passaggi.

## Decisioni prese insieme

- Direzione "percorso a tappe", come la bozza https://claude.ai/artifact/L54muiEobfJry2B1GE5oud.
- Lezione in tre tappe (approccio A).

## Dopo il controllo del costruttore (mie scelte, correggibili)

- **Tappa 3 = la scala di esercizi.**
  - La scala è il file `site/ex/NN_*.html` che `build.py` inserisce al posto di `<h2>Esercizi</h2>` o prima di `<div class="sum">`. In 20_file la scala è già nella lezione.
  - I blocchi richiudibili sono i gradini, delimitati dai `<h3 class="step">` già presenti: Gradino 0, 1, 2, 3, finale, Ripasso.
  - Anche 18_dinamica ha la tappa 3, perché la scala viene inserita prima della sintesi.
  - 21_esame non ha la tappa 3.
- **"In sintesi"**: va alla fine della tappa 2 come ripasso prima di allenarsi. Si usa il primo `<div class="sum">`. Se una lezione non lo ha, la tappa resta com'è.
- **Ultima tappa**:
  - Il pulsante in fondo è "Lezione completata · vai alla prossima →". Segna la lezione come fatta e apre la tappa 1 della lezione successiva consigliata.
  - Una lezione fatta non viene più proposta in "Continua da qui", che passa alla prossima non fatta. La tappa ricordata vale solo per le lezioni non fatte.
- **Telefono, 375 px**:
  - La barra in alto può andare su due righe.
  - La barra laterale delle tappe diventa una striscia orizzontale fissa in alto con le 2-3 tappe. Le sezioni della tappa non compaiono su telefono.
- **Schemi**:
  - Si aggiunge un campo `"cosa"` all'intestazione `<!--schema ...-->` di ogni scheda: una frase di al massimo 10 parole. La scrivo io, ed è l'unico testo nuovo.
  - Il numero di esercizi si ricava come oggi.
  - Il testo del riquadro "A cosa servono" è quello della bozza.
- **Test** (`tools/novice/test_palestra.js`, eventualmente rinominato `test_ui.js`):
  - Le tre route di tappa aprono la vista giusta.
  - `#lezione/ex-ID` apre la tappa 3 e l'esercizio è visibile.
  - "Avanti" porta alla tappa successiva.
  - "Lezione completata" porta alla lezione successiva e aggiorna il contatore.
  - "Continua da qui" riapre la tappa ricordata.
  - A 375 px non c'è scorrimento orizzontale su home, tappa, schemi e palestra.
  - La scansione di tutti i link interni dà 0 rotti.
  - Lo scrollspy e il movimento ridotto non hanno test automatici: si controllano con uno screenshot.

## Lasciato al costruttore (mie scelte, correggibili)

- **Divisione in tappe**: la fa il build.
  - Tappa 3 = tutto da `<h2>Esercizi</h2>` (o dalla scala inserita) in poi, fino al riquadro di sintesi escluso.
  - Tappa 2 = le sezioni `<h2>` che contengono una traccia (`<!--trace:`) più la sezione "Verifica".
  - Tappa 1 = il resto.
  - Dove questa regola dà una tappa vuota o sbilanciata, si aggiunge nella lezione un marcatore esplicito `<!--tappa:2-->`.
- **"Lezione completata"**:
  - il pulsante sta in fondo alla tappa 3;
  - l'ultima tappa visitata di ogni lezione si ricorda con la chiave `c89v2:tappa:<id>`, e "Continua da qui" riapre quella.
- **Lezioni 01, 02b e 21**, senza tracce o con struttura diversa: la tappa vuota non si mostra, e la barra laterale elenca solo le tappe presenti.
- **Palette**:
  - fondo #141821, superfici #1c2230/#252c3c;
  - testo #fff e secondario #d5d9e1;
  - giallo #ffcc33 per "sei qui", verde #3ddc84 per "fatto".
- **Font**: restano quelli di sistema già usati. Nessun font esterno, per l'uso offline.
