.PHONY: test run

export PYTHONPATH := src

test:
	python -m unittest discover -s tests

run:
	python -m fisa_dosar examples/sample.json
