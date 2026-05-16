#!/usr/bin/env python3
"""Audit Mingli Obsidian vault governance metadata.

This script is intentionally dependency-free. It reports signals for review;
it does not mutate notes and does not decide doctrine.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

CLAIM_LAYERS = {"concept", "method", "application"}
NON_CLAIM_LAYERS = {"source", "summary", "index", "governance", "verification"}
VALID_LEVELS = {"L1", "L2", "L3"}
VALID_STATUS = {"raw_only", "summary_only", "partial", "integrated", "verified", "candidate"}
HIGH_RISK_TERMS = (
    "死亡",
    "牢狱",
    "诈骗",
    "离婚",
    "流产",
    "重病",
    "丧子",
    "被害",
    "官司",
    "子女数量",
    "几次婚姻",
    "必离",
    "必死",
)
CASE_TERMS = ("命例", "案例", "验证", "blind", "回测", "benchmark")
SKIP_PARTS = {".archive", ".kb-artifacts", ".obsidian", "outputs", "Attachments"}
SOURCE_PREFIXES = ("raw/", "wiki/summaries/")
BAZI_MAIN_PREFIXES = (
    "bazi/基础理论/",
    "bazi/天干/",
    "bazi/地支/",
    "bazi/六亲/",
    "bazi/十神/",
    "bazi/相互作用/",
    "bazi/格局用神/",
    "bazi/神煞/",
    "bazi/行运应期/",
    "bazi/盲派技法/",
    "bazi/技法/",
    "bazi/断事/",
    "bazi/实战案例/",
    "bazi/wiki/concepts/",
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str | None]:
    if not text.startswith("---\n"):
        return {}, "missing_yaml"
    end = text.find("\n---", 4)
    if end == -1:
        return {}, "malformed_frontmatter"
    block = text[4:end]
    data: dict[str, str] = {}
    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        match = re.match(r"^([A-Za-z0-9_\-]+)\s*:\s*(.*)$", line)
        if match:
            key, value = match.groups()
            data[key] = value.strip().strip('"').strip("'")
    return data, None


def audit_domain(vault: Path, domain: str) -> dict[str, Any]:
    root = vault / domain
    result: dict[str, Any] = {
        "domain": domain,
        "root": str(root),
        "exists": root.exists(),
        "files": 0,
        "skipped": 0,
        "levels": Counter(),
        "statuses": Counter(),
        "layers": Counter(),
        "knowledge_categories": Counter(),
        "warnings": Counter(),
        "examples": {},
    }
    if not root.exists():
        result["warnings"]["missing_domain_root"] += 1
        return result

    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_PARTS for part in path.relative_to(root).parts):
            result["skipped"] += 1
            continue
        rel = path.relative_to(vault).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            result["warnings"]["decode_error"] += 1
            add_example(result, "decode_error", rel)
            continue
        except OSError:
            result["warnings"]["read_error"] += 1
            add_example(result, "read_error", rel)
            continue

        result["files"] += 1
        fm, fm_error = parse_frontmatter(text)
        if fm_error:
            result["warnings"][fm_error] += 1
            add_example(result, fm_error, rel)
            continue

        level = normalize_level(fm.get("level", ""))
        status = fm.get("status", "")
        layer = fm.get("canonical_layer", "")
        category = fm.get("knowledge_category", "")

        if level:
            result["levels"][level] += 1
        if status:
            result["statuses"][status] += 1
        if layer:
            result["layers"][layer] += 1
        if category:
            result["knowledge_categories"][category] += 1

        claimish = is_claimish(rel, layer)

        if not category and domain == "bazi" and claimish:
            warn(result, "missing_knowledge_category", rel)
        if not level and domain == "bazi" and claimish:
            warn(result, "missing_level", rel)
        if level and level not in VALID_LEVELS:
            warn(result, "invalid_level", rel)
        if status and status not in VALID_STATUS and claimish:
            warn(result, "unknown_status", rel)
        if layer in NON_CLAIM_LAYERS and level == "L1":
            warn(result, "l1_on_non_claim_layer", rel)
        if level == "L1" and layer in CLAIM_LAYERS and any(term in text for term in HIGH_RISK_TERMS):
            warn(result, "l1_high_risk_terms", rel)
        if any(term in text for term in CASE_TERMS) and layer in CLAIM_LAYERS and not fm.get("case_refs"):
            warn(result, "claim_layer_case_terms_without_case_refs", rel)

    for key in ("levels", "statuses", "layers", "knowledge_categories", "warnings"):
        result[key] = dict(result[key])
    return result


def normalize_level(value: str) -> str:
    if not value:
        return ""
    value = value.strip()
    if value in {"1", "2", "3"}:
        return f"L{value}"
    return value


def is_claimish(rel: str, layer: str) -> bool:
    if layer in CLAIM_LAYERS:
        return True
    if layer in NON_CLAIM_LAYERS:
        return False
    short = rel.split("/", 1)[1] if "/" in rel else rel
    if short.startswith(SOURCE_PREFIXES):
        return False
    return rel.startswith(BAZI_MAIN_PREFIXES)


def warn(result: dict[str, Any], key: str, rel: str) -> None:
    result["warnings"][key] += 1
    add_example(result, key, rel)


def add_example(result: dict[str, Any], key: str, rel: str) -> None:
    examples = result["examples"].setdefault(key, [])
    if len(examples) < 8:
        examples.append(rel)


def print_human(results: list[dict[str, Any]]) -> None:
    for result in results:
        print(f"## {result['domain']}")
        print(f"root: {result['root']}")
        print(f"exists: {result['exists']}")
        print(f"files: {result['files']}")
        print(f"skipped: {result['skipped']}")
        for key in ("levels", "statuses", "layers", "knowledge_categories", "warnings"):
            print(f"{key}: {json.dumps(result[key], ensure_ascii=False, sort_keys=True)}")
        if result["examples"]:
            print("examples:")
            for key, examples in sorted(result["examples"].items()):
                joined = ", ".join(examples)
                print(f"  {key}: {joined}")
        print()


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Mingli KB governance metadata.")
    parser.add_argument("vault", type=Path, help="Vault root containing bazi/ and/or ziwei/.")
    parser.add_argument("--domains", nargs="+", default=["bazi", "ziwei"], help="Domain directories to audit.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero when any warning is present.")
    args = parser.parse_args()

    vault = args.vault.expanduser().resolve()
    results = [audit_domain(vault, domain) for domain in args.domains]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print_human(results)

    if args.strict and any(result["warnings"] for result in results):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
