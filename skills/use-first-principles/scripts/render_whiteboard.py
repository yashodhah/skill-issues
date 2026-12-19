#!/usr/bin/env python3
"""Validate a first-principles analysis and embed it in the standalone HTML template."""
import argparse
import json
import math
from pathlib import Path
import sys

STATUSES = {"fact", "given", "constraint", "preference", "assumption", "inference", "unknown", "disproven"}
MODES = {"understand", "solve", "decide"}
TOKEN = "__FIRST_PRINCIPLES_DATA__"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def obj(value, where):
    require(isinstance(value, dict), f"{where}: expected object")
    return value

def array(value, where, minimum=0):
    require(isinstance(value, list) and len(value) >= minimum, f"{where}: expected array with at least {minimum} items")
    return value

def string(value, where):
    require(isinstance(value, str) and bool(value.strip()), f"{where}: expected nonempty string")
    return value

def keys_text(value, where, keys):
    obj(value, where)
    for key in keys:
        string(value.get(key), f"{where}.{key}")

def unique(value, seen, where):
    identifier = string(value, where)
    require(identifier not in seen, f"{where}: duplicate ID {identifier!r}")
    seen.add(identifier)
    return identifier

def validate(d):
    keys_text(d, "analysis", ["title", "mode", "problem", "goal", "insight"])
    require(d["mode"] in MODES, "mode must be understand, solve, or decide")
    if "success" in d:
        string(d["success"], "success")
    beliefs = array(d.get("beliefs"), "beliefs")
    belief_ids = set()
    belief_status = {}
    for b in beliefs:
        keys_text(b, "belief", ["id", "claim", "status", "evidence"])
        unique(b["id"], belief_ids, "belief.id")
        require(b["status"] in STATUSES, f"Unsupported belief status: {b['status']}")
        belief_status[b["id"]] = b["status"]
    for f in array(d.get("foundations"), "foundations"):
        keys_text(f, "foundation", ["label", "detail"])
        for ref in array(f.get("basis", []), "foundation.basis"):
            require(isinstance(ref, str) and ref in belief_ids, f"Unknown foundation basis: {ref}")
            require(belief_status[ref] not in {"assumption", "unknown", "disproven"},
                    f"Foundation cannot use unresolved or disproven belief {ref!r} as established")
    for a in array(d.get("audits"), "audits"):
        keys_text(a, "audit", ["belief", "evidence", "origin", "incentives", "falsifier", "counterfactual"])
        require(a["belief"] in belief_ids, f"Unknown audit belief {a['belief']!r}")
    for opt in array(d.get("options"), "options"):
        keys_text(opt, "option", ["label", "detail"])
    for source in array(d.get("sources", []), "sources"):
        keys_text(source, "source", ["label"])
        if "url" in source:
            string(source["url"], "source.url")
    keys_text(d["validation"], "validation", ["action", "success"]) if "validation" in d else require(False, "validation is required")
    for diagram in array(d.get("diagrams"), "diagrams", 1):
        keys_text(diagram, "diagram", ["type", "title"])
        typ = diagram["type"]
        if typ == "graph":
            node_ids = set()
            for row in array(diagram.get("rows"), "graph.rows", 1):
                for n in array(row, "graph.row", 1):
                    keys_text(n, "graph.node", ["id", "label"])
                    unique(n["id"], node_ids, "graph.node.id")
                    if "status" in n:
                        require(n["status"] in STATUSES, "Invalid graph node status")
                    if "detail" in n:
                        string(n["detail"], "graph.node.detail")
            for edge in array(diagram.get("edges"), "graph.edges"):
                keys_text(edge, "graph.edge", ["from", "to"])
                require(edge["from"] in node_ids and edge["to"] in node_ids, "Graph edge references missing node")
                require(edge["from"] != edge["to"], "Graph self-edges are not supported")
                if "label" in edge:
                    string(edge["label"], "graph.edge.label")
        elif typ == "compare":
            columns = array(diagram.get("columns"), "compare.columns", 2)
            for label in columns:
                string(label, "compare.column")
            for row in array(diagram.get("criteria"), "compare.criteria", 1):
                keys_text(row, "compare.criterion", ["label"])
                values = array(row.get("values"), "compare.criterion.values")
                require(len(values) == len(columns), "Comparison row requires one value per column")
                for value in values:
                    string(value, "compare.value")
        elif typ == "bars":
            string(diagram.get("unit"), "bars.unit")
            for item in array(diagram.get("items"), "bars.items", 1):
                keys_text(item, "bars.item", ["label"])
                v = item.get("value")
                require(type(v) in (float, int) and math.isfinite(v) and v >= 0, "Bar values must be finite nonnegative numbers")
        else:
            raise ValueError(f"Unknown diagram type {typ!r}")
        if "caption" in diagram:
            string(diagram["caption"], "diagram.caption")
    return d

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    try:
        data = validate(json.loads(args.input.read_text(encoding="utf-8")))
        template = (Path(__file__).resolve().parent.parent / "assets" / "whiteboard-template.html").read_text(encoding="utf-8")
        require(template.count(TOKEN) == 1, "Template placeholder missing or duplicated")
        # Prevent user content from breaking out of the inert JSON script element.
        payload = json.dumps(data, ensure_ascii=True, allow_nan=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(template.replace(TOKEN, payload), encoding="utf-8")
        print(f"Created {args.output}")
    except (ValueError, TypeError, KeyError, OSError) as e:
        print(f"Invalid analysis or output: {e}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
