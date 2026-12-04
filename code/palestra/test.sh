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

# 2. estrazione dei casi dall'HTML: file<TAB>input<TAB>output (a capo scritto come \n)
python3 - "$ROOT/site/palestra" > "$TMP/casi.tsv" <<'PY'
import glob, html, os, re, sys
for p in sorted(glob.glob(os.path.join(sys.argv[1], '*.html'))):
    s = open(p, encoding='utf-8').read()
    m = re.search(r'<!--code:palestra/(\d+)\.c#main-->', s)
    if not m:
        sys.exit('nessun codice in ' + p)
    casi = re.findall(r'<div><code>(.*?)</code> → <code>(.*?)</code></div>', s)
    if not casi:
        sys.exit('esercizio senza casi: ' + p)
    for i, o in casi:
        f = lambda t: html.unescape(t).replace('\\', '\\\\').replace('↵', '\\n')
        print('%s\t%s\t%s' % (m.group(1), f(i), f(o)))
PY
if [ $? -ne 0 ]; then echo "ERRORE NELL'ESTRAZIONE DEI CASI"; exit 1; fi

# ogni soluzione deve avere almeno un caso nell'HTML (guardia contro i test vuoti)
for f in "$DIR"/[0-9][0-9][0-9].c; do
   b=$(basename "$f" .c)
   grep -q "^$b	" "$TMP/casi.tsv" || { echo "NESSUN CASO PER $b"; fail=1; }
done
[ "$nprog" -gt 0 ] || { echo "NESSUN PROGRAMMA"; fail=1; }

# 3. esecuzione dei casi
while IFS=$'\t' read -r prog inp out; do
   ncasi=$((ncasi + 1))
   if [ ! -x "$TMP/$prog" ]; then echo "MANCA IL PROGRAMMA $prog"; fail=1; continue; fi
   atteso=$(printf '%b' "$out")
   ottenuto=$(printf '%b\n' "$inp" | timeout 10 "$TMP/$prog")
   if [ "$ottenuto" != "$atteso" ]; then
      echo "FALLITO $prog: input [$inp]"
      echo "   atteso:   [$atteso]"
      echo "   ottenuto: [$ottenuto]"
      fail=1
   fi
done < "$TMP/casi.tsv"

rm -rf "$TMP"
echo "$nprog programmi, $ncasi casi eseguiti"
if [ $fail -eq 0 ]; then echo "TUTTI I TEST PASSATI"; else echo "CI SONO ERRORI"; exit 1; fi
