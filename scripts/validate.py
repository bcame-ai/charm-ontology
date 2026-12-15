#!/usr/bin/env python3
"""Checks run in CI: ontology parses, JSON Schemas are valid, examples conform to the SHACL shapes."""
import json, sys, jsonschema, rdflib, pyshacl
on = rdflib.Graph().parse("ontology/charm.ttl"); sh = rdflib.Graph().parse("shapes/charm-shapes.ttl")
for f in ("schema/sensor-model.schema.json", "schema/example-instance.schema.json"):
    jsonschema.Draft202012Validator.check_schema(json.load(open(f)))
jsonschema.validate(json.load(open("examples/example-model.json")), json.load(open("schema/sensor-model.schema.json")))
ok, _, txt = pyshacl.validate(rdflib.Graph().parse("examples/example-instance.ttl"), shacl_graph=sh, ont_graph=on, inference="rdfs")
bad, _, _ = pyshacl.validate(rdflib.Graph().parse("examples/example-invalid.ttl"), shacl_graph=sh, ont_graph=on, inference="rdfs")
if not ok or bad: print(txt); sys.exit(1)
print("all checks passed")
