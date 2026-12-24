#!/usr/bin/env python3
"""Validate the HomeCore Apps static catalog (index.json + apps/<id>/compose.yaml)."""
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REQUIRED = [
    "id", "name", "category", "tagline_tr", "tagline_en",
    "desc_tr", "desc_en", "icon", "tone", "default_port", "image", "path", "version",
]
ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
VERSION_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]{0,39}$")


def main() -> int:
    errs = []
    with open(os.path.join(ROOT, "index.json"), encoding="utf-8") as f:
        idx = json.load(f)
    if idx.get("schema") != 1:
        errs.append("index.json: schema must be 1")
    apps = idx.get("apps") or []
    seen = set()
    seen_ports = {}
    for a in apps:
        aid = a.get("id", "?")
        for k in REQUIRED:
            if k not in a or a[k] in ("", None):
                errs.append(f"{aid}: missing field {k}")
        if not ID_RE.match(str(aid)):
            errs.append(f"{aid}: bad id")
        if aid in seen:
            errs.append(f"{aid}: duplicate id")
        seen.add(aid)
        if a.get("path") != f"apps/{aid}":
            errs.append(f"{aid}: path must be apps/{aid}")
        ver = str(a.get("version") or "")
        if not VERSION_RE.match(ver) or ver.lower() in ("latest", "stable", "main"):
            errs.append(f"{aid}: version must be a concrete release, not {ver!r}")
        port = a.get("default_port")
        if not isinstance(port, int) or not (1 <= port <= 65535):
            errs.append(f"{aid}: bad default_port")
        elif port in seen_ports:
            errs.append(f"{aid}: default_port {port} already used by {seen_ports[port]}")
        else:
            seen_ports[port] = aid
        cpath = os.path.join(ROOT, str(a.get("path")), "compose.yaml")
        if not os.path.isfile(cpath):
            errs.append(f"{aid}: compose.yaml missing")
            continue
        text = open(cpath, encoding="utf-8").read()
        if "{{" in text or "}}" in text:
            errs.append(f"{aid}: unrendered placeholder in compose.yaml")
        try:
            doc = yaml.safe_load(text)
        except yaml.YAMLError as e:
            errs.append(f"{aid}: yaml: {e}")
            continue
        svcs = (doc or {}).get("services") or {}
        if not svcs:
            errs.append(f"{aid}: no services")
        for name, svc in svcs.items():
            if not isinstance(svc, dict) or not svc.get("image"):
                errs.append(f"{aid}/{name}: service has no image")
            if isinstance(svc, dict) and svc.get("build"):
                errs.append(f"{aid}/{name}: build not allowed (image-only stack)")
        if "${PORT:-%d}" % a.get("default_port", 0) not in text:
            errs.append(f"{aid}: compose must use ${{PORT:-{a.get('default_port')}}}")
    for name in sorted(os.listdir(os.path.join(ROOT, "apps"))):
        if os.path.isdir(os.path.join(ROOT, "apps", name)) and name not in seen:
            errs.append(f"apps/{name}: not listed in index.json")
    if errs:
        print("\n".join(errs), file=sys.stderr)
        print(f"FAIL ({len(errs)} errors)", file=sys.stderr)
        return 1
    print(f"OK: {len(apps)} apps valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
