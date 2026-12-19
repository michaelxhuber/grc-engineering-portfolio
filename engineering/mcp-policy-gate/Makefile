PYTHON ?= python3

.PHONY: demo
demo:
	@command -v opa >/dev/null || { echo "Install OPA 1.x to run the demo." >&2; exit 1; }
	@$(PYTHON) -B -m demo.run "$(OUT)"
