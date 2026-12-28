import json
import sys
from pathlib import Path

from fisa_dosar.core import load_config, run


def _error(message: str) -> int:
    sys.stderr.write(json.dumps({"error": message}, ensure_ascii=False) + "\n")
    return 2


def _read_input(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def main(argv=None) -> int:
    import argparse

    parser = argparse.ArgumentParser(prog="fisa-dosar")
    parser.add_argument("input", nargs="?", default="-")
    parser.add_argument("--config")
    args = parser.parse_args(argv)
    try:
        raw = _read_input(args.input)
    except (OSError, UnicodeError):
        return _error("Nu pot citi intrarea.")
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return _error("JSON invalid.")
    if not isinstance(payload, dict):
        return _error("Intrarea trebuie să fie un obiect JSON.")
    operator = payload.get("operator")
    if not isinstance(operator, str) or not operator.strip():
        return _error("Lipsește câmpul obligatoriu: operator.")
    try:
        config = load_config(args.config)
    except json.JSONDecodeError:
        return _error("Configurația nu este JSON valid.")
    except SystemExit as exc:
        message = exc.code if isinstance(exc.code, str) and exc.code else "Lipsește config/default.json"
        return _error(message)
    try:
        result = run(payload, config)
    except (TypeError, ValueError, KeyError):
        return _error("Lista nu poate fi citită. Verifică intrarea și configul.")
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
