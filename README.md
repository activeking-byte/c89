# C89 a piramide

Sito di studio per l'esame scritto (su carta) di Fondamenti di Informatica del Politecnico di Milano,
linguaggio ANSI C89. Le lezioni sono in ordine di prerequisiti: ogni lezione usa solo ciò che è stato
spiegato prima. Il programma si esegue passo per passo, gli esercizi hanno casi di prova verificati e
soluzioni con il ragionamento prima del codice.

Sito: https://<utente>.github.io/<repo>/  (da sostituire con l'indirizzo reale dopo la pubblicazione)

## Come si usa

- **La mappa.** La pagina iniziale è una piramide di lezioni. Parti dal basso e sali. Ogni lezione indica i prerequisiti; quella evidenziata è la prossima consigliata.
- **I gradini.** Ogni lezione ha una scala di esercizi: 0 (si parte da zero, con la teoria appena letta),
  1 (mattoni, un concetto alla volta), 2 (combinare i mattoni), 3 (ragionare), F (problema finale in
  stile esame), R (ripasso).
- **Gli schemi.** Schede brevi dei modelli ricorrenti (contatore, massimo, scambio, ricerca, ...) con
  il codice e il motivo per cui funzionano.
- **La palestra.** Esercizi extra, filtrabili per lezione, schema, difficoltà e stato, ciascuno con indizi graduali e
  soluzione. Nessun esercizio è bloccato: scegli quello che vuoi.
- **I progressi** si salvano nel browser (localStorage): restano sullo stesso dispositivo e browser.

## Uso offline

Il sito è un unico file. Scarica `dist/C89_piramide.html` (o l'`index.html` della pagina pubblicata) e
aprilo con il browser: non serve connessione.

## Compilare in locale

Servono python3, gcc e bash; valgrind per i test delle lezioni 18-19; gdb solo per rigenerare le tracce.

```
make build      # genera dist/C89_piramide.html
make test       # compila ed esegue tutte le soluzioni contro i casi "Prova con"
make audit      # controlla l'ordine dei concetti nelle lezioni
make check-syntax  # il codice mostrato non usa costrutti non ancora spiegati
make check-deps    # dipendenze tra esercizi, schemi e soluzioni
make all        # tutto quanto sopra
make test-ui    # prova la palestra nel browser (non è in "all")
```

`make test-ui` richiede node, il pacchetto `playwright` (`npm install playwright`) e Chromium
(`npx playwright install chromium`).

## Contribuire

Leggi `CLAUDE.md` e `site/SPEC_esercizi.md`. In breve: C89 rigoroso (dichiarazioni in cima ai blocchi,
solo `/* */`, 3 spazi di indentazione), prosa italiana senza tono scherzoso, nessun concetto usato
prima di averlo spiegato, ogni esercizio con testo completo, esempio e blocco "Prova con". Le
soluzioni devono compilare con `gcc -std=c89 -pedantic -Wall -Wextra -Werror`. Non si modifica mai
`dist/` a mano: si cambiano le sorgenti e `make all` deve uscire con 0.

## Licenze

Codice, script e template: MIT (`LICENSE`). Testi di lezioni, esercizi e schemi: CC BY-SA 4.0
(`LICENSE-contenuti`). I testi d'esame citati restano di chi li ha prodotti.

## Pubblicare il sito

1. Crea un repository pubblico su GitHub e carica il progetto con branch `main`.
2. Su GitHub: Settings → Pages → Source: **GitHub Actions**.
3. Ogni push su `main` esegue `.github/workflows/pages.yml`: lancia `make all` e pubblica
   `dist/C89_piramide.html` come `index.html`. Il workflow si può lanciare anche a mano (Actions →
   Pubblica il sito → Run workflow).
4. Sostituisci il segnaposto del link in questo README con l'indirizzo mostrato da Pages.
