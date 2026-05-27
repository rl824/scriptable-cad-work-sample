"""
Generate a parametric desk cable management clamp in FreeCAD.

This script is intended to run inside FreeCAD's Python environment, either
from the Macro editor or the Python console. It uses only built-in FreeCAD
modules and attempts to save a document named cable_clamp.FCStd.
"""

from __future__ import annotations

import os


# Parameters mirror the OpenSCAD model concept.
PLATE_WIDTH = 80.0
PLATE_DEPTH = 38.0
PLATE_THICKNESS = 4.0
CLAMP_WALL_THICKNESS = 4.0
CLAMP_HEIGHT = 28.0
CHANNEL_WIDTH = 34.0
CHANNEL_DEPTH = 18.0
CHANNEL_RADIUS = 3.0
SCREW_HOLE_DIAMETER = 5.0
SCREW_SPACING = 55.0
CORNER_RADIUS = 4.0


try:
    import FreeCAD as App
    import Part
except ImportError:
    print(
        "FreeCAD modules were not found. Run this script inside FreeCAD's "
        "Python environment, for example from the Macro editor."
    )
    raise SystemExit(1)


def make_rounded_plate() -> Part.Shape:
    """Create a rounded rectangular mounting plate centered on the origin."""
    z_min = 0.0
    z_max = PLATE_THICKNESS
    x_min = -PLATE_WIDTH / 2.0
    x_max = PLATE_WIDTH / 2.0
    y_min = -PLATE_DEPTH / 2.0
    y_max = PLATE_DEPTH / 2.0
    r = CORNER_RADIUS

    points = [
        App.Vector(x_min + r, y_min, z_min),
        App.Vector(x_max - r, y_min, z_min),
        App.Vector(x_max, y_min + r, z_min),
        App.Vector(x_max, y_max - r, z_min),
        App.Vector(x_max - r, y_max, z_min),
        App.Vector(x_min + r, y_max, z_min),
        App.Vector(x_min, y_max - r, z_min),
        App.Vector(x_min, y_min + r, z_min),
    ]

    edges = [
        Part.makeLine(points[0], points[1]),
        Part.makeCircle(r, App.Vector(x_max - r, y_min + r, z_min), App.Vector(0, 0, 1), -90, 0),
        Part.makeLine(points[2], points[3]),
        Part.makeCircle(r, App.Vector(x_max - r, y_max - r, z_min), App.Vector(0, 0, 1), 0, 90),
        Part.makeLine(points[4], points[5]),
        Part.makeCircle(r, App.Vector(x_min + r, y_max - r, z_min), App.Vector(0, 0, 1), 90, 180),
        Part.makeLine(points[6], points[7]),
        Part.makeCircle(r, App.Vector(x_min + r, y_min + r, z_min), App.Vector(0, 0, 1), 180, 270),
    ]

    wire = Part.Wire(edges)
    face = Part.Face(wire)
    return face.extrude(App.Vector(0, 0, z_max))


def make_cable_clamp() -> Part.Shape:
    """Create a raised clamp block and cut the cable channel from it."""
    outer_width = CHANNEL_WIDTH + 2.0 * CLAMP_WALL_THICKNESS
    outer_depth = CHANNEL_DEPTH + CLAMP_WALL_THICKNESS
    relief_radius = min(CHANNEL_RADIUS, CLAMP_WALL_THICKNESS)

    outer = Part.makeBox(
        outer_width,
        outer_depth,
        CLAMP_HEIGHT,
        App.Vector(-outer_width / 2.0, -outer_depth / 2.0, PLATE_THICKNESS),
    )

    channel_cutout = Part.makeBox(
        CHANNEL_WIDTH,
        CHANNEL_DEPTH + 1.0,
        CLAMP_HEIGHT + 1.0,
        App.Vector(
            -CHANNEL_WIDTH / 2.0,
            -outer_depth / 2.0 - 0.5,
            PLATE_THICKNESS + CLAMP_WALL_THICKNESS,
        ),
    )

    lower_corner_reliefs = [
        Part.makeCylinder(
            relief_radius,
            CHANNEL_DEPTH + 1.0,
            App.Vector(
                x_pos,
                -outer_depth / 2.0 - 0.5,
                PLATE_THICKNESS + CLAMP_WALL_THICKNESS,
            ),
            App.Vector(0, 1, 0),
        )
        for x_pos in (-CHANNEL_WIDTH / 2.0, CHANNEL_WIDTH / 2.0)
    ]

    clamp = outer.cut(channel_cutout)
    for relief in lower_corner_reliefs:
        clamp = clamp.cut(relief)
    return clamp


def make_screw_hole_cutters() -> list[Part.Shape]:
    """Create vertical cylinders used to cut the mounting screw holes."""
    cutters = []
    for x_pos in (-SCREW_SPACING / 2.0, SCREW_SPACING / 2.0):
        cutters.append(
            Part.makeCylinder(
                SCREW_HOLE_DIAMETER / 2.0,
                PLATE_THICKNESS + CLAMP_HEIGHT + 2.0,
                App.Vector(x_pos, 0, -1.0),
                App.Vector(0, 0, 1),
            )
        )
    return cutters


def build_model() -> Part.Shape:
    """Build the complete cable clamp bracket shape."""
    model = make_rounded_plate().fuse(make_cable_clamp())
    for cutter in make_screw_hole_cutters():
        model = model.cut(cutter)
    return model.removeSplitter()


def main() -> None:
    doc = App.newDocument("cable_clamp")
    part = doc.addObject("Part::Feature", "Parametric_Cable_Clamp")
    part.Shape = build_model()
    doc.recompute()

    save_path = os.path.abspath("cable_clamp.FCStd")
    try:
        doc.saveAs(save_path)
        print(f"Saved FreeCAD document: {save_path}")
    except Exception as exc:
        print(f"Model generated, but the document could not be saved: {exc}")


if __name__ == "__main__":
    main()
