"""Serve two bounded, read-only case studies on loopback."""

import csv
import hashlib
import json
import re
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import review

ROOT = Path(__file__).resolve().parents[1]
HOST = "127.0.0.1"
PORT = 18746
DESK = Path(__file__).with_name("desk")
FILES = {
    "/": ("index.html", "text/html"),
    "/desk.css": ("desk.css", "text/css"),
    "/tasks.json": ("tasks.json", "application/json"),
    "/practice.js": ("practice.js", "text/javascript"),
    "/desk.js": ("desk.js", "text/javascript"),
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def counts(rows: list[dict[str, str]]) -> dict[str, list[int]]:
    pairs: Counter[str] = Counter()
    docs: Counter[str] = Counter()
    seen = set()
    for row in rows:
        layer = row["layer"]
        key = layer, row["document"]
        if (
            layer not in {"distillate", "assertion", "chapter"}
            or not key[1]
            or key in seen
            or not row.get("pairs_reviewed")
            or None in row
            or not row["pairs_reviewed"].isascii()
            or not row["pairs_reviewed"].isdigit()
        ):
            raise ValueError(f"Invalid or duplicate review row: {key}")
        seen.add(key)
        docs[layer] += 1
        pairs[layer] += int(row["pairs_reviewed"])
    if len(docs) != 3 or not pairs.total():
        raise ValueError("Incomplete review data")
    return {k: [docs[k], pairs[k]] for k in ("distillate", "assertion", "chapter")}


def case(example: bool) -> dict:
    root = ROOT / ("examples/prov-entity" if example else "paper")
    chapter = "40_output/" + (
        "01-entity-definition" if example else "grounded-vault-method"
    )
    text = read(root / (chapter + ".md"))
    note = "1" if example else "24"
    marker = f"[^{note}]"
    # The abstract cites the same assertion. Only show sentences from the
    # named section and keep adjacent notes attached to their own sentences.
    heading = (
        "# Entity definition" if example else "## Findings from the first review pass"
    )
    section = text.split("\n" + heading + "\n", 1)[1]
    section = re.split(r"^#|^\[\^\d+\]:", section, maxsplit=1, flags=re.M)[0]
    sentences = [
        sentence.strip()
        for sentence, notes in re.findall(r"([^\n]+?)((?:\[\^\d+\])+)", section)
        if marker in notes
    ]
    if not sentences:
        raise ValueError(f"No sentence with {marker} in {heading}")
    (assertion,) = re.findall(
        r"^" + re.escape(marker) + r": Grounded in \[\[(30_assertions/[\w-]+)\]\]\.",
        text,
        re.M,
    )
    problems: list[str] = []
    pairs = review.cut_pairs(root, problems)
    if problems:
        raise ValueError(problems)
    (claim,) = [p for p in pairs if p.document == assertion]
    sources = [
        next(p for p in pairs if p.id == anchor) for anchor in claim.anchor.split(", ")
    ]
    records = {}
    extra = {}
    if example:
        original = read(root / "00_sources/prov-entity.txt")
        if sources[0].location.split("\n", 1)[-1] != original.splitlines()[-1]:
            raise ValueError("Excerpt differs from original")
        extra = {"original": original}
        for line in read(root / "checks/review-2026-10-03.jsonl").splitlines():
            record = json.loads(line)
            records[record["id"]] = record
    else:
        path = "10_markdown/data/review-runs-2026-08-10.csv"
        if {s.document for s in sources} != {
            "20_distillates/data/review-runs-2026-08-10"
        }:
            raise ValueError("Unexpected evidence")
        with (root / path).open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        scope = (
            read((root / path).with_suffix(".md"))
            .split("## Scope and limitations", 1)[1]
            .strip()
        )
        extra = {"path": path, "rows": rows, "counts": counts(rows), "scope": scope}
    checks = []
    for pair in [claim, *sources]:
        record = records.get(pair.id)
        checks.append(
            {
                "id": pair.id,
                "anchor": pair.anchor,
                "statement": pair.statement,
                "hash": pair.prompt_hash,
                "review": record
                if record and record["prompt_hash"] == pair.prompt_hash
                else None,
            }
        )
    data = {
        "chapter": chapter,
        "note": note,
        "sentences": sentences,
        "checks": checks,
        **extra,
    }
    data["version"] = hashlib.sha256(
        json.dumps(data, sort_keys=True).encode()
    ).hexdigest()
    return data


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.headers.get("Host") != f"{HOST}:{PORT}" or (
            self.headers.get("Sec-Fetch-Site") == "cross-site" and self.path != "/"
        ):
            self.send_error(403)
            return
        if self.path in FILES:
            name, mime = FILES[self.path]
            body = (DESK / name).read_bytes()
        elif self.path == "/cases":
            mime = "application/json"
            try:
                body = json.dumps([case(False), case(True)]).encode()
            except (OSError, ValueError, KeyError, StopIteration, IndexError) as error:
                self.log_error("%s", error)
                self.send_error(500)
                return
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
        )
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer((HOST, PORT), Handler) as server:
        print(f"http://{HOST}:{PORT}/", flush=True)
        server.serve_forever()
