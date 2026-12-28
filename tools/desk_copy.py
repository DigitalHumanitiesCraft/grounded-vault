"""Build a self-contained HTML reading copy with the two current evidence chains."""

import argparse
import json
from pathlib import Path

import desk


def render() -> str:
    html = desk.read(desk.DESK / "index.html")
    data = {
        "/cases": [desk.case(False), desk.case(True)],
        "/tasks.json": json.loads(desk.read(desk.DESK / "tasks.json")),
    }
    # User-edited evidence must never close the inert JSON element.
    payload = json.dumps(data).replace("<", "\\u003c")
    html = html.replace(
        '<link rel="stylesheet" href="/desk.css">',
        "<style>" + desk.read(desk.DESK / "desk.css") + "</style>",
    )
    scripts = [f'<script type="application/json" id="snapshot">{payload}</script>']
    for name in ("desk.js", "practice.js"):
        html = html.replace(f'<script defer src="/{name}"></script>', "")
        scripts.append("<script>" + desk.read(desk.DESK / name) + "</script>")
    return html.replace("</html>", "\n".join(scripts) + "\n</html>")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    target = parser.parse_args().destination
    content = render()
    with target.open("x", encoding="utf-8") as file:
        file.write(content)
