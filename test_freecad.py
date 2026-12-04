"""Check committed or exported native CAD and exercise its editable parameter."""
import sys
from pathlib import Path

import FreeCAD as App

from build import ROOT, load_parameters, validate_shape


def check_document(doc, side):
    doc.recompute()
    assert all("Invalid" not in obj.State for obj in doc.Objects)
    assert doc.Dimensions.TypeId == "Spreadsheet::Sheet"
    assert doc.Cube.TypeId == "Part::Box"
    expressions = {path.lstrip("."): expr for path, expr in doc.Cube.ExpressionEngine}
    for prop in ("Length", "Width", "Height"):
        assert "Dimensions.side" in expressions[prop]
        assert abs(getattr(doc.Cube, prop).Value - side) < 1e-7
    assert abs(doc.Dimensions.get("side").Value - side) < 1e-7
    validate_shape(doc.Cube.Shape, side)


def main():
    source = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "starter.FCStd"
    side = load_parameters()["side"]
    doc = App.openDocument(str(source))
    try:
        check_document(doc, side)
        for edited_side in (side * 0.75, side * 1.25, side):
            sheet = doc.Dimensions
            sheet.set(sheet.getCellFromAlias("side"), f"{edited_side} mm")
            check_document(doc, edited_side)
    finally:
        App.closeDocument(doc.Name)  # Do not save the test edits.
    print(f"PASS: {source.name} matches JSON and remains editable through side changes")


if __name__ == "__main__":
    main()
