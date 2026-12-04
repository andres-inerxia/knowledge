"""Runs evals/preguntas.json against the help center MCP search.

A question passes when one of its expected pages is in the top 3 results
and the expected fact appears in the text of those top 3 results.
Usage: python3 evals/run.py [--verbose]
"""

import json
import pathlib
import sys
import unicodedata
import urllib.request

MCP = "https://inerxia.mintlify.app/mcp"
TOOL = "search_inerxia_centro_de_ayuda"
TOP = 3


def fold(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text.lower()) if unicodedata.category(c) != "Mn")


def search(query: str) -> list[str]:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": TOOL, "arguments": {"query": query}}}).encode()
    req = urllib.request.Request(MCP, body, {"Content-Type": "application/json",
                                             "Accept": "application/json, text/event-stream"})
    raw = urllib.request.urlopen(req, timeout=60).read().decode()
    for line in raw.splitlines():
        line = line.removeprefix("data: ").strip()
        if line.startswith("{"):
            return [c.get("text", "") for c in json.loads(line)["result"]["content"]][:TOP]
    return []


def main() -> None:
    verbose = "--verbose" in sys.argv
    cases = json.loads((pathlib.Path(__file__).parent / "preguntas.json").read_text())
    passed = 0
    for case in cases:
        hits = search(case["q"])
        page_ok = any(f"/{p}" in h for h in hits for p in case["pages"])
        fact_ok = fold(case["fact"]) in fold("\n".join(hits))
        ok = page_ok and fact_ok
        passed += ok
        mark = "OK  " if ok else ("PAG " if not page_ok else "DATO")
        print(f"{mark} {case['q']}")
        if verbose and not ok:
            for h in hits:
                url = next((w for w in h.split() if w.startswith("https://inerxia")), "?")
                print(f"       {url}")
    print(f"\n{passed}/{len(cases)} pasan")


if __name__ == "__main__":
    main()
