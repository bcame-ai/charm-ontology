#!/usr/bin/env python3
"""Generate the JSON Schema of a sensor message from a CHARM validator model.

usage: generate_instance_schema.py model.json > instance.schema.json
A field is required unless optional is true; default is carried over.
"""
import json, sys

TYPES = {"string": "string", "str": "string", "number": "number", "float": "number",
         "double": "number", "int": "integer", "integer": "integer", "bool": "boolean",
         "boolean": "boolean", "object": "object", "dict": "object", "array": "array", "list": "array"}

def generate(model):
    props, required = {}, []
    for f in model["fields"]:
        p = {"type": TYPES.get(str(f["type"]).lower(), "string")}
        if "default" in f:
            p["default"] = f["default"]
        props[f["name"]] = p
        if not f.get("optional", False):
            required.append(f["name"])
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "title": "CHARM sensor message" + (": " + model["name"] if model.get("name") else ""),
            "type": "object", "properties": props, "required": required,
            "additionalProperties": True}

if __name__ == "__main__":
    json.dump(generate(json.load(open(sys.argv[1]))), sys.stdout, indent=2)
    print()
