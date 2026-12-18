.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1922 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1922 demo
grafico:
	./bin/ara1922 grafico assets/grafico.svg
serve:
	./bin/ara1922 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1922 grafico /tmp/ara1922-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1922-grafico-check.svg
	./bin/ara1922 demo > /dev/null
	./bin/ara1922 brew exemplo/cafe.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
