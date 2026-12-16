.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara220 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara220 demo
grafico:
	./bin/ara220 grafico assets/grafico.svg
serve:
	./bin/ara220 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara220 grafico /tmp/ara220-grafico-check.svg
	diff assets/grafico.svg /tmp/ara220-grafico-check.svg
	./bin/ara220 demo > /dev/null
	./bin/ara220 mural exemplo/bairro-exemplo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
