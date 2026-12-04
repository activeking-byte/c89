.PHONY: all build test audit trace help check-syntax check-deps novice-views

help:
	@echo "make build   - genera dist/C89_piramide.html"
	@echo "make test    - esegue tutti i test delle soluzioni (code/ex/test_NN.sh) e del codice degli schemi (code/schemi/test.sh)"
	@echo "make audit   - controlla l'ordine dei concetti nelle lezioni"
	@echo "make trace NAME=t05_somma INPUT='4 7 2 -1' - rigenera una traccia (serve gdb)"
	@echo "make check-syntax - controlla che il codice mostrato non usi costrutti non ancora spiegati (usa novice-views)"
	@echo "make check-deps - controlla dipendenze tra esercizi (usa, schemi, codice delle soluzioni e delle schede degli schemi; usa novice-views)"
	@echo "make novice-views - rigenera tools/novice/build (used.json, prose/, student/)"
	@echo "make all     - test + check-syntax + check-deps + audit + build"

build:
	python3 site/build.py

test:
	@fail=0; for t in code/ex/test_*.sh; do printf '%s: ' $$(basename $$t); \
	  bash $$t 2>&1 | tail -1 | grep -q 'TUTTI I TEST PASSATI' && echo ok || { echo FALLITO; fail=1; }; done; \
	  printf 'schemi/test.sh: '; bash code/schemi/test.sh 2>&1 | tail -1 | grep -q 'TUTTI I TEST PASSATI' && echo ok || { echo FALLITO; fail=1; }; exit $$fail

audit:
	python3 site/audit.py

trace:
	cd site && ./trace.sh $(NAME) "$(INPUT)" && python3 post.py $(NAME) "$(INPUT)"

novice-views:
	python3 -I tools/novice/extract.py --root .
	python3 -I tools/novice/prose.py --root .
	python3 -I tools/novice/student_view.py --root .

check-syntax: novice-views
	python3 -I -m unittest discover -s tools/novice -p 'test_*.py'
	python3 -I tools/novice/check.py --root .

check-deps: novice-views
	python3 -I tools/novice/check_deps.py --root .

all: test check-syntax check-deps audit build
