#!/bin/bash
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# Test delle soluzioni della palestra: compila ogni code/palestra/NNN.c senza avvisi e verifica, per ogni
# caso "Prova con" scritto in site/palestra/NNN_*.html, che l'output coincida carattere per carattere.
# Ogni soluzione deve avere almeno un caso (un .c senza casi fa fallire il test).
DIR=$(cd "$(dirname "$0")" && pwd)
TMP=$(mktemp -d)
fail=0
ncasi=0
nprog=0

# 1. compilazione: zero avvisi ammessi. Il frammento /*@snip main*/ e' il programma intero.
for f in "$DIR"/[0-9][0-9][0-9].c; do
   b=$(basename "$f" .c)
   nprog=$((nprog + 1))
   if ! gcc -std=c89 -pedantic -Wall -Wextra -Werror -o "$TMP/$b" "$f" 2> "$TMP/$b.err"; then
      echo "ERRORE DI COMPILAZIONE: $b.c"; cat "$TMP/$b.err"; fail=1
   fi
done

# 2. estrazione dei casi dall'HTML. Una riga di "Prova con" ha la forma
#    <div><code>input</code> (<code>file</code>: <code>contenuto</code>, ...) → <code>uscita</code> (<code>file</code>: <code>contenuto</code>)</div>
#    A sinistra di "→": l'input da tastiera (assente o "—" = nessun input) e i file da creare prima dell'esecuzione;
#    il file speciale "argv" contiene gli argomenti sulla riga di comando, separati da spazi.
#    A destra: l'uscita su schermo e il contenuto atteso dei file dopo l'esecuzione.
#    Campi separati da \x1f; coppie file=contenuto separate da \x1e; il \n e' scritto come \n, "↵" come a capo.
python3 - "$ROOT/site/palestra" > "$TMP/casi.tsv" <<'PY'
import glob, html, os, re, sys
COPPIA = re.compile(r'<code>([^<]*)</code>: <code>([^<]*)</code>')
UNO = re.compile(r'<code>([^<]*)</code>')
f = lambda t: html.unescape(t).replace('\\', '\\\\').replace('↵', '\\n')
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.html'))):
    s = open(p, encoding='utf-8').read()
    m = re.search(r'<!--code:palestra/(\d+)\.c#main-->', s)
    if not m:
        sys.exit('nessun codice in ' + p)
    n = 0
    for riga in re.findall(r'<div>(.*?)</div>', s):
        if ' → ' not in riga:
            continue
        sx, dx = riga.split(' → ', 1)
        campi = []
        for lato in (sx, dx):
            coppie = COPPIA.findall(lato)
            resto = COPPIA.sub('', lato)
            testi = UNO.findall(resto)
            campi.append((f(testi[0]) if testi and testi[0] != '—' else '', coppie))
        (inp, fin), (out, fout) = campi
        args = ''
        for nome, cont in fin:
            if nome == 'argv':
                args = html.unescape(cont)
        fin = [(a, b) for a, b in fin if a != 'argv']
        print('\x1f'.join([m.group(1), inp, out, args,
                           '\x1e'.join('%s=%s' % (a, f(b)) for a, b in fin),
                           '\x1e'.join('%s=%s' % (a, f(b)) for a, b in fout)]))
        n += 1
    if n == 0:
        sys.exit('esercizio senza casi: ' + p)
PY
if [ $? -ne 0 ]; then echo "ERRORE NELL'ESTRAZIONE DEI CASI"; exit 1; fi

# ogni soluzione deve avere almeno un caso nell'HTML (guardia contro i test vuoti)
for f in "$DIR"/[0-9][0-9][0-9].c; do
   b=$(basename "$f" .c)
   grep -q "^$b"$'\x1f' "$TMP/casi.tsv" || { echo "NESSUN CASO PER $b"; fail=1; }
done
[ "$nprog" -gt 0 ] || { echo "NESSUN PROGRAMMA"; fail=1; }

# 3. esecuzione dei casi, ciascuno in una cartella vuota (i programmi che usano file la trovano pulita)
while IFS=$'\x1f' read -r prog inp out args fin fout; do
   ncasi=$((ncasi + 1))
   if [ ! -x "$TMP/$prog" ]; then echo "MANCA IL PROGRAMMA $prog"; fail=1; continue; fi
   d=$(mktemp -d "$TMP/caso.XXXXXX")
   IFS=$'\x1e' read -ra v <<< "$fin"
   for e in "${v[@]}"; do printf '%b' "${e#*=}" > "$d/${e%%=*}"; done
   atteso=$(printf '%b' "$out")
   # shellcheck disable=SC2086
   ottenuto=$(cd "$d" && printf '%b\n' "$inp" | timeout 10 "$TMP/$prog" $args)
   rc=$?
   if [ "$rc" -ge 124 ]; then
      echo "USCITA ANOMALA $prog (stato $rc: segnale o tempo scaduto): input [$inp]"; fail=1
   fi
   if [ "$ottenuto" != "$atteso" ]; then
      echo "FALLITO $prog: input [$inp] argomenti [$args]"
      echo "   atteso:   [$atteso]"
      echo "   ottenuto: [$ottenuto]"
      fail=1
   fi
   IFS=$'\x1e' read -ra v <<< "$fout"
   for e in "${v[@]}"; do
      printf '%b' "${e#*=}" > "$d/atteso.tmp"
      if ! cmp -s "$d/atteso.tmp" "$d/${e%%=*}"; then
         echo "FALLITO $prog: input [$inp] file ${e%%=*}"; fail=1
      fi
   done
done < "$TMP/casi.tsv"

rm -rf "$TMP"
echo "$nprog programmi, $ncasi casi eseguiti"
if [ $fail -eq 0 ]; then echo "TUTTI I TEST PASSATI"; else echo "CI SONO ERRORI"; exit 1; fi
