#!/usr/bin/env python3
"""Build docs/index.html from docs/ontology/charm.ttl (classes, properties, individuals).
Run from the repository root. Download links are absolute (BASE)."""
import html, rdflib
from rdflib import RDF, RDFS, OWL, Namespace
C = Namespace("https://bcame-ai.github.io/charm-ontology/ns#")
BASE = "https://bcame-ai.github.io/charm-ontology/"
g = rdflib.Graph().parse("docs/ontology/charm.ttl")
def lab(n): 
    l = g.value(n, RDFS.label); return str(l) if l else str(n).split('#')[-1]
def loc(n): return str(n).split('#')[-1]
def cm(n): return html.escape(str(g.value(n, RDFS.comment) or ""))
def sec(title, rows):
    return f"<h2>{title}</h2><table><tr><th>Term</th><th>Label</th><th>Details</th></tr>{''.join(rows)}</table>"
cls = []
for c in sorted(g.subjects(RDF.type, OWL.Class), key=str):
    if not str(c).startswith(str(C)): continue
    sup = ", ".join(loc(s) for s in g.objects(c, RDFS.subClassOf) if str(s).startswith(str(C))) or ""
    sosa = ", ".join("sosa:"+loc(s) for s in g.objects(c, RDFS.subClassOf) if "sosa" in str(s))
    d = cm(c) + (f"<br><i>subclass of:</i> {sup} {sosa}" if sup or sosa else "")
    cls.append(f"<tr id='{loc(c)}'><td><code>{loc(c)}</code></td><td>{html.escape(lab(c))}</td><td>{d}</td></tr>")
op = []
for p in sorted(g.subjects(RDF.type, OWL.ObjectProperty), key=str):
    dom = ", ".join(loc(x) for x in g.objects(p, RDFS.domain)); rng = ", ".join(loc(x) for x in g.objects(p, RDFS.range))
    op.append(f"<tr id='{loc(p)}'><td><code>{loc(p)}</code></td><td>{html.escape(lab(p))}</td><td>{dom} &rarr; {rng}<br>{cm(p)}</td></tr>")
dp = []
for p in sorted(g.subjects(RDF.type, OWL.DatatypeProperty), key=str):
    dom = ", ".join(loc(x) for x in g.objects(p, RDFS.domain)); rng = ", ".join(loc(x) for x in g.objects(p, RDFS.range))
    dp.append(f"<tr id='{loc(p)}'><td><code>{loc(p)}</code></td><td>{html.escape(lab(p))}</td><td>{dom} &rarr; {rng}</td></tr>")
ind = []
for i in sorted(set(s for s, o in g.subject_objects(RDF.type) if isinstance(s, rdflib.URIRef) and str(s).startswith(str(C)) and (s, RDF.type, OWL.Class) not in g and (s, RDF.type, OWL.ObjectProperty) not in g and (s, RDF.type, OWL.DatatypeProperty) not in g), key=str):
    ind.append(f"<tr><td><code>{loc(i)}</code></td><td>{html.escape(lab(i))}</td><td>{', '.join(loc(t) for t in g.objects(i, RDF.type))}</td></tr>")
ver = g.value(None, OWL.versionInfo)
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>CHARM ontology</title>
<style>body{{font-family:system-ui,sans-serif;max-width:980px;margin:2em auto;padding:0 1em;color:#222}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #bbb;padding:6px 8px;vertical-align:top;text-align:left}}th{{background:#17365d;color:#fff}}h1,h2{{color:#17365d}}</style></head><body>
<h1>CHARM ontology of assets, sensors and virtual sensors</h1>
<p>Version {html.escape(str(ver))}. Namespace <code>{C}</code>. Bcame s.r.l. &ndash; HE-RMES Action 1.1.2, deliverable D2-WP2 (task VSM-MODEL-DATF). Licence CC BY 4.0.</p>
<p>Downloads: <a href="{BASE}ontology/charm.ttl">charm.ttl</a> &middot; <a href="{BASE}shapes/charm-shapes.ttl">SHACL shapes</a> &middot; <a href="{BASE}schema/sensor-model.schema.json">JSON Schema of the sensor model</a>.</p>
{sec('Classes', cls)}{sec('Object properties', op)}{sec('Datatype properties', dp)}{sec('Individuals', ind)}</body></html>"""
open("docs/index.html", "w", encoding="utf8").write(page); print("docs/index.html")
