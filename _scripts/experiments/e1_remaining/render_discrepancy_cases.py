"""Render the human-readable Workstream C seven-case report from the JSON evidence."""

from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "artifacts" / "discrepancy_cases.json"
OUT = HERE / "artifacts" / "DISCREPANCY_CASES.md"


def _summary_value(value) -> str:
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def _obs_detail(obs: dict) -> str:
    value = obs.get("output")
    if isinstance(value, str):
        raw = value.encode("utf-8")
        return (
            f"UTF-8 text bytes={len(raw)}; sha256={obs.get('output_sha256', '')}; "
            f"tail={value[-80:]!r}"
        )
    if isinstance(value, dict):
        return (
            "typed mapping; summary="
            + json.dumps(value, ensure_ascii=False, sort_keys=True)[:300]
        )
    return "value=" + _summary_value(value)[:300]


def main() -> None:
    data = json.loads(SRC.read_text())
    lines: list[str] = [
        "# Seven Workstream C discrepancies — complete case-level details",
        "",
        f"Source revision: `{data['source_revision']}`. Historical population: "
        + data["historical_population"]
        + ". The original 301-pair record and 29/36 performance verdict are unchanged. "
        "All observations are untimed, fresh-process captures; exact full fixture "
        "strings, raw typed outputs, `failure_detail`, observation snapshots, output "
        "hashes, comparator metadata, and provenance notes are in "
        "`artifacts/discrepancy_cases.json`.",
        "",
        "## Provenance notes",
        "",
    ]
    for note in data.get("provenance_notes", []):
        lines.append(f"- {note}")
    lines.append("")
    for case in data["cases"]:
        lines.extend(
            [
                f"## `{case['pair_id']}`",
                "",
                f"- Module / operation: `{case['module']}` / `{case['operation']}`",
                f"- Historical reference: `{case['historical_reference']}`",
                f"- Historical regime / bin: `{case['historical_regime']}` / `{case['historical_bin']}`",
                f"- Nodes: `{case['zd_node']}` vs `{case['ref_node']}`",
                f"- Timed calls: `{case['zd_timed_call']}` vs `{case['ref_timed_call']}`",
                f"- Source lines: `{case['zd_source_line']}` / `{case['ref_source_line']}`",
                f"- Comparator: `{case['comparator_id']}` — {case['comparator_justification']}",
                f"- Result: `{case['result']}`",
                f"- Workload note: {case['workload_note']}",
            ]
        )
        if case.get("provenance_note"):
            lines.append(f"- Case provenance note: {case['provenance_note']}")
        lines.extend(["", "### Fixture", ""])
        fixture = case["fixture"]
        lines.append(f"- Kind: {fixture.get('kind', '')}")
        lines.append(f"- Source: `{fixture.get('source', '')}`")
        if "variable" in fixture:
            lines.append(f"- Variable: `{fixture['variable']}`")
        if "input_utf8_sha256" in fixture:
            lines.append(
                f"- Input UTF-8 bytes: {len(fixture['input'].encode('utf-8'))}; "
                f"SHA-256: `{fixture['input_utf8_sha256']}`"
            )
        if "input" in fixture:
            text = fixture["input"]
            if len(text) <= 2000:
                lines.extend(["", "```text", text, "```"])
            else:
                lines.extend(
                    [
                        "",
                        f"Exact full input: {len(text)} characters; first/last 200 characters:",
                        "",
                        "```text",
                        repr(text[:200]),
                        "...",
                        repr(text[-200:]),
                        "```",
                        "",
                        "The complete input is stored verbatim in "
                        "`artifacts/discrepancy_cases.json` (`cases[].fixture.input`).",
                    ]
                )
        else:
            lines.append(f"- Fixture record: `{_summary_value(fixture)}`")
        lines.extend(["", "### Side observations", ""])
        lines.append(
            "| Side | Node | Entry | Output type | Exception | stdout/stderr | Before==After | Origin | Output detail |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for obs in case["observations"]:
            side = "zerodep" if obs["node"] == case["zd_node"] else "reference"
            err = obs.get("exception")
            stream = f"{len(obs.get('stdout', ''))}/{len(obs.get('stderr', ''))} bytes"
            lines.append(
                "| {} | `{}` | `{}` | `{}` | `{}` | {} | `{}` | `{}` | {} |".format(
                    side,
                    obs["node"].split("::")[-1],
                    obs.get("entry"),
                    obs.get("output_type"),
                    "None" if err is None else err,
                    stream,
                    obs.get("before") == obs.get("after"),
                    obs.get("origin"),
                    _obs_detail(obs).replace("|", "\\|"),
                )
            )
        lines.extend(
            ["", "### Failure detail", "", "```text", case["failure_detail"], "```"]
        )
        lines.extend(
            [
                "",
                "### Normalized difference",
                "",
                "```text",
                case["normalized_difference"],
                "```",
            ]
        )
        lines.extend(
            [
                "",
                "### Reference versions",
                "",
                "```json",
                json.dumps(case["reference_versions"], indent=2, sort_keys=True),
                "```",
                "",
            ]
        )
    OUT.write_text("\n".join(lines) + "\n")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

# ruff: noqa: E501
