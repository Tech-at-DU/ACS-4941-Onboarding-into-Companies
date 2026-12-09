# Day-to-day commands. No make on your machine? Run the command under each
# target yourself, from this folder.

PYTHON ?= python3

setup:
	$(PYTHON) -m hoardly.db init
	$(PYTHON) -m hoardly.db seed

run:
	$(PYTHON) -m hoardly

test:
	$(PYTHON) -m unittest discover tests

reset:
	rm -f hoardly.db
	$(MAKE) setup

.PHONY: setup run test reset
