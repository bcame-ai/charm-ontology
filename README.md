# CHARM ontology
0.1.0
Formal vocabulary of the CHARM toolkit (Cultural Heritage Assessment & Risk Mitigation Toolkit, sensorless), published with deliverable D2-WP2 of HE-RMES Action 1.1.2 (task VSM-MODEL-DATF, Bcame s.r.l.).

| Folder | Content |
|---|---|
| `docs/ontology/charm.ttl` | OWL ontology (Turtle), aligned with SOSA/SSN |
| `docs/shapes/charm-shapes.ttl` | SHACL constraints |
| `docs/schema/` | JSON Schema of a sensor model and of a sensor message (example) |
| `scripts/` | `validate.py` (checks), `build_docs.py` (HTML docs), `generate_instance_schema.py` (message schema from a model) |
| `docs/index.html` | Browsable documentation (GitHub Pages: branch `main`, folder `/docs`) |
| `examples/` | Valid and invalid example data |

Terms mirror the implemented PostgreSQL tables (`beni`, `beni_sensori`, `beni_riferimenti`) and MongoDB collections (`sensors_configuration`, `sensors_models_model`, `sensors_thresholds`, `charm_devices_data_history`).

Run the checks: `pip install -r requirements.txt && python scripts/validate.py`.

Licence: CC BY 4.0 (ontology, shapes, schemas); the scripts are provided under the same licence.
