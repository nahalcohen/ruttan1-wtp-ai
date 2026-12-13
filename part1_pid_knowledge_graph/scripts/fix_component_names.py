"""Workaround for pid-to-kg DEXPI exporter: some DEXPI classes (Unclassified*, SafetyValveOrFitting)
have no PipingComponentName, so a component 'name' breaks export. Move names of untagged
components into notes (the text stays in the graph)."""
import json, pathlib, sys
for p in sorted(pathlib.Path(sys.argv[1]).glob("page_*.json")):
    d = json.loads(p.read_text()); n = 0
    for c in d["components"]:
        if c.get("name") and not c.get("tag"):
            c["notes"] = c.pop("name") + ("; " + c["notes"] if c.get("notes") else ""); n += 1
    p.write_text(json.dumps(d, indent=1)); print(p.name, "moved", n)
