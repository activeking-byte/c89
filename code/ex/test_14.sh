#!/bin/bash
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# Test degli esercizi della lezione 14: compila ogni soluzione senza avvisi
# e confronta l'output con ogni caso "Prova con" dell'HTML.
cd "$(dirname "$0")" || exit 1
CC="gcc -std=c89 -pedantic -Wall -Wextra -Werror"
TMP=$(mktemp -d)
ok=1
compila() {
   if ! $CC -o "$TMP/$1" "$1.c"; then echo "ERRORE di compilazione: $1.c"; ok=0; return 1; fi
}
prova() {   # prova FILE INPUT ATTESO  (nelle stringhe \n separa le righe)
   local out exp
   [ -x "$TMP/$1" ] || return
   out=$(printf '%b' "$2" | "$TMP/$1")
   exp=$(printf '%b' "$3")
   if [ "$out" != "$exp" ]; then
      echo "FALLITO $1.c con input [$2]"; echo "   atteso:   [$exp]"; echo "   ottenuto: [$out]"; ok=0
   fi
}

compila 14_0_1 && {
   prova 14_0_1 '5 6 7' '0 6 7'
   prova 14_0_1 '0 0 0' '0 0 0'
   prova 14_0_1 '-1 -2 -3' '0 -2 -3'
}
compila 14_0_2 && {
   prova 14_0_2 '3 4 5 6' '6'
   prova 14_0_2 '1 9' '9'
   prova 14_0_2 '2 8 8' '8'
}
compila 14_0_3 && {
   prova 14_0_3 'Ciao' '1'
   prova 14_0_3 'ciao' '0'
   prova 14_0_3 'Z' '1'
   prova 14_0_3 '@' '0'
   prova 14_0_3 '[' '0'
}
compila 14_0_4 && {
   prova 14_0_4 '2 1 2 3 4 5 6' '6'
   prova 14_0_4 '1 7 8 9' '9'
   prova 14_0_4 '3 1 1 1 1 1 1 1 1 0' '0'
}
compila 14_0_5 && {
   prova 14_0_5 '5' '25'
   prova 14_0_5 '0' '0'
   prova 14_0_5 '-4' '16'
}
compila 14_0_6 && {
   prova 14_0_6 '3 8' '3 8'
   prova 14_0_6 '8 3' '3 8'
   prova 14_0_6 '4 4' '4 4'
}
compila 14_1_1 && {
   prova 14_1_1 '3 4 5 6' '4 5 6'
   prova 14_1_1 '1 9' '9'
   prova 14_1_1 '5 -1 0 -1 0 2' '-1 0 -1 0 2'
}
compila 14_1_2 && {
   prova 14_1_2 '4 1 2 3 4' '10'
   prova 14_1_2 '1 -5' '-5'
   prova 14_1_2 '0' '0'
}
compila 14_1_3 && {
   prova 14_1_3 'ciao' '4'
   prova 14_1_3 'a' '1'
   prova 14_1_3 'precipitevolissimevolmente' '26'
}
compila 14_1_4 && {
   prova 14_1_4 '2 1 2 3 4 5 6' '21'
   prova 14_1_4 '1 0 0 -1' '-1'
   prova 14_1_4 '3 1 1 1 1 1 1 1 1 1' '9'
}
compila 14_1_5 && {
   prova 14_1_5 '5 3 -1 0 7 -2' '2 2'
   prova 14_1_5 '3 0 0 0' '0 0'
   prova 14_1_5 '0' '0 0'
}
compila 14_2_1 && {
   prova 14_2_1 '4 1 2 3 4' '2.50 2'
   prova 14_2_1 '1 7' '7.00 0'
   prova 14_2_1 '3 5 5 5' '5.00 0'
}
compila 14_2_2 && {
   prova 14_2_2 'roma' 'amor'
   prova 14_2_2 'a' 'a'
   prova 14_2_2 'abc' 'cba'
}
compila 14_2_3 && {
   prova 14_2_3 '2 1 2 3 4 5 6' '6 15'
   prova 14_2_3 '1 0 0 0' '0'
   prova 14_2_3 '3 1 1 1 2 2 2 3 3 3' '3 6 9'
}
compila 14_2_4 && {
   prova 14_2_4 '6 4 7 1 7 3 7 7' '1 5'
   prova 14_2_4 '3 1 2 3 9' 'assente'
   prova 14_2_4 '1 5 5' '0 0'
}
compila 14_3_1 && {
   prova 14_3_1 '8 1 1 2 2 2 3 1 1' '1 2 3 1'
   prova 14_3_1 '1 5' '5'
   prova 14_3_1 '4 7 7 7 7' '7'
}
compila 14_3_2 && {
   prova 14_3_2 'roma amor' 'si'
   prova 14_3_2 'aab abb' 'no'
   prova 14_3_2 'a a' 'si'
}
compila 14_3_3 && {
   prova 14_3_3 '3 1 2 3 4 5 6 7 8 9' '2 0'
   prova 14_3_3 '2 1 5 3 4 2 6' 'nessuno'
   prova 14_3_3 '1 4 2 9' '0 1'
}
compila 14_F_1 && {
   prova 14_F_1 '4 casa cane gatto test\ncasa tasto cana .' 'casa: ok\ntasto: gatto\ncana: cane'
   prova 14_F_1 '3 mare sole vento\nmari venti sale .' 'mari: mare\nventi: vento\nsale: mare'
   prova 14_F_1 '2 ab ba\nbb .' 'bb: ab'
}

rm -rf "$TMP"
if [ $ok -eq 1 ]; then echo "TUTTI I TEST PASSATI"; else echo "CI SONO TEST FALLITI"; exit 1; fi
