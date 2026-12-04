"""Build a parametric starter cube and validate the exported CAD files."""
import json
import math
import shutil
from collections import Counter
from pathlib import Path

import FreeCAD as App
import Mesh
import MeshPart
import Part


ROOT = Path(__file__).resolve().parent


def load_parameters():
    params = json.loads((ROOT / "dimensions.json").read_text())
    if set(params) != {"side"}:
        raise ValueError("Expected exactly one starter parameter: side")
    side = params["side"]
    if isinstance(side, bool) or not isinstance(side, (int, float)):
        raise ValueError("side must be a number in millimetres")
    if not math.isfinite(side) or side <= 0:
        raise ValueError("side must be finite and positive")
    return params


def validate_shape(shape, side):
    assert not shape.isNull(), "Missing solid"
    assert shape.isValid() and shape.isClosed(), "Invalid or open solid"
    assert len(shape.Solids) == 1, "Expected one solid"
    bounds = shape.BoundBox
    assert all(abs(v) < 1e-6 for v in (bounds.XMin, bounds.YMin, bounds.ZMin))
    assert all(abs(v - side) < 1e-6
               for v in (bounds.XLength, bounds.YLength, bounds.ZLength))
    assert abs(shape.Volume - side ** 3) < max(1e-6, side ** 3 * 1e-8)


def build_document(side):
    doc = App.newDocument("Starter")
    sheet = doc.addObject("Spreadsheet::Sheet", "Dimensions")
    sheet.set("A1", "Side length")
    sheet.set("B1", f"{side} mm")
    sheet.setAlias("B1", "side")
    cube = doc.addObject("Part::Box", "Cube")
    cube.Label = "Editable starter cube"
    for prop in ("Length", "Width", "Height"):
        cube.setExpression(prop, "Dimensions.side")
    doc.recompute()
    return doc


def main():
    params = load_parameters()
    side = params["side"]
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    native = ROOT / "starter.FCStd"
    doc = build_document(side)
    try:
        validate_shape(doc.Cube.Shape, side)
        doc.saveAs(str(native))
        shutil.copyfile(native, out / native.name)
        doc.Cube.Shape.exportStep(str(out / "starter.step"))
        mesh = MeshPart.meshFromShape(Shape=doc.Cube.Shape, LinearDeflection=0.03,
                                      AngularDeflection=0.1, Relative=False)
        mesh.write(str(out / "starter.stl"))
    finally:
        App.closeDocument(doc.Name)

    reopened = App.openDocument(str(out / native.name))
    try:
        reopened.recompute()
        validate_shape(reopened.Cube.Shape, side)
    finally:
        App.closeDocument(reopened.Name)
    step = Part.Shape()
    step.read(str(out / "starter.step"))
    validate_shape(step, side)
    mesh = Mesh.Mesh(str(out / "starter.stl"))
    assert mesh.isSolid() and mesh.CountFacets >= 12
    assert mesh.Volume > 0 and abs(mesh.Volume - side ** 3) < max(1e-5, side ** 3 * 1e-6)
    bounds = mesh.BoundBox
    assert all(abs(v) < 1e-5 for v in (bounds.XMin, bounds.YMin, bounds.ZMin))
    assert all(abs(v - side) < 1e-5
               for v in (bounds.XLength, bounds.YLength, bounds.ZLength))
    edges, directed = Counter(), Counter()
    for facet in mesh.Facets:
        points = [tuple(round(c, 7) for c in point) for point in facet.Points]
        for a, b in zip(points, points[1:] + points[:1]):
            edges[tuple(sorted((a, b)))] += 1
            directed[(a, b)] += 1
    assert edges and all(count == 2 for count in edges.values()), "Non-watertight STL"
    assert all(directed[(b, a)] == count for (a, b), count in directed.items()), "Inconsistent STL orientation"
    report = {
        "parameters_mm": params,
        "dimensions_mm": [side, side, side],
        "expected_volume_mm3": side ** 3,
        "step_volume_mm3": step.Volume,
        "stl_volume_mm3": mesh.Volume,
        "stl_facets": mesh.CountFacets,
        "stl_watertight": True,
        "stl_consistently_oriented": True,
        "valid_closed_single_solid": True,
        "fcstd_reopen": "passed",
        "step_reopen": "passed",
        "freecad_version": ".".join(App.Version()[:3]),
        "physical_print_tested": False,
    }
    (out / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
