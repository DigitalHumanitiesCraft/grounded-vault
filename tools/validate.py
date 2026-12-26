"""Deterministic validation of a Grounded Vault against its schema.

Implements the validation contract from knowledge/operations.md: frontmatter
conformance per document type, anchor resolution, layer direction of anchors,
uniqueness of block and statement IDs, statement IDs, quotation recording,
computation declarations, MOC reachability, bidirectional contested links,
chapter mirror and footnote keywords, status discipline including the ladder
against the anchors a document rests on, assertions that rest on the same
anchors as another, footnote aliases that rename the assertion they cite, a
production chain that holds no document at all, checks older than the content
they judge, sources whose blocks the distillates mostly leave unanchored,
quotation checks that do not name the text version they ran on, and the digests
of the source manifest against the files it lists. The rules are
defined in knowledge/schema.md; this script only enforces them.

Warnings report that a check found nothing to check, or found something that
needs a human decision rather than a verdict. They are always printed and
counted.

The module is also the shared parsing layer of the other tools. review.py
and inventory.py import the frontmatter split,
document loading, the wikilink pattern, statement and section parsing, source
identity, the ISO date check and the folder constants from here, so that what
counts as a document, a link or a statement cannot drift between them.

Usage:
    python tools/validate.py <vault-root> [--no-computations] [--min-coverage 0.5]
    python tools/validate.py <vault-root> --chapter 40_output/<slug>

Data anchors are re-run and compared by default; --no-computations skips that.
--min-coverage sets the share of a document's blocks that distillates must
anchor before W-COVERAGE stays silent; 0 switches the check off.

--chapter narrows the run to one chapter of the output and, transitively, the
assertions, distillates and representations it hangs on, so that the state of the
rest of the vault does not enter its verdict. The checks that are decidable only
over the whole vault stay out of that mode and are named in its closing lines.

Exit code 0 when no errors were found; warnings alone do not fail the run. In
chapter mode any warning in scope fails the run as well, because there the run
answers whether this chapter is ready for acceptance.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

import yaml

SOURCE_LAYER = "00_sources/"
REPRESENTATION_LAYER = "10_markdown/"
DOCUMENTS_FOLDER = "10_markdown/documents/"
DATA_FOLDER = "10_markdown/data/"
DISTILLATE_LAYER = "20_distillates/"
ASSERTION_LAYER = "30_assertions/"
REFERENCES_FOLDER = "references"

CONTENT_FOLDERS = (
    "10_markdown",
    "20_distillates",
    "30_assertions",
    "40_output",
    "glossary",
)

CHAIN_FOLDERS = ("10_markdown", "20_distillates", "30_assertions", "40_output")

TYPE_FOLDER = {
    "representation": "10_markdown",
    "distillate": "20_distillates",
    "assertion": "30_assertions",
    "moc": "30_assertions",
    "chapter": "40_output",
    "glossary": "glossary",
}
REPRESENTATION_SUBFOLDER = {
    "document": DOCUMENTS_FOLDER,
    "data": DATA_FOLDER,
}
DISTILLATE_SUBFOLDER = {
    "document": "20_distillates/documents/",
    "publication": "20_distillates/publications/",
    "data": "20_distillates/data/",
}

# Frontmatter fields whose values are wikilinks, which the schema requires quoted.
LINK_FIELDS = (
    "representation",
    "data",
    "superseded-by",
    "contested-with",
    "grounding",
    "assertions",
    "topics",
)
# The link fields that name a file of the vault and so must resolve. A topic
# link names its topic, not the path of its topic map.
RESOLVED_LINK_FIELDS = tuple(name for name in LINK_FIELDS if name != "topics")
# The folder every resolved link field must point into. `source` is absent on
# purpose, since it is the one field that names an original in 00_sources/.
LINK_FIELD_LAYER = {
    "representation": REPRESENTATION_LAYER,
    "data": DATA_FOLDER,
    "superseded-by": DISTILLATE_LAYER,
    "grounding": DISTILLATE_LAYER,
    "contested-with": ASSERTION_LAYER,
    "assertions": ASSERTION_LAYER,
}
PLACEHOLDER_SCAN_FILES = ("CLAUDE.md", "HOME.md")

# The layer a document type grounds in; the chapter scope walks down this chain.
LAYER_BELOW = {
    "chapter": ASSERTION_LAYER,
    "assertion": DISTILLATE_LAYER,
    "distillate": REPRESENTATION_LAYER,
}
VAULT_WIDE_CHECKS = ("W-EMPTY", "W-NO-OUTPUT", "W-COVERAGE", "E-MANIFEST", "W-MANIFEST")
MANIFEST_FILE = "manifest.json"
SHA256_HEX = re.compile(r"^[0-9a-f]{64}$")
# Below this share of anchored blocks a source counts as unexhausted. Half is
# the point where more of a source is unread than read; an instance moves it.
DEFAULT_MIN_COVERAGE = 0.5
# Data anchors re-run scripts from the vault, so only this folder may hold them.
ANALYSIS_FOLDER = "tools/analysis/"
COMPUTATION_TIMEOUT = 120

SOURCE_TYPES = frozenset({"document", "publication", "data"})
CHANNELS = frozenset({"handover", "collection", "import", "deep-research"})
# A publication has no representation, so its distillate records how the CSL
# record arrived, and only the channels that deliver records apply.
PUBLICATION_CHANNELS = frozenset({"import", "deep-research"})
STATUS_VOCAB = {
    "distillate": frozenset({"grounded", "validated", "verified", "superseded"}),
    "assertion": frozenset({"grounded", "validated", "verified", "contested"}),
    "chapter": frozenset({"grounded", "validated", "verified"}),
}
# The ladder a status climbs. `contested` and `superseded` lie beside it and
# earn no rank, so a document resting on one of them cannot rise above grounded.
STATUS_RANK = {"grounded": 0, "validated": 1, "verified": 2}
REQUIRED_CHECKS = {
    "validated": ("validation", "machine-review"),
    "verified": ("validation", "machine-review", "verification"),
}
# Machine review pairs the assertions a chapter cites, never its sentences, so a
# chapter's rungs carry no machine-review record of their own and the ladder
# minimum over its assertions stands in for it.
CHAPTER_REQUIRED_CHECKS = {
    "validated": ("validation",),
    "verified": ("validation", "verification"),
}
# The frontmatter field naming the anchors whose status a document cannot exceed.
# A representation carries no status, so a distillate has nothing to exceed.
ANCHOR_FIELD = {"assertion": "grounding", "chapter": "assertions"}
REQUIRED_FIELDS = {
    "representation": (
        "type",
        "source-type",
        "channel",
        "metadata",
        "created",
        "updated",
    ),
    "distillate": (
        "type",
        "source-type",
        "topics",
        "status",
        "checked",
        "created",
        "updated",
    ),
    "assertion": (
        "type",
        "topics",
        "status",
        "checked",
        "grounding",
        "created",
        "updated",
    ),
    "moc": ("type", "topic", "created", "updated"),
    "chapter": (
        "type",
        "status",
        "checked",
        "assertions",
        "posits",
        "created",
        "updated",
    ),
    "glossary": ("type", "term", "created", "updated"),
}
# The schema defines a Markdown representation for these two source types only;
# `source` of a data representation is optional, since the data file may be the
# original itself.
REPRESENTATION_FIELDS = {
    "document": ("source", "converter"),
    "data": ("data",),
}

# Groups: target, block ID (None without a block anchor), alias (None without one).
WIKILINK = re.compile(r"\[\[([^\]#|]+?)(?:#\^([A-Za-z0-9-]+))?(?:\|([^\]]*))?\]\]")
H1 = re.compile(r"^#\s+(.*)$", re.MULTILINE)
BLOCK_ID = re.compile(r"\^([A-Za-z0-9-]+)\s*$")
FOOTNOTE_DEF = re.compile(r"^\[\^([A-Za-z0-9_-]+)\]:\s*(.*)$")
FOOTNOTE_REF = re.compile(r"\[\^([A-Za-z0-9_-]+)\]")
COMPUTATION = re.compile(r"computation:\s*`([^`]+)`\s*(?:→|->)\s*`([^`]+)`")
# The quotation block of a publication statement, joined over its lines: the
# verbatim text in quotation marks, then the identifier with its locator.
QUOTATION = re.compile(r'^["“].+["”]\s*\(.+\)$', re.DOTALL)
PLACEHOLDER = re.compile(r"\{\{\s*([^{}]+?)\s*\}\}")
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_PARTIAL_DATE = re.compile(r"^\d{4}(?:-(?:0[1-9]|1[0-2]))?$")
FENCE = re.compile(r"^(`{3,}|~{3,})")
# The H2 heading, stripped and lowercased, of the section a distillate's
# statements live in.
CORE_STATEMENTS = "## core statements"


@dataclass
class Doc:
    path: Path
    rel: str  # root-relative path without extension, forward slashes
    fm: dict
    body: str
    blocks: list[str]  # in document order, duplicates kept for the uniqueness check


@dataclass
class Report:
    errors: list[tuple[str, str, str]] = field(default_factory=list)
    warnings: list[tuple[str, str, str]] = field(default_factory=list)
    chapter_status: str | None = None

    def error(self, code: str, rel: str, message: str) -> None:
        self.errors.append((code, rel, message))

    def warn(self, code: str, rel: str, message: str) -> None:
        self.warnings.append((code, rel, message))

    def codes(self) -> set[str]:
        return {code for code, _, _ in self.errors}

    def problem_lines(self) -> list[str]:
        """The errors as the one-line problems review and inventory print."""
        return [f"{rel}: {code} {message}" for code, rel, message in self.errors]


def utf8_console() -> None:
    """Switch the Windows console streams to UTF-8.

    Findings quote arrows and typographic quotation marks from the vault, which
    the legacy code page of a Windows console cannot encode.
    """
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")


def write_text_atomic(path: Path, text: str) -> None:
    """Replace a file in one step, keeping the line endings it had on disk.

    The text arrives with LF, as read_text delivers it. A file that carried CRLF
    gets CRLF back, and a new file gets LF on every platform, so that a rewrite
    on Windows does not turn a whole file into a diff.
    """
    newline = "\r\n" if path.is_file() and b"\r\n" in path.read_bytes() else "\n"
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline=newline)
    tmp.replace(path)


def split_frontmatter(text: str) -> tuple[str, str] | None:
    """The raw YAML block and the body of a Markdown file, None when it has no frontmatter.

    Together with frontmatter_end the one place the frontmatter delimiter is
    read; review imports frontmatter_end,
    so that what counts as frontmatter cannot drift between tools.
    """
    end = frontmatter_end(text)
    if end is None:
        return None
    start = text.index("---\n") + 4
    return text[start:end], text[end + 4 :]


def frontmatter_end(text: str) -> int | None:
    """The offset in `text` of the newline in front of the closing delimiter.

    Everything before it is the opening delimiter and the YAML block, so a tool
    that rewrites the frontmatter in place cuts there. A leading byte order mark
    is tolerated, since some editors on Windows write one, and the search for
    the closing delimiter starts on the newline of the opening line, so that an
    empty block closes too.
    """
    start = 1 if text.startswith("\ufeff") else 0
    if not text.startswith("---\n", start):
        return None
    end = text.find("\n---", start + 3)
    return end if end >= 0 else None


def parse_doc(path: Path, root: Path, report: Report) -> Doc | None:
    rel = path.relative_to(root).with_suffix("").as_posix()
    text = path.read_text(encoding="utf-8-sig")
    split = split_frontmatter(text)
    if split is None:
        what = "unterminated" if text.startswith("---\n") else "missing"
        report.error("E-FRONTMATTER", rel, f"{what} frontmatter")
        return None
    raw, body = split
    try:
        fm = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        report.error("E-FRONTMATTER", rel, f"frontmatter is not valid YAML: {exc}")
        return None
    if fm is None:
        fm = {}
    if not isinstance(fm, dict):
        report.error("E-FRONTMATTER", rel, "frontmatter is not a mapping")
        return None
    blocks: list[str] = []
    fence: str | None = None
    for line in body.splitlines():
        next_fence = update_fence(line, fence)
        inside_fence = fence is not None or next_fence is not None
        fence = next_fence
        if not inside_fence and (m := BLOCK_ID.search(line)):
            blocks.append(m.group(1))
    return Doc(path=path, rel=rel, fm=fm, body=body, blocks=blocks)


def load_docs(root: Path, folders: Iterable[str]) -> tuple[dict[str, Doc], Report]:
    """Every Markdown document under the given folders, keyed by its rel.

    A file that fails to parse is left out of the documents and recorded in the
    report, so that a caller can never lose one without saying so.
    """
    report = Report()
    docs: dict[str, Doc] = {}
    for folder in folders:
        for path in sorted((root / folder).rglob("*.md")):
            if doc := parse_doc(path, root, report):
                docs[doc.rel] = doc
    return docs, report


def load_references(
    root: Path, problems: list[str] | None = None, report: Report | None = None
) -> dict[str, dict]:
    """CSL records by id, over every JSON file in references/.

    The schema declares an array per file. A single record object is accepted
    as well, because a reference manager exporting one record may write it so.
    Malformed records and duplicate identities are reported even if no distillate
    uses them. An ambiguous id resolves to no record, so no caller silently takes
    the last record encountered. The optional text sink keeps inventory callers
    compatible, while validation receives typed findings through `report`.
    """
    records: dict[str, dict] = {}
    seen: dict[str, str] = {}

    def finding(code: str, rel: str, message: str) -> None:
        if problems is not None:
            problems.append(f"{rel}: {message}")
        if report is not None:
            report.error(code, rel, message)

    for path in sorted((root / REFERENCES_FOLDER).glob("*.json")):
        rel = path.relative_to(root).as_posix()
        try:
            # utf-8-sig like the Markdown loader, since reference managers on
            # Windows may write a byte order mark.
            loaded = json.loads(path.read_text(encoding="utf-8-sig"))
        except (json.JSONDecodeError, UnicodeError, OSError) as exc:
            finding("E-FRONTMATTER", rel, f"cannot read CSL JSON: {exc}")
            continue
        if not isinstance(loaded, (list, dict)):
            finding("E-FRONTMATTER", rel, "CSL JSON must be an array or record object")
            continue
        for index, record in enumerate(
            loaded if isinstance(loaded, list) else [loaded], 1
        ):
            location = f"{rel} record {index}"
            if not isinstance(record, dict):
                finding("E-FRONTMATTER", rel, f"record {index} is not a CSL object")
                continue
            identifier = record.get("id")
            if (
                not isinstance(identifier, (str, int))
                or isinstance(identifier, bool)
                or not str(identifier).strip()
            ):
                finding(
                    "E-FRONTMATTER",
                    rel,
                    f"record {index} needs a nonempty string or integer id",
                )
                continue
            key = str(identifier)
            if key in seen:
                records.pop(key, None)
                finding(
                    "E-DUPLICATE",
                    rel,
                    f"duplicate CSL id {key!r}, first in {seen[key]}",
                )
                continue
            seen[key] = location
            records[key] = record
    return records


def link_targets(text: str) -> list[tuple[str, str | None]]:
    return [(m.group(1).strip(), m.group(2)) for m in WIKILINK.finditer(text)]


def field_links(fm: dict, name: str) -> list[tuple[str, str | None]]:
    """The wikilink targets of one frontmatter field, whether it holds one value or a list.

    A value that is not a string contributes nothing here, which keeps a scalar
    from being iterated character by character; the validator reports such a
    value as E-FRONTMATTER.
    """
    raw = fm.get(name)
    values = raw if isinstance(raw, list) else [raw]
    return [
        link
        for value in values
        if isinstance(value, str)
        for link in link_targets(value)
    ]


def first_link(fm: dict, name: str) -> str | None:
    """The target of the first wikilink in one frontmatter field, None when it holds none."""
    links = field_links(fm, name)
    return links[0][0] if links else None


def representation_of(doc: Doc) -> str | None:
    """The target of a distillate's `representation` link, None when it names none.

    This is what makes a representation one that has a distillate, for the
    coverage check here and for the inventory alike, so the two cannot drift.
    """
    return first_link(doc.fm, "representation")


def source_identity(doc: Doc) -> tuple[str, ...] | None:
    """The source a distillate distils, None when it names none.

    A document or data distillate is identified by its representation, a
    publication distillate by its reference id together with the text version
    its quotation check ran on. E-DUPLICATE and the inventory both key on this.
    """
    source_type = doc.fm.get("source-type")
    if source_type == "publication":
        reference = doc.fm.get("reference")
        if not reference:
            return None
        return ("publication", str(reference), str(doc.fm.get("checked-against") or ""))
    if source_type in ("document", "data"):
        representation = representation_of(doc)
        return None if representation is None else ("representation", representation)
    return None


def h2_sections(body: str) -> list[tuple[str | None, list[str]]]:
    """The body cut at its H2 headings, in document order.

    Each part carries its heading line stripped and lowercased, None for the
    part before the first H2, and its lines without the heading itself.
    """
    sections: list[tuple[str | None, list[str]]] = [(None, [])]
    for line in body.splitlines():
        if line.startswith("## "):
            sections.append((line.strip().lower(), []))
        else:
            sections[-1][1].append(line)
    return sections


def statement_id(line: str) -> str | None:
    """The ID a statement line mints at its end, None when it mints none."""
    m = BLOCK_ID.search(line)
    return m.group(1) if m else None


def block_anchors(line: str) -> list[tuple[str, str]]:
    """The links of a statement line that carry a block anchor, as target and block."""
    return [(target, block) for target, block in link_targets(line) if block]


def computations(follow: list[str]) -> list[tuple[str, str]]:
    """The declared computations of a data statement, as command and stated result."""
    return [(m.group(1), m.group(2)) for f in follow if (m := COMPUTATION.search(f))]


def quotation_text(follow: list[str]) -> str:
    """The quotation block of a publication statement as one line of text.

    Validation holds this string against the declared form and review hands it
    to the reviewer as the passage, so both judge the same text.
    """
    return " ".join(
        line.lstrip()[1:].strip() for line in follow if line.lstrip().startswith(">")
    )


def _check_frontmatter(doc: Doc, report: Report) -> None:
    doctype = doc.fm.get("type")
    if doctype not in REQUIRED_FIELDS:
        report.error("E-FRONTMATTER", doc.rel, f"unknown or missing type: {doctype!r}")
        return
    for key in REQUIRED_FIELDS[doctype]:
        if key not in doc.fm:
            report.error("E-FRONTMATTER", doc.rel, f"missing required field: {key}")
    if not doc.rel.startswith(TYPE_FOLDER[doctype]):
        report.error(
            "E-FRONTMATTER", doc.rel, f"type {doctype} does not belong in this folder"
        )
    if (
        doctype in STATUS_VOCAB
        and "status" in doc.fm
        and doc.fm["status"] not in STATUS_VOCAB[doctype]
    ):
        report.error(
            "E-FRONTMATTER", doc.rel, f"illegal status value: {doc.fm['status']!r}"
        )
    source_type = doc.fm.get("source-type")
    if "source-type" in doc.fm and source_type not in SOURCE_TYPES:
        report.error("E-FRONTMATTER", doc.rel, f"illegal source-type: {source_type!r}")
    if (
        doctype == "representation"
        and source_type in REPRESENTATION_SUBFOLDER
        and doc.rel.startswith(TYPE_FOLDER[doctype])
        and not doc.rel.startswith(REPRESENTATION_SUBFOLDER[source_type])
    ):
        report.error(
            "E-FRONTMATTER",
            doc.rel,
            f"{source_type} representation must live under {REPRESENTATION_SUBFOLDER[source_type]}",
        )
    if (
        doctype == "distillate"
        and source_type in DISTILLATE_SUBFOLDER
        and doc.rel.startswith(TYPE_FOLDER[doctype])
        and not doc.rel.startswith(DISTILLATE_SUBFOLDER[source_type])
    ):
        report.error(
            "E-FRONTMATTER",
            doc.rel,
            f"{source_type} distillate must live under {DISTILLATE_SUBFOLDER[source_type]}",
        )
    if doctype == "representation":
        _check_representation_fields(doc, source_type, report)
    if doctype == "distillate" and doc.fm.get("status") == "superseded":
        successor = first_link(doc.fm, "superseded-by")
        if not successor:
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                "superseded distillate needs a superseded-by link",
            )
        elif _normalized_target(successor) == doc.rel:
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                "superseded distillate cannot supersede itself",
            )
    if doctype == "distillate" and source_type == "publication":
        if "channel" in doc.fm and doc.fm["channel"] not in PUBLICATION_CHANNELS:
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                f"illegal channel for a publication: {doc.fm['channel']!r}",
            )
        if not doc.fm.get("reference"):
            report.error(
                "E-FRONTMATTER", doc.rel, "publication distillate needs a reference id"
            )
    elif doctype == "distillate":
        if not doc.fm.get("representation"):
            report.error(
                "E-FRONTMATTER", doc.rel, "distillate needs a representation link"
            )
        # The channel of a document or data source is recorded once, on its
        # representation, so a second value here could only contradict it.
        if "channel" in doc.fm and source_type in ("document", "data"):
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                f"channel belongs to the representation, not to a {source_type} distillate",
            )
    if doctype == "moc" and "topic" in doc.fm:
        expected = "MOC-" + str(doc.fm["topic"]).replace(" ", "-")
        if doc.path.stem != expected:
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                f"topic map of topic {doc.fm['topic']!r} must be named {expected}.md",
            )
    for key in ("created", "updated"):
        if key in doc.fm and iso_date(doc.fm[key]) is None:
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                f"{key} records no ISO date: {doc.fm[key]!r}",
            )
    _check_link_fields(doc, report)


def _check_representation_fields(doc: Doc, source_type: object, report: Report) -> None:
    # A missing channel is already reported as a missing required field.
    if "channel" in doc.fm and doc.fm["channel"] not in CHANNELS:
        report.error(
            "E-FRONTMATTER", doc.rel, f"illegal channel: {doc.fm.get('channel')!r}"
        )
    if "metadata" in doc.fm and not isinstance(doc.fm["metadata"], dict):
        report.error("E-FRONTMATTER", doc.rel, "metadata must be a mapping")
    elif isinstance(doc.fm.get("metadata"), dict):
        metadata = doc.fm["metadata"]
        source_date = metadata.get("date")
        if (
            source_date is not None
            and source_date != ""
            and not _iso_partial_date(source_date)
        ):
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                f"metadata.date records no ISO 8601 date: {source_date!r}",
            )
        accessed = metadata.get("accessed")
        if accessed is not None and accessed != "" and iso_date(accessed) is None:
            report.error(
                "E-FRONTMATTER",
                doc.rel,
                f"metadata.accessed records no ISO date: {accessed!r}",
            )
    if source_type == "publication":
        report.error(
            "E-FRONTMATTER",
            doc.rel,
            "a publication has no Markdown representation; its record lives in references/",
        )
    for key in REPRESENTATION_FIELDS.get(str(source_type), ()):
        if key not in doc.fm:
            report.error("E-FRONTMATTER", doc.rel, f"missing required field: {key}")


def _check_link_fields(doc: Doc, report: Report) -> None:
    """A link field holds quoted wikilinks.

    Unquoted, `[[x]]` is a nested YAML list rather than a link, and a field read
    that way would silently carry no anchor at all.
    """
    for name in LINK_FIELDS:
        raw = doc.fm.get(name)
        if raw is None or raw == "" or raw == []:
            continue
        for value in raw if isinstance(raw, list) else [raw]:
            if not isinstance(value, str) or not WIKILINK.search(value):
                report.error(
                    "E-FRONTMATTER",
                    doc.rel,
                    f"{name} value is not a quoted wikilink: {value!r}",
                )


def _check_status_discipline(doc: Doc, report: Report) -> None:
    status = doc.fm.get("status")
    # Only an absent field defaults to the empty map, which E-FRONTMATTER already
    # reports. An empty list, an empty string or a null is not a map, and
    # coercing it to one would hide a malformed ledger.
    checked = doc.fm.get("checked", {})
    if not isinstance(checked, dict):
        report.error(
            "E-STATUS",
            doc.rel,
            f"checked must be a map of check name to date, not {checked!r}",
        )
        return
    required = (
        CHAPTER_REQUIRED_CHECKS if doc.fm.get("type") == "chapter" else REQUIRED_CHECKS
    )
    for check in required.get(status, ()):
        if check not in checked:
            report.error(
                "E-STATUS", doc.rel, f"status {status} without checked.{check}"
            )
    for name, value in checked.items():
        if iso_date(value) is None:
            report.error(
                "E-STATUS",
                doc.rel,
                f"checked.{name} records no ISO date: {value!r}",
            )


def iso_date(value: object) -> date | None:
    """A calendar date in the form YYYY-MM-DD, or the date YAML already parsed from it."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    text = str(value).strip()
    if not ISO_DATE.match(text):
        return None
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def _iso_partial_date(value: object) -> bool:
    """An ISO 8601 source date at year, month or day precision."""
    if iso_date(value) is not None:
        return True
    return (
        isinstance(value, (str, int))
        and not isinstance(value, bool)
        and bool(ISO_PARTIAL_DATE.match(str(value).strip()))
    )


def update_fence(line: str, fence: str | None) -> str | None:
    """Track fenced code blocks so lines inside them are not read as headings or footnotes."""
    stripped = line.lstrip()
    m = FENCE.match(stripped)
    if m is None:
        return fence
    marker = m.group(1)
    if fence is None:
        return marker
    if (
        marker[0] == fence[0]
        and len(marker) >= len(fence)
        and not stripped[len(marker) :].strip()
    ):
        return None
    return fence


def _check_staleness(doc: Doc, report: Report) -> None:
    """Checks older than the content they judge no longer cover the document.

    A document that carries no check date at all is in the state the ladder
    starts from and is not stale.
    """
    checked = doc.fm.get("checked")
    if not isinstance(checked, dict):
        return
    updated = iso_date(doc.fm.get("updated"))
    if updated is None:
        return
    for check, value in checked.items():
        check_date = iso_date(value)
        if check_date is not None and updated > check_date:
            report.warn(
                "W-STALE",
                doc.rel,
                f"updated {updated.isoformat()} is newer than {check} check {check_date.isoformat()}",
            )


def _check_ladder(doc: Doc, docs: dict[str, Doc], report: Report) -> None:
    """A document's status is the minimum of the states of its anchors.

    A check that ran on this document alone says nothing about the material it
    rests on, so one unreviewed anchor keeps the whole document at grounded.
    """
    field_name = ANCHOR_FIELD.get(doc.fm.get("type"))
    own = STATUS_RANK.get(doc.fm.get("status"), 0)
    if field_name is None or own == 0:
        return
    for target, _ in field_links(doc.fm, field_name):
        other = docs.get(target)
        if other is None:
            # A target that is no loaded document has no status, so the minimum
            # is undefined and a rung above grounded cannot stand. E-ANCHOR or
            # E-LAYER may speak about the same link, but neither reliably does
            # (an original in 00_sources/ is never resolved, a non-Markdown file
            # resolves), so the ladder raises its own finding as the gate.
            report.error(
                "E-LADDER",
                doc.rel,
                f"status {doc.fm['status']} rests on {target}, "
                "whose status cannot be read",
            )
            continue
        if STATUS_RANK.get(other.fm.get("status"), 0) < own:
            report.error(
                "E-LADDER",
                doc.rel,
                f"status {doc.fm['status']} above its anchor {target} "
                f"at status {other.fm.get('status')!r}",
            )


def _normalized_target(target: str) -> str | None:
    """Vault-relative POSIX path for a link target, or None if it escapes the vault."""
    raw = target.replace("\\", "/").strip()
    if not raw or Path(raw).is_absolute() or raw.startswith("/"):
        return None
    normalized = posixpath.normpath(raw)
    if normalized == ".." or normalized.startswith("../"):
        return None
    return normalized


def _resolve_anchor(
    target: str,
    block: str | None,
    docs: dict[str, Doc],
    root: Path,
    doc: Doc,
    report: Report,
) -> None:
    # Originals are local only and absent on a clone, so resolving them would make
    # the verdict depend on the machine. Where a layer rule applies, E-LAYER
    # rejects such a link instead, which is decidable everywhere.
    normalized = _normalized_target(target)
    if normalized is None:
        report.error("E-ANCHOR", doc.rel, f"link target does not exist: {target}")
        return
    if normalized.startswith(SOURCE_LAYER):
        return
    if target not in docs:
        md_path = (root / f"{normalized}.md").resolve()
        raw_path = (root / normalized).resolve()
        md_exists = md_path.is_relative_to(root) and md_path.exists()
        raw_exists = raw_path.is_relative_to(root) and raw_path.exists()
        if not md_exists and not raw_exists:
            report.error("E-ANCHOR", doc.rel, f"link target does not exist: {target}")
        return
    if block is not None and block not in docs[target].blocks:
        report.error("E-ANCHOR", doc.rel, f"block ^{block} not found in {target}")


def _check_layer(
    target: str, expected: str, what: str, doc: Doc, report: Report
) -> None:
    """An anchor may only point one layer down, into the layer that grounds it.

    An original in 00_sources/ is no exception. Only the `source` field of a
    Markdown representation names one, and that field is never layer-checked.
    """
    normalized = _normalized_target(target)
    if normalized is None or not normalized.startswith(expected):
        report.error(
            "E-LAYER",
            doc.rel,
            f"{what} must anchor in {expected}, but points to {target}",
        )


def _frontmatter_links(doc: Doc) -> list[tuple[str, str, str | None]]:
    """Link targets of the frontmatter fields that name other files of the vault."""
    return [
        (name, target, block)
        for name in RESOLVED_LINK_FIELDS
        for target, block in field_links(doc.fm, name)
    ]


def _check_frontmatter_links(
    doc: Doc, docs: dict[str, Doc], root: Path, report: Report
) -> None:
    for name, target, block in _frontmatter_links(doc):
        _resolve_anchor(target, block, docs, root, doc, report)
        _check_layer(target, LINK_FIELD_LAYER[name], name, doc, report)


def _check_duplicate_ids(doc: Doc, report: Report) -> None:
    doctype = doc.fm.get("type")
    if doctype == "representation":
        ids, label = doc.blocks, "block ID"
    elif doctype == "distillate":
        ids = [
            sid for line, _ in statement_lines(doc.body) if (sid := statement_id(line))
        ]
        label = "statement ID"
    else:
        return
    for dup, count in sorted(Counter(ids).items()):
        if count > 1:
            report.error("E-DUPLICATE", doc.rel, f"duplicate {label}: ^{dup}")


def _check_placeholders(
    root: Path, report: Report, paths: list[Path] | None = None
) -> None:
    """Template tokens that survived instantiation, in content and in the layers around it."""
    if paths is None:
        paths = [
            p
            for folder in CONTENT_FOLDERS
            for p in sorted((root / folder).rglob("*.md"))
        ]
        paths += sorted((root / "knowledge").glob("*.md"))
        paths += [root / name for name in PLACEHOLDER_SCAN_FILES]
    for path in paths:
        if not path.is_file():
            continue
        seen: set[str] = set()
        for m in PLACEHOLDER.finditer(path.read_text(encoding="utf-8-sig")):
            name = m.group(1)
            if name in seen:
                continue
            seen.add(name)
            report.warn(
                "W-PLACEHOLDER",
                path.relative_to(root).with_suffix("").as_posix(),
                f"unfilled template placeholder: {{{{{name}}}}}",
            )


def statement_lines(body: str) -> list[tuple[str, list[str]]]:
    """Top-level bullets of the Core statements section, each with its indented follow-up lines."""
    statements: list[tuple[str, list[str]]] = []
    for heading, lines in h2_sections(body):
        if heading != CORE_STATEMENTS:
            continue
        for line in lines:
            if line.startswith("- "):
                statements.append((line, []))
            elif line.startswith((" ", "\t")) and statements:
                statements[-1][1].append(line)
    return statements


def _ids_outside_core_statements(body: str) -> list[str]:
    """IDs a distillate mints anywhere but in its Core statements section.

    Every ID in a distillate is citable from the assertion layer, so an ID on an
    appraisal line would let a judgment of this vault be grounded in as if the
    source had made it.
    """
    return [
        sid
        for heading, lines in h2_sections(body)
        if heading != CORE_STATEMENTS
        for line in lines
        if (sid := statement_id(line))
    ]


def _own_representation(doc: Doc, docs: dict[str, Doc]) -> str | None:
    """The representation a document distillate's statements must anchor into.

    None when the link is missing, dead or outside the representation layer,
    because E-FRONTMATTER, E-ANCHOR or E-LAYER already speak about that, and a
    comparison against a target that is not there would only repeat them.
    """
    target = representation_of(doc)
    normalized = _normalized_target(target) if target is not None else None
    if (
        target not in docs
        or normalized is None
        or not normalized.startswith(REPRESENTATION_LAYER)
    ):
        return None
    return target


def _check_distillate(
    doc: Doc,
    docs: dict[str, Doc],
    reference_ids: set[str],
    root: Path,
    report: Report,
    run_computations: bool,
) -> None:
    source_type = doc.fm.get("source-type")
    statements = statement_lines(doc.body)
    if not statements:
        report.error("E-STATEMENT", doc.rel, "no core statements found")
    for stray in _ids_outside_core_statements(doc.body):
        report.error(
            "E-STATEMENT",
            doc.rel,
            f"ID ^{stray} minted outside the Core statements section",
        )
    if source_type == "publication":
        if doc.fm.get("reference") and str(doc.fm["reference"]) not in reference_ids:
            report.error(
                "E-ANCHOR",
                doc.rel,
                f"reference id not in references/: {doc.fm['reference']}",
            )
        checked = doc.fm.get("checked")
        if not isinstance(checked, dict):
            checked = {}  # E-STATUS reports the malformed ledger itself
        if "quote" not in checked:
            report.error(
                "E-QUOTE", doc.rel, "quotation check not recorded (checked.quote)"
            )
        elif not doc.fm.get("checked-against"):
            report.warn(
                "W-VERSION",
                doc.rel,
                "checked.quote names no text version it ran on (checked-against)",
            )
    own = _own_representation(doc, docs) if source_type == "document" else None
    for line, follow in statements:
        short = line.strip()[:60]
        if statement_id(line) is None:
            report.error(
                "E-STATEMENT", doc.rel, f"core statement without statement ID: {short}"
            )
        anchored = [t for t, _ in block_anchors(line)]
        # Every block anchor of a statement, whatever the source type, binds to
        # the representation layer, and a link to an original is never grounding.
        for target in anchored + [
            t
            for t, block in link_targets(line)
            if block is None
            and (n := _normalized_target(t)) is not None
            and n.startswith(SOURCE_LAYER)
        ]:
            _check_layer(
                target, REPRESENTATION_LAYER, "distillate statement", doc, report
            )
        if source_type == "document":
            _check_document_anchor(doc, anchored, own, short, report)
        elif source_type == "publication":
            if not QUOTATION.match(quotation_text(follow)):
                report.error(
                    "E-STATEMENT",
                    doc.rel,
                    "core statement without a quotation in the form "
                    f'"<verbatim>" (<identifier>): {short}',
                )
        elif source_type == "data":
            declared = computations(follow)
            if not declared:
                report.error(
                    "E-STATEMENT",
                    doc.rel,
                    f"core statement without computation: {short}",
                )
            for command, stated in declared:
                _check_computation(command, stated, root, doc, report, run_computations)


def _check_document_anchor(
    doc: Doc, anchored: list[str], own: str | None, short: str, report: Report
) -> None:
    """A document statement carries exactly one block anchor, into its own source."""
    if not anchored:
        report.error(
            "E-STATEMENT", doc.rel, f"core statement without block anchor: {short}"
        )
        return
    if len(anchored) > 1:
        report.error(
            "E-STATEMENT",
            doc.rel,
            f"core statement carries {len(anchored)} block anchors, not exactly one: {short}",
        )
    for target in anchored:
        # A target outside the representation layer is E-LAYER's finding.
        normalized = _normalized_target(target)
        if (
            own
            and normalized is not None
            and normalized.startswith(REPRESENTATION_LAYER)
            and target != own
        ):
            report.error(
                "E-STATEMENT",
                doc.rel,
                f"core statement anchors into {target}, not into its representation {own}",
            )


def _check_computation(
    command: str,
    stated: str,
    root: Path,
    doc: Doc,
    report: Report,
    run_computations: bool,
) -> None:
    parts = command.split()
    index = next((i for i, part in enumerate(parts) if part.endswith(".py")), None)
    if index is None:
        report.error(
            "E-COMPUTATION", doc.rel, f"no script named in computation: {command}"
        )
        return
    named = parts[index].replace("\\", "/")
    if parts[index + 1 :]:
        report.error(
            "E-COMPUTATION",
            doc.rel,
            f"computation script takes no arguments: {command}",
        )
        return
    # Trust boundary: the validator executes what the vault names, and CI runs
    # it on every push, so a script that does not resolve into the analysis
    # folder is refused before existence is even checked. Resolving first keeps
    # a `..` segment from walking out of it.
    script = (root / named).resolve()
    if not script.is_relative_to((root / ANALYSIS_FOLDER).resolve()):
        report.error(
            "E-COMPUTATION",
            doc.rel,
            f"computation script outside {ANALYSIS_FOLDER}: {named}",
        )
        return
    if not script.is_file():
        report.error("E-COMPUTATION", doc.rel, f"computation script missing: {named}")
        return
    if not run_computations:
        return
    try:
        # UTF-8 on both ends, or a script printing non-ASCII fails under the
        # Windows code page while it passes on Linux CI.
        result = subprocess.run(
            [sys.executable, str(script)],
            cwd=root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "PYTHONUTF8": "1"},
            timeout=COMPUTATION_TIMEOUT,
            check=False,
        )
    except subprocess.TimeoutExpired:
        report.error(
            "E-COMPUTATION",
            doc.rel,
            f"computation timed out after {COMPUTATION_TIMEOUT}s: {named}",
        )
        return
    if result.returncode != 0:
        report.error(
            "E-COMPUTATION",
            doc.rel,
            f"computation failed: {named}: {result.stderr.strip()[:120]}",
        )
    elif result.stdout.strip() != stated:
        report.error(
            "E-COMPUTATION",
            doc.rel,
            f"stated result {stated!r} but computation yields {result.stdout.strip()!r}",
        )


def _check_topics(doc: Doc, topic_names: set[str], report: Report) -> None:
    # The target, not the alias, is compared, so an alias cannot slip a name
    # past the controlled set.
    for topic, _ in field_links(doc.fm, "topics"):
        if topic not in topic_names:
            report.error(
                "E-TOPIC", doc.rel, f"topic outside the controlled topic set: {topic}"
            )


def _check_assertion(doc: Doc, docs: dict[str, Doc], report: Report) -> None:
    statement_section = next(
        (
            lines
            for heading, lines in h2_sections(doc.body)
            if heading == "## statement"
        ),
        None,
    )
    if statement_section is None or not "\n".join(statement_section).strip():
        report.error(
            "E-STATEMENT",
            doc.rel,
            "assertion needs a non-empty Statement section",
        )
    grounding = field_links(doc.fm, "grounding")
    if not grounding:
        report.error(
            "E-GROUNDING", doc.rel, "assertion without a single grounding anchor"
        )
    for target, block in grounding:
        if block is None:
            report.error(
                "E-ANCHOR", doc.rel, f"grounding without statement anchor: {target}"
            )
    # The layer of each grounding and contested-with link is judged with the
    # other link fields, so a counterpart outside 30_assertions/ is E-LAYER's.
    contested = [target for target, _ in field_links(doc.fm, "contested-with")]
    if doc.fm.get("status") == "contested" and not contested:
        report.error(
            "E-CONTESTED", doc.rel, "contested assertion without contested-with links"
        )
    for target in contested:
        normalized = _normalized_target(target)
        if normalized is None or not normalized.startswith(ASSERTION_LAYER):
            continue
        other = docs.get(target)
        if other is None:
            report.error(
                "E-CONTESTED", doc.rel, f"contested counterpart missing: {target}"
            )
            continue
        back = [t for t, _ in field_links(other.fm, "contested-with")]
        if doc.rel not in back:
            report.error(
                "E-CONTESTED",
                doc.rel,
                f"one-sided contested relation: {target} does not link back",
            )
        if other.fm.get("status") != "contested":
            report.error(
                "E-CONTESTED",
                doc.rel,
                f"contested counterpart {target} is not itself at status contested",
            )


def _check_contested_coverage(
    doc: Doc, docs: dict[str, Doc], grounded: set[str], report: Report
) -> None:
    """A chapter that takes one side of a contested pair reads as settled.

    Where the sources disagree, the vault holds two assertions linked to each
    other; naming one of them and none of its counterparts turns the dispute
    into a finding the chapter does not have.
    """
    for target in sorted(grounded):
        other = docs.get(target)
        if other is None or other.fm.get("status") != "contested":
            continue
        counterparts = {t for t, _ in field_links(other.fm, "contested-with")}
        if counterparts and not counterparts & grounded:
            report.warn(
                "W-CONTESTED",
                doc.rel,
                f"grounds in the contested assertion {target} without any of its "
                f"counterparts ({', '.join(sorted(counterparts))})",
            )


def _check_chapter(doc: Doc, docs: dict[str, Doc], report: Report) -> None:
    defs: dict[str, str] = {}
    body_lines = []
    current: str | None = None  # the footnote an indented line continues
    fence: str | None = None
    for line in doc.body.splitlines():
        next_fence = update_fence(line, fence)
        if fence is not None or next_fence is not None:
            fence = next_fence
            current = None
            body_lines.append(line)
            continue
        if m := FOOTNOTE_DEF.match(line):
            current = m.group(1)
            if current in defs:
                report.error(
                    "E-FOOTNOTE",
                    doc.rel,
                    f"duplicate footnote definition [^{current}]",
                )
            defs[current] = m.group(2)
        elif current is not None and line.startswith((" ", "\t")):
            # A definition may wrap, and its wikilink with it, so the keyword
            # and the target are judged on the joined text.
            if line.strip():
                defs[current] = f"{defs[current]} {line.strip()}".strip()
        else:
            if line.strip():
                current = None
            body_lines.append(line)
    refs: set[str] = set()
    ref_fence: str | None = None
    for line in body_lines:
        next_fence = update_fence(line, ref_fence)
        inside_fence = ref_fence is not None or next_fence is not None
        ref_fence = next_fence
        if not inside_fence:
            refs.update(m.group(1) for m in FOOTNOTE_REF.finditer(line))
    for ref in sorted(refs - set(defs)):
        report.error("E-FOOTNOTE", doc.rel, f"footnote [^{ref}] used but never defined")
    for unused in sorted(set(defs) - refs):
        report.error(
            "E-FOOTNOTE", doc.rel, f"footnote [^{unused}] defined but never used"
        )

    grounded_assertions: set[str] = set()
    posit_count = 0
    for key, text in defs.items():
        if text.startswith("Grounded in"):
            targets = [t for t, _ in link_targets(text)]
            if not targets:
                report.error(
                    "E-FOOTNOTE", doc.rel, f"footnote [^{key}] grounds in no assertion"
                )
            for target in targets:
                grounded_assertions.add(target)
                _check_layer(target, ASSERTION_LAYER, "chapter footnote", doc, report)
                other = docs.get(target)
                normalized = _normalized_target(target)
                # A target outside the layer is E-LAYER's, a dead one E-ANCHOR's.
                if (
                    other is not None
                    and other.fm.get("type") != "assertion"
                    and normalized is not None
                    and normalized.startswith(ASSERTION_LAYER)
                ):
                    report.error(
                        "E-FOOTNOTE",
                        doc.rel,
                        f"footnote [^{key}] grounds in {target}, which is not an assertion",
                    )
        elif text.startswith("Posit:"):
            posit_count += 1
        else:
            report.error(
                "E-FOOTNOTE",
                doc.rel,
                f"footnote [^{key}] starts with neither 'Grounded in' nor 'Posit:'",
            )

    mirror = {target for target, _ in field_links(doc.fm, "assertions")}
    if mirror != grounded_assertions:
        report.error(
            "E-MIRROR",
            doc.rel,
            f"frontmatter assertions {sorted(mirror)} != footnote assertions {sorted(grounded_assertions)}",
        )
    if doc.fm.get("posits") != posit_count:
        report.error(
            "E-MIRROR",
            doc.rel,
            f"frontmatter posits {doc.fm.get('posits')} != {posit_count} posit footnotes",
        )
    _check_contested_coverage(doc, docs, grounded_assertions, report)
    _check_chapter_aliases(doc, defs, docs, report)

    # A heading line closes the paragraph before it and is no prose itself, so
    # prose that follows a heading without a blank line is still judged.
    # Lines inside fenced code blocks never act as headings.
    paragraph = []
    fence = None
    for line in [*body_lines, ""]:
        next_fence = update_fence(line, fence)
        inside_fence = fence is not None or next_fence is not None
        fence = next_fence
        if inside_fence or (line.strip() and not line.startswith("#")):
            if line.strip() or inside_fence:
                paragraph.append(line)
            continue
        text = " ".join(paragraph)
        if paragraph and not FOOTNOTE_REF.search(text):
            report.warn(
                "W-UNANCHORED",
                doc.rel,
                f"paragraph without any footnote marker: {text[:60]}",
            )
        paragraph = []


def _check_moc_reachability(
    docs: dict[str, Doc], report: Report, scope: dict[str, Doc]
) -> None:
    mocs = [d for d in docs.values() if d.fm.get("type") == "moc"]
    listed = {target for moc in mocs for target, _ in link_targets(moc.body)}
    for doc in scope.values():
        if doc.fm.get("type") == "assertion" and doc.rel not in listed:
            report.error("E-ORPHAN", doc.rel, "assertion reachable from no topic map")


def _grounding_set(doc: Doc) -> frozenset[tuple[str, str | None]]:
    return frozenset(field_links(doc.fm, "grounding"))


def _check_duplicate_grounding(docs: dict[str, Doc], report: Report) -> None:
    """Two assertions on the same anchors say one thing twice.

    Where one anchor set contains the other, the narrower assertion carries
    nothing its counterpart does not already carry, and the two are either the
    same statement or one of them reaches past its evidence. Which of the two it
    is, is a decision for a person, so the finding is a warning. Comparison is
    over the exact anchor sets; an assertion without any anchor is left out,
    because the empty set is contained in every other and E-GROUNDING already
    speaks about it.
    """
    assertions = sorted(
        (
            (doc.rel, anchors)
            for doc in docs.values()
            if doc.fm.get("type") == "assertion" and (anchors := _grounding_set(doc))
        ),
    )
    for index, (rel, anchors) in enumerate(assertions):
        for other_rel, other in assertions[index + 1 :]:
            if anchors == other:
                narrow, wide = rel, other_rel
                relation = "rests on the same grounding anchors as"
            elif anchors < other or other < anchors:
                narrow, wide = (rel, other_rel) if anchors < other else (other_rel, rel)
                relation = "rests on grounding anchors contained in those of"
            else:
                continue
            report.warn("W-DUPLICATE-GROUNDING", narrow, f"{relation} {wide}")


def _check_duplicate_sources(docs: dict[str, Doc], report: Report) -> None:
    """One distillate per representation or explicitly named publication version."""
    groups: dict[tuple[str, ...], list[str]] = {}
    for rel, doc in sorted(docs.items()):
        if doc.fm.get("type") != "distillate":
            continue
        # A missing identity or an unknown source type is E-FRONTMATTER's.
        if (key := source_identity(doc)) is not None:
            groups.setdefault(key, []).append(rel)
    for identity, group in groups.items():
        if len(group) < 2:
            continue
        for rel in group:
            others = ", ".join(other for other in group if other != rel)
            report.error(
                "E-DUPLICATE",
                rel,
                f"source identity {identity[1:]!r} already has another distillate: {others}",
            )


def _check_chapter_aliases(
    doc: Doc, defs: dict[str, str], docs: dict[str, Doc], report: Report
) -> None:
    """A footnote alias is read as the title of what it cites.

    Where the alias differs from the H1 of the assertion, the chapter tells the
    reader something the anchor does not say, and the drift is invisible in the
    rendered text.
    """
    for key, text in defs.items():
        if not text.startswith("Grounded in"):
            continue
        for match in WIKILINK.finditer(text):
            if match.group(3) is None:
                continue
            target, alias = match.group(1).strip(), match.group(3).strip()
            other = docs.get(target)
            if other is None:
                continue  # E-ANCHOR speaks about the target that does not exist
            title = H1.search(other.body)
            if title is None or title.group(1).strip() == alias:
                continue
            report.warn(
                "W-ALIAS",
                doc.rel,
                f"footnote [^{key}] renames {target} as {alias!r}, "
                f"whose title reads {title.group(1).strip()!r}",
            )


def _check_chain_populated(docs: dict[str, Doc], report: Report) -> None:
    """A vault whose production chain holds no document gave every content check an empty subject.

    Topic maps do not count. Instantiation writes one per topic into 30_assertions,
    so counting them would silence the finding for exactly the fresh vault it is for.
    """
    content = (
        doc
        for doc in docs.values()
        if doc.rel.startswith(CHAIN_FOLDERS) and doc.fm.get("type") != "moc"
    )
    if not any(content):
        report.warn(
            "W-EMPTY",
            ".",
            f"no document in the production chain ({' → '.join(CHAIN_FOLDERS)}); "
            "no content check had a subject",
        )


def anchored_blocks(docs: dict[str, Doc]) -> dict[str, set[str]]:
    """Per representation the blocks that some distillate core statement anchors."""
    anchored: dict[str, set[str]] = {}
    for doc in docs.values():
        if doc.fm.get("type") != "distillate":
            continue
        for line, _ in statement_lines(doc.body):
            for target, block in block_anchors(line):
                anchored.setdefault(target, set()).add(block)
    return anchored


def _check_coverage(docs: dict[str, Doc], report: Report, minimum: float) -> None:
    """A source whose blocks mostly carry no distillate anchor is not exhausted.

    The chain checks downwards, whether every statement has a passage, and
    nothing in it asks whether the passages were used. Every block was stamped
    as anchor-relevant at ingest, so each unanchored one is a candidate the
    distillate left behind. Only a representation that has a distillate at all
    is judged, meaning one that some distillate names in its `representation`
    link, the same determination the inventory makes. Before that, the
    inventory already says `ingested`. A distillate that anchors none of the
    blocks of its representation is judged too, at coverage zero.
    """
    if minimum <= 0:
        return
    anchored = anchored_blocks(docs)
    distilled = {
        representation_of(doc)
        for doc in docs.values()
        if doc.fm.get("type") == "distillate"
    }
    for doc in docs.values():
        if doc.fm.get("type") != "representation" or not doc.blocks:
            continue
        if doc.fm.get("source-type") != "document" or doc.rel not in distilled:
            continue
        blocks = set(doc.blocks)
        total, used = len(blocks), len(anchored.get(doc.rel, set()) & blocks)
        if used / total < minimum:
            report.warn(
                "W-COVERAGE",
                doc.rel,
                f"{total - used} of {total} blocks anchored by no distillate "
                f"statement (coverage {used / total:.2f} below {minimum})",
            )


def _file_digests(path: Path) -> set[str]:
    """The SHA-256 of the bytes on disk and of the same bytes with LF line ends.

    A git checkout with autocrlf turns the LF of a text file into CRLF, which
    changes no content but every digest, so a digest recorded over the committed
    form must still match a Windows working tree. A binary original matches by
    its raw bytes, the digest sha256sum prints.
    """
    data = path.read_bytes()
    return {
        hashlib.sha256(data).hexdigest(),
        hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest(),
    }


def _check_manifest(root: Path, docs: dict[str, Doc], report: Report) -> None:
    """A representation is never edited after ingest, which only a digest can show.

    The manifest is optional. Once it exists, every entry must hold, and every
    Markdown representation as well as every referenced data file under
    10_markdown/data/ must be listed, so that an unlisted file cannot escape
    the check.
    """
    path = root / MANIFEST_FILE
    if not path.is_file():
        return
    try:
        manifest = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        report.error("E-MANIFEST", MANIFEST_FILE, f"not valid JSON: {exc}")
        return
    files = manifest.get("files") if isinstance(manifest, dict) else None
    if not isinstance(files, list):
        report.error("E-MANIFEST", MANIFEST_FILE, "no files list")
        return
    listed: set[str] = set()
    for index, entry in enumerate(files):
        rel = entry.get("path") if isinstance(entry, dict) else None
        digest = entry.get("sha256") if isinstance(entry, dict) else None
        if not isinstance(rel, str) or not (
            isinstance(digest, str) and SHA256_HEX.match(digest)
        ):
            report.error(
                "E-MANIFEST",
                MANIFEST_FILE,
                f"entry {index} needs a string path and a 64-hex sha256",
            )
            continue
        listed.add(rel)
        target = (root / rel).resolve()
        # A path that leaves the vault is treated as absent, so the manifest
        # cannot make the validator hash files outside the root it was given.
        if not target.is_relative_to(root) or not target.is_file():
            report.error(
                "E-MANIFEST", MANIFEST_FILE, f"listed path does not exist: {rel}"
            )
        elif digest not in _file_digests(target):
            report.error("E-MANIFEST", MANIFEST_FILE, f"sha256 differs for {rel}")
    representations = sorted(
        p.relative_to(root).as_posix()
        for p in (root / REPRESENTATION_LAYER).rglob("*.md")
    )
    for rel in representations:
        if rel not in listed:
            report.warn(
                "W-MANIFEST",
                rel.removesuffix(".md"),
                f"Markdown representation not listed in {MANIFEST_FILE}",
            )
    data_files: set[str] = set()
    for doc in docs.values():
        if (
            doc.fm.get("type") == "representation"
            and doc.fm.get("source-type") == "data"
        ):
            target_rel = first_link(doc.fm, "data")
            normalized = _normalized_target(target_rel) if target_rel else None
            if normalized and normalized.startswith(DATA_FOLDER):
                target_path = (root / normalized).resolve()
                if target_path.is_relative_to(root) and target_path.is_file():
                    data_files.add(normalized)
    for rel in sorted(data_files):
        if rel not in listed:
            report.warn(
                "W-MANIFEST",
                rel,
                f"data file not listed in {MANIFEST_FILE}",
            )


def _check_output_present(docs: dict[str, Doc], report: Report) -> None:
    """A validator must not report green on a contract that had no subject."""
    if not any(doc.fm.get("type") == "chapter" for doc in docs.values()):
        report.warn(
            "W-NO-OUTPUT",
            "40_output/",
            "no chapter document; the footnote contract does not take effect in this instance",
        )


def _resolve_chapter(spec: str, root: Path, docs: dict[str, Doc]) -> Doc | None:
    """A chapter named by root-relative path, by absolute path, or by bare slug."""
    raw = str(spec).replace("\\", "/").strip()
    if Path(raw).is_absolute():
        try:
            raw = Path(raw).resolve().relative_to(root).as_posix()
        except ValueError:
            return None
    raw = raw.removesuffix(".md").strip("/")
    for rel in (raw, f"{TYPE_FOLDER['chapter']}/{raw}"):
        doc = docs.get(rel)
        if doc is not None and doc.fm.get("type") == "chapter":
            return doc
    return None


def _chapter_grounded_targets(body: str) -> set[str]:
    """Assertion targets named by `Grounded in` footnotes of a chapter."""
    defs: dict[str, str] = {}
    current: str | None = None
    fence: str | None = None
    for line in body.splitlines():
        next_fence = update_fence(line, fence)
        if fence is not None or next_fence is not None:
            fence = next_fence
            current = None
            continue
        if m := FOOTNOTE_DEF.match(line):
            current = m.group(1)
            defs[current] = m.group(2)
        elif current is not None and line.startswith((" ", "\t")):
            if line.strip():
                defs[current] = f"{defs[current]} {line.strip()}".strip()
        elif line.strip():
            current = None
    return {
        target
        for text in defs.values()
        if text.startswith("Grounded in")
        for target, _ in link_targets(text)
    }


def _links_below(doc: Doc) -> set[str]:
    """Grounding link targets of a document pointing into the layer directly beneath it."""
    doctype = doc.fm.get("type")
    below = LAYER_BELOW.get(doctype)
    if below is None:
        return set()
    targets: set[str] = set()
    if doctype == "chapter":
        targets |= {t for t, _ in field_links(doc.fm, "assertions")}
        targets |= _chapter_grounded_targets(doc.body)
    elif doctype == "assertion":
        targets |= {t for t, _ in field_links(doc.fm, "grounding")}
    elif doctype == "distillate":
        targets |= {t for t, _ in field_links(doc.fm, "representation")}
        targets |= {
            t for line, _ in statement_lines(doc.body) for t, _ in block_anchors(line)
        }
    return {
        n
        for target in targets
        if (n := _normalized_target(target)) is not None and n.startswith(below)
    }


def _chapter_scope(chapter: Doc, docs: dict[str, Doc]) -> dict[str, Doc]:
    """The chapter plus, transitively, the documents it grounds in.

    Traversal follows only anchors that point one layer down, the direction the
    schema allows, so a sideways link into a neighbouring branch does not widen
    the scope.
    """
    scope = {chapter.rel: chapter}
    queue = [chapter]
    while queue:
        current = queue.pop()
        for target in sorted(_links_below(current)):
            if target in docs and target not in scope:
                scope[target] = docs[target]
                queue.append(docs[target])
    return scope


def validate(
    root: Path,
    run_computations: bool = True,
    chapter: str | None = None,
    min_coverage: float = DEFAULT_MIN_COVERAGE,
) -> Report:
    # Resolved, because the chapter lookup and the computation trust boundary
    # compare resolved paths against it.
    root = Path(root).resolve()
    docs, report = load_docs(root, CONTENT_FOLDERS)
    reference_ids = set(load_references(root, report=report))
    topic_names = {
        str(d.fm.get("topic")) for d in docs.values() if d.fm.get("type") == "moc"
    }

    scope = docs
    if chapter is not None:
        target_doc = _resolve_chapter(chapter, root, docs)
        if target_doc is None:
            report.errors.clear()
            report.warnings.clear()
            report.error("E-SCOPE", str(chapter), "no chapter document of this name")
            return report
        report.chapter_status = str(target_doc.fm.get("status") or "unknown")
        scope = _chapter_scope(target_doc, docs)
        # A document that failed to parse is in no scope, so keep the parse
        # findings of those the scope anchors into.
        reachable = set(scope) | {
            t for doc in scope.values() for t in _links_below(doc)
        }
        report.errors = [e for e in report.errors if e[1] in reachable]
        report.warnings = [w for w in report.warnings if w[1] in reachable]

    for doc in scope.values():
        _check_frontmatter(doc, report)
        _check_frontmatter_links(doc, docs, root, report)
        _check_duplicate_ids(doc, report)
        doctype = doc.fm.get("type")
        if doctype in ("distillate", "assertion", "chapter"):
            _check_status_discipline(doc, report)
            _check_staleness(doc, report)
            _check_ladder(doc, docs, report)
        if doctype in ("distillate", "assertion"):
            _check_topics(doc, topic_names, report)
        if doctype == "distillate":
            _check_distillate(doc, docs, reference_ids, root, report, run_computations)
        elif doctype == "assertion":
            _check_assertion(doc, docs, report)
        elif doctype == "chapter":
            _check_chapter(doc, docs, report)
        for target, block in link_targets(doc.body):
            if block is not None or target.startswith(CONTENT_FOLDERS):
                _resolve_anchor(target, block, docs, root, doc, report)
    _check_moc_reachability(docs, report, scope)
    _check_duplicate_sources(scope, report)
    _check_duplicate_grounding(scope, report)
    if chapter is None:
        _check_placeholders(root, report)
        _check_chain_populated(docs, report)
        _check_output_present(docs, report)
        _check_coverage(docs, report, min_coverage)
        _check_manifest(root, docs, report)
    else:
        _check_placeholders(root, report, [doc.path for doc in scope.values()])
    return report


def _share(value: str) -> float:
    """A share between 0 and 1, the only range in which a coverage threshold means anything."""
    try:
        share = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a number: {value!r}") from None
    if not 0 <= share <= 1:
        raise argparse.ArgumentTypeError(f"must lie between 0 and 1: {value}")
    return share


def main() -> int:
    utf8_console()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", type=Path, help="vault root directory")
    parser.add_argument(
        "--no-computations",
        action="store_true",
        help="skip re-running data anchors",
    )
    parser.add_argument(
        "--chapter",
        metavar="40_output/<slug>",
        help="judge one chapter and the chain it hangs on, path or slug",
    )
    parser.add_argument(
        "--min-coverage",
        type=_share,
        default=DEFAULT_MIN_COVERAGE,
        metavar="SHARE",
        help="share of a document's blocks distillates must anchor; 0 disables",
    )
    args = parser.parse_args()

    report = validate(
        args.root,
        run_computations=not args.no_computations,
        chapter=args.chapter,
        min_coverage=args.min_coverage,
    )
    for code, rel, message in report.errors:
        print(f"ERROR {code} {rel}: {message}", file=sys.stderr)
    for code, rel, message in report.warnings:
        print(f"WARN {code} {rel}: {message}", file=sys.stderr)
    print(f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    if args.chapter:
        print(f"not decidable per chapter, left out: {', '.join(VAULT_WIDE_CHECKS)}")
        clean = not report.errors and not report.warnings
        verdict = "FORM-CLEAN" if clean else "NOT CLEAN"
        status_note = (
            f" (status: {report.chapter_status})" if report.chapter_status else ""
        )
        print(f"CHAPTER {verdict} {args.chapter}{status_note}")
        return 0 if clean else 1
    if not report.errors:
        print("OK vault conforms to its schema")
    return 1 if report.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
