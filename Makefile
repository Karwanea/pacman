PYTHON = python3
VENV = .venv
VENV_PYTHON = $(VENV)/bin/python


all: run

install: $(VENV)/bin/python

$(VENV)/bin/python: 
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install pygame json5
	touch $@


run: install
		$(VENV_PYTHON) pac-man.py config.json

debug: install
		$(VENV_PYTHON) -m pdb pac-man.py config.json

clean:
	@echo "petit coup de propre"
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

.PHONY: all install run debug clean lint lint-strict