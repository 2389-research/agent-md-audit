.PHONY: check lint test

check: lint test

lint:
	python3 -m compileall -q src tests

test:
	python3 -m unittest discover -s tests -q
