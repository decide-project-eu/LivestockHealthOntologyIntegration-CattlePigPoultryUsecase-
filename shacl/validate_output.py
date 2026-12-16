"""Validate output.rdf (the RDF written by the notebook) with the SHACL shapes for the LHO.

Usage:  pip install pyshacl
        python shacl/validate_output.py

The shapes are a copy of https://github.com/sabanoor8867/SHACL-Validation (shapes/lho-shapes.ttl),
where they are maintained together with example records and validation reports.
"""
from collections import Counter
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Namespace, OWL, RDF

ROOT = Path(__file__).resolve().parent.parent
SH = Namespace("http://www.w3.org/ns/shacl#")
LHO = "http://www.purl.org/decide/LiveStockHealthOnto/LHO#"

data = Graph().parse(ROOT / "output.rdf")
shapes = Graph().parse(ROOT / "shacl" / "lho-shapes.ttl")
# only the property declarations of the ontology, used by the declared-property check
onto = Graph().parse(ROOT / "ontology" / "LivestockHealthOntology(LHO).rdf")
declared = Graph()
for kind in (OWL.ObjectProperty, OWL.DatatypeProperty):
    for prop in onto.subjects(RDF.type, kind):
        declared.add((prop, RDF.type, kind))
conforms, report, _ = validate(data, shacl_graph=shapes, ont_graph=declared, inference="none",
                               allow_warnings=True, advanced=True)
report.serialize(ROOT / "shacl" / "validation_report.ttl", format="turtle")

results = list(report.subjects(RDF.type, SH.ValidationResult))
samples = {s for s, o in data.subject_objects(RDF.type) if str(o).startswith(LHO) and str(o).endswith("Sample")}
lines = [f"samples checked: {len(samples)}",
         f"samples with issues: {len({report.value(r, SH.focusNode) for r in results})}",
         f"conforms (no violations): {conforms}"]
counts = Counter((str(report.value(r, SH.resultSeverity)).split("#")[-1], str(report.value(r, SH.resultMessage))) for r in results)
for (severity, message), n in counts.most_common():
    lines.append(f"{n:>4} x [{severity}] {message}")
text = "\n".join(lines)
print(text)
(ROOT / "shacl" / "validation_summary.txt").write_text(text + "\n", encoding="utf-8")
