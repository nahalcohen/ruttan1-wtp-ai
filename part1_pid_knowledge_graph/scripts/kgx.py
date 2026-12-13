import json, pathlib
E, C, I, L, S, O, B, U = [], [], [], [], [], [], [], []

def eq(id, kind, name=None, tag=None, bbox=None, part_of=None, attrs=None, conf=0.9, notes=None):
    d = {"id": id, "kind": kind, "confidence": conf}
    if tag: d["tag"] = tag
    if name: d["name"] = name
    if bbox: d["bbox"] = bbox
    if part_of: d["part_of"] = part_of
    if attrs: d["attributes"] = attrs
    if notes: d["notes"] = notes
    E.append(d)

def comp(id, kind, size=None, bbox=None, conf=0.85, name=None, notes=None, tag=None):
    d = {"id": id, "kind": kind, "confidence": conf}
    if size: d["size"] = size
    if bbox: d["bbox"] = bbox
    if name and kind in ("drain", "sample_point"):
        notes = (name + ("; " + notes if notes else ""))  # DEXPI Unclassified* has no name property
        name = None
    if name: d["name"] = name
    if notes: d["notes"] = notes
    if tag: d["tag"] = tag
    C.append(d)

def inst(id, tag, bbox, measures=None, location="field", conf=0.9, name=None, notes=None):
    d = {"id": id, "tag": tag, "location": location, "bbox": bbox, "confidence": conf}
    if measures: d["measures"] = measures
    if name: d["name"] = name
    if notes: d["notes"] = notes
    I.append(d)

def line(id, frm, to, path=(), ln=None, size=None, service=None, fd="shown", conf=0.85, notes=None):
    d = {"id": id, "from": frm, "to": to, "path": list(path), "flow_direction": fd, "confidence": conf}
    if ln: d["line_number"] = ln
    if size: d["size"] = size
    if service: d["service"] = service
    if notes: d["notes"] = notes
    L.append(d)

def sig(a, b, purpose="control", type_="electrical", conf=0.85, notes=None):
    d = {"from": a, "to": b, "type": type_, "purpose": purpose, "confidence": conf}
    if notes: d["notes"] = notes
    S.append(d)

