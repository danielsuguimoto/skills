#!/usr/bin/env python3
"""Render a PR test report from JSON on stdin."""

import html
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import quote, urlsplit


SCENARIO_STATUSES = {"PASSED", "FAILED", "BLOCKED", "DEFERRED"}
FINDING_STATUSES = SCENARIO_STATUSES | {"UNVERIFIED", "PROOF GAP", "INCOMPLETE"}


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected a nonempty string")
    return html.escape(value).replace("\n", "<br>\n")


def status(value, allowed):
    if value not in allowed:
        raise ValueError(f"invalid status: {value!r}")
    key = value.lower().replace(" ", "-")
    return f'<span class="status" data-status="{key}">{text(value)}</span>'


def fields(values):
    if not isinstance(values, dict):
        raise ValueError("fields must be an object")
    entries = []
    for key, value in values.items():
        if isinstance(value, dict) and set(value) == {"text", "url"}:
            content = source_link(value["url"], value["text"])
        else:
            content = text(value)
        entries.append(f"<dt>{text(key)}</dt><dd>{content}</dd>")
    return '<dl class="field-list">' + "".join(entries) + "</dl>"


def identifier(value, pattern):
    if not isinstance(value, str) or not re.fullmatch(pattern, value):
        raise ValueError(f"invalid identifier: {value!r}")
    return value


def artifact_url(root, path):
    if not isinstance(path, str) or "\\" in path:
        raise ValueError("artifact path must be a relative POSIX path")
    parts = PurePosixPath(path)
    if parts.is_absolute() or not parts.parts or any(p in {".", ".."} for p in path.split("/")):
        raise ValueError(f"unsafe artifact path: {path!r}")
    target = (root / path).resolve(strict=True)
    if not target.is_relative_to(root) or not target.is_file() or target.stat().st_size == 0:
        raise ValueError(f"artifact is outside the report or empty: {path!r}")
    return quote(path, safe="/-._~")


def source_link(url, label):
    if not isinstance(url, str) or any(ord(char) < 32 or ord(char) == 127 for char in url):
        raise ValueError("URL must not contain control characters")
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("PR URL must be an absolute HTTP(S) URL")
    return f'<a href="{html.escape(url, quote=True)}">{text(label)}</a>'


def render(data, root):
    template = Path(__file__).with_name("report-template.html").read_text(encoding="utf-8")
    css = template.split("<style>", 1)[1].split("</style>", 1)[0]
    title = text(data["title"])
    scenarios = data["scenarios"]
    checks = data.get("checks", [])
    evidence = data.get("evidence", {})
    if not isinstance(scenarios, list) or not isinstance(checks, list) or not isinstance(evidence, dict):
        raise ValueError("scenarios and checks must be arrays, and evidence must be an object")

    scenario_ids = [identifier(item["id"], r"S[0-9]{2,}") for item in scenarios]
    check_ids = [identifier(item["id"], r"C[0-9]{2,}") for item in checks]
    if len(set(scenario_ids)) != len(scenario_ids) or len(set(check_ids)) != len(check_ids):
        raise ValueError("duplicate scenario or check ID")

    evidence_urls = {}
    paths = set()
    for key, item in evidence.items():
        identifier(key, r"E[0-9]{2,}")
        if "path" in item:
            url = artifact_url(root, item["path"])
            target = (root / item["path"]).resolve()
            if target in paths:
                raise ValueError("use one evidence ID per artifact")
            paths.add(target)
            evidence_urls[key] = url
        if item.get("image") and key not in evidence_urls:
            raise ValueError(f"image {key} needs a path")

    used = set()
    displayed = set()

    def references(ids):
        if not isinstance(ids, list):
            raise ValueError("evidence references must be an array")
        links = []
        captures = []
        for key in ids:
            if key not in evidence:
                raise ValueError(f"unknown evidence ID: {key}")
            used.add(key)
            links.append(f'<li><a href="#evidence-{key.lower()}">{text(key)}</a></li>')
            if key in displayed:
                continue
            displayed.add(key)
            item = evidence[key]
            caption = text(item["description"])
            details = fields(item["fields"])
            anchor = f"evidence-{key.lower()}"
            if item.get("image"):
                url = evidence_urls[key]
                text(item["alt"])
                alt = html.escape(item["alt"], quote=True)
                captures.append(
                    f'<figure id="{anchor}"><a href="{url}"><img src="{url}" alt="{alt}"></a>'
                    f"<figcaption>{caption}</figcaption>{details}</figure>"
                )
            else:
                link = f' <a href="{evidence_urls[key]}">Open artifact</a>' if key in evidence_urls else ""
                captures.append(f'<div class="evidence" id="{anchor}"><p>{caption}{link}</p>{details}</div>')
        return ("<ul>" + "".join(links) + "</ul>" if links else "") + "".join(captures)

    out = [
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{title}: PR test report</title><style>{css}</style></head><body><main class=\"page\">",
        f"<header><h1>PR test report: {source_link(data['pr_url'], data['title'])}</h1>",
        fields(data["run"]),
        f"<p>Verdict: {status(data['verdict'], {'PASSED', 'FAILED', 'INCOMPLETE'})}</p>",
    ]
    counts = {value: sum(item["status"] == value for item in scenarios) for value in SCENARIO_STATUSES}
    out.append(
        f"<p>{len(scenarios)} planned: "
        + ", ".join(f"{value.lower()} {counts[value]}" for value in ("PASSED", "FAILED", "BLOCKED", "DEFERRED"))
        + "</p></header>"
    )
    failures = data.get("requirement_failures", [])
    if failures:
        out.append('<section id="requirement-failures"><h2>Requirement failures</h2>')
        for item in failures:
            out.append(fields(item["fields"]))
            out.append(references(item.get("evidence", [])))
        out.append("</section>")

    out.append('<section id="index" aria-label="Scenario index" tabindex="0"><h2>Scenario index</h2>'
               "<table><thead><tr><th>ID</th><th>Title</th><th>Labels</th><th>Result</th>"
               "<th>Proof</th></tr></thead><tbody>")
    for item in scenarios:
        sid = item["id"]
        if not isinstance(item["labels"], list):
            raise ValueError("scenario labels must be an array")
        labels = ", ".join(item["labels"])
        out.append(
            f'<tr><td><a href="#scenario-{sid.lower()}">{sid}</a></td><td>{text(item["title"])}</td>'
            f'<td>{text(labels)}</td><td>{status(item["status"], SCENARIO_STATUSES)}</td>'
            f'<td>{text(item["proof"])}</td></tr>'
        )
    out.append("</tbody></table></section>")

    for item in scenarios:
        sid = item["id"]
        out.append(f'<section class="scenario" id="scenario-{sid.lower()}"><h2>{sid}: '
                   f'{text(item["title"])} {status(item["status"], SCENARIO_STATUSES)}</h2>')
        out.append(fields(item["fields"]))
        for assertion in item.get("assertions", []):
            out.append(f'<div class="assertion"><h3>{text(assertion["title"])} '
                       f'{status(assertion["status"], FINDING_STATUSES)}</h3>')
            out.append(fields(assertion["fields"]))
            out.append(references(assertion.get("evidence", [])))
            out.append("</div>")
        out.append(references(item.get("evidence", [])))
        out.append("</section>")

    if checks:
        out.append('<section id="supporting-checks"><h2>Supporting checks</h2>')
        for item in checks:
            cid = item["id"]
            out.append(f'<div class="check" id="check-{cid.lower()}"><h3>{cid} '
                       f'{status(item["status"], SCENARIO_STATUSES)}</h3>')
            out.append(fields(item["fields"]))
            out.append(references(item.get("evidence", [])))
            out.append("</div>")
        out.append("</section>")

    if used != set(evidence):
        raise ValueError(f"unreferenced evidence: {sorted(set(evidence) - used)}")
    out.append('<section id="boundaries"><h2>Test boundaries</h2><ul class="boundaries">')
    out.extend(f"<li>{text(item)}</li>" for item in data["boundaries"])
    out.append("</ul></section></main></body></html>\n")
    return "".join(out)


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: render-report.py <report-directory> < input.json")
    root = Path(sys.argv[1]).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("report directory must exist")
    result = render(json.load(sys.stdin), root)
    report = root / "index.html"
    if report.is_symlink():
        raise ValueError("report must not be a symlink")
    report.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, TypeError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"render-report: {exc}", file=sys.stderr)
        sys.exit(1)
