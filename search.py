#!/usr/bin/env python3
"""
it-act-2000-reference -- search.py
==================================

A small command-line search over a bundled JSON dataset of key sections of the
Information Technology Act, 2000 and highlights of the IT (Intermediary
Guidelines & Digital Media Ethics Code) Rules, 2021.

Educational plain-language reference only. NOT legal advice and NOT the
authoritative statutory text.

Pure Python standard library. No third-party dependencies.
"""

import argparse
import json
import os
import sys

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "data", "it_act_sections.json")


def load_data(path=DATA):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _entry_id(entry):
    return entry.get("section") or entry.get("rule")


def all_entries(data):
    out = []
    for s in data.get("sections", []):
        e = dict(s)
        e["_kind"] = "section"
        out.append(e)
    for r in data.get("rules_2021", []):
        e = dict(r)
        e["_kind"] = "rule"
        out.append(e)
    return out


def matches(entry, query):
    q = query.lower()
    haystack = " ".join([
        str(_entry_id(entry)),
        entry.get("title", ""),
        entry.get("summary", ""),
        entry.get("category", ""),
        " ".join(entry.get("keywords", [])),
    ]).lower()
    return q in haystack


def search(data, query):
    return [e for e in all_entries(data) if matches(e, query)]


def find_exact(data, ident):
    ident = ident.lower().replace("section", "").replace("s.", "").strip()
    for e in all_entries(data):
        if str(_entry_id(e)).lower() == ident:
            return e
    return None


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #
def render_entry(entry, full=False):
    kind = entry.get("_kind", "section")
    label = "Section {}".format(entry["section"]) if kind == "section" \
        else "IT Rules 2021: {}".format(entry["rule"])
    lines = []
    lines.append("=" * 72)
    lines.append("{} -- {}".format(label, entry.get("title", "")))
    lines.append("Category: {}".format(entry.get("category", "-")))
    if entry.get("cognizable"):
        lines.append("Nature:   {}".format(entry["cognizable"]))
    lines.append("-" * 72)
    if full:
        lines.append(entry.get("summary", ""))
    else:
        summ = entry.get("summary", "")
        lines.append(summ if len(summ) <= 180 else summ[:177] + "...")
    lines.append("")
    lines.append("Penalty:  {}".format(entry.get("penalty", "-")))
    if entry.get("keywords"):
        lines.append("Keywords: {}".format(", ".join(entry["keywords"])))
    return "\n".join(lines)


def render_short(entry):
    kind = entry.get("_kind", "section")
    tag = "s." + entry["section"] if kind == "section" else entry["rule"]
    return "  {:<28} {}".format(tag, entry.get("title", ""))


# --------------------------------------------------------------------------- #
# Demo
# --------------------------------------------------------------------------- #
def run_demo(data):
    print("=" * 72)
    print("  DEMO: it-act-2000-reference search CLI")
    print("=" * 72)
    print()
    print("Dataset: {} sections + {} IT Rules 2021 highlights".format(
        len(data.get("sections", [])), len(data.get("rules_2021", []))))
    print()

    print("[1] Look up Section 69A:")
    print(render_entry(find_exact(data, "69A"), full=True))
    print()

    print("[2] Search for 'phishing':")
    for e in search(data, "phishing"):
        print(render_short(e))
    print()

    print("[3] Search for 'takedown':")
    for e in search(data, "takedown"):
        print(render_short(e))
    print()

    print("[4] Search for 'CERT-In':")
    for e in search(data, "cert-in"):
        print(render_short(e))
    print()
    print("Try:  python search.py --section 66D")
    print("      python search.py --query intermediary")
    return 0


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def build_parser():
    p = argparse.ArgumentParser(
        description="Search key IT Act 2000 sections & IT Rules 2021 "
                    "highlights. Educational reference, NOT legal advice.")
    p.add_argument("--data", default=DATA, help="path to dataset JSON")
    p.add_argument("--demo", action="store_true", help="run demo and exit")
    p.add_argument("--query", "-q", help="free-text search")
    p.add_argument("--section", "-s", help="look up an exact section/rule id")
    p.add_argument("--list", action="store_true", help="list all entries")
    p.add_argument("--json", action="store_true",
                   help="emit matching entries as JSON")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = load_data(args.data)

    if args.demo:
        return run_demo(data)

    if args.list:
        print("Sections:")
        for e in all_entries(data):
            if e["_kind"] == "section":
                print(render_short(e))
        print("\nIT Rules 2021 highlights:")
        for e in all_entries(data):
            if e["_kind"] == "rule":
                print(render_short(e))
        return 0

    if args.section:
        entry = find_exact(data, args.section)
        if not entry:
            print("No entry found for '{}'.".format(args.section))
            return 1
        if args.json:
            print(json.dumps(entry, indent=2, ensure_ascii=False))
        else:
            print(render_entry(entry, full=True))
        return 0

    if args.query:
        results = search(data, args.query)
        if args.json:
            print(json.dumps(results, indent=2, ensure_ascii=False))
            return 0
        if not results:
            print("No matches for '{}'.".format(args.query))
            return 1
        print("{} match(es) for '{}':\n".format(len(results), args.query))
        for e in results:
            print(render_entry(e))
            print()
        return 0

    build_parser().print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
