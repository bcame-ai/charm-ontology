#!/usr/bin/env python3
"""Checks run in CI: ontology parses, JSON Schemas are valid, examples conform to the SHACL shapes.
Run from the repository root. Published files live under docs/."""
import json, sys, jsonschema, rdflib, pyshacl
D = "docs/"
on = rdflib.Graph().parse(D + "ontology/charm.ttl"); sh = rdflib.Graph().parse(D + "shapes/charm-shapes.ttl")
for f in ("schema/sensor-model.schema.json", "schema/example-instance.schema.json"):
    jsonschema.Draft202012Validator.check_schema(json.load(open(D + f)))
jsonschema.validate(json.load(open("examples/example-model.json")), json.load(open(D + "schema/sensor-model.schema.json")))
ok, _, txt = pyshacl.validate(rdflib.Graph().parse("examples/example-instance.ttl"), shacl_graph=sh, ont_graph=on, inference="rdfs")
bad, _, _ = pyshacl.validate(rdflib.Graph().parse("examples/example-invalid.ttl"), shacl_graph=sh, ont_graph=on, inference="rdfs")
if not ok or bad: print(txt); sys.exit(1)
print("all checks passed")
