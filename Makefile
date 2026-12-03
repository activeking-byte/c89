.PHONY: all build test audit trace help

help:
	@echo "make build   - genera dist/C89_piramide.html"
	@echo "make test    - esegue tutti i test delle soluzioni (code/ex/test_NN.sh)"
	@echo "make audit   - controlla l'ordine dei concetti nelle lezioni"
	@echo "make trace NAME=t05_somma INPUT='4 7 2 -1' - rigenera una traccia (serve gdb)"
	@echo "make all     - test + audit + build"

build:
	python3 site/build.py

test:
	@fail=0; for t in code/ex/test_*.sh; do printf '%s: ' $$(basename $$t); \
	  bash $$t 2>&1 | tail -1 | grep -q 'TUTTI I TEST PASSATI' && echo ok || { echo FALLITO; fail=1; }; done; exit $$fail

audit:
	python3 site/audit.py

trace:
	cd site && ./trace.sh $(NAME) "$(INPUT)" && python3 post.py $(NAME) "$(INPUT)"

all: test audit build
