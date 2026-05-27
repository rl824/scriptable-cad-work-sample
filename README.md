# Scriptable CAD Work Sample

## Parametric Desk Cable Management Clamp + Mounting Bracket

This repository is a self-contained CAD/AEC work sample showing a small, practical, script-generated part: a configurable desk or workbench cable management clamp with a mounting plate, screw holes, and a U-shaped cable channel.

The project is intentionally modest. It is designed to show reproducible CAD thinking, parameter-driven modeling, dimension documentation, and validation habits from the perspective of a Computer Science student / incoming software engineer with beginner CAD experience.

## Why This Work Sample Exists

Many CAD workflows benefit from software engineering practices: readable source files, explicit parameters, reproducible outputs, and validation checklists. This sample demonstrates how I approach a CAD object as a scriptable design artifact rather than only a manually edited model.

The clamp/bracket is not presented as a certified mechanical design. It is a portfolio example for evaluating CAD scripting, documentation, and attention to model constraints.

## Tools Demonstrated

- OpenSCAD for parameterized constructive solid geometry
- FreeCAD Python for scripted solid generation
- Parametric CAD modeling
- Design documentation and dimension tracking
- Practical validation notes for visual and dimensional review

## Design Parameters

| Parameter | Default | Description |
| --- | ---: | --- |
| `plate_width` | 80 mm | Overall mounting plate width |
| `plate_depth` | 38 mm | Overall mounting plate depth |
| `plate_thickness` | 4 mm | Thickness of the base plate |
| `clamp_wall_thickness` | 4 mm | Wall thickness around the cable channel |
| `clamp_height` | 28 mm | Height of the raised clamp section |
| `channel_width` | 34 mm | Clear internal width for cable routing |
| `channel_depth` | 18 mm | Clear internal channel depth |
| `channel_radius` | 3 mm | Small inside-corner relief for the cable channel |
| `screw_hole_diameter` | 5 mm | Diameter of mounting screw holes |
| `screw_spacing` | 55 mm | Center-to-center spacing between screw holes |
| `corner_radius` | 4 mm | Radius for rounded plate corners |
| `$fn` | 48 | Circle resolution for curved OpenSCAD features |

## OpenSCAD Usage

1. Open `openscad/parametric_cable_clamp.scad` in OpenSCAD.
2. Press `F5` to preview the model.
3. Press `F6` to render the full geometry.
4. Adjust the named parameters at the top of the file.
5. Export to STL only after confirming dimensions and clearances.

The OpenSCAD model uses only built-in language features and does not require external libraries.

## FreeCAD Python Usage

1. Open FreeCAD.
2. Open the Python console or Macro editor.
3. Run `freecad/generate_cable_clamp.py` from inside FreeCAD's Python environment.
4. The script attempts to create a document and save `cable_clamp.FCStd` in the current working directory.

The FreeCAD script uses built-in FreeCAD modules only. If it is run with a normal system Python interpreter, it prints a clear message explaining that FreeCAD modules are required.

## Validation Summary

Before using this model as a portfolio artifact or exporting fabrication files, review:

- Screw holes are fully cut through the mounting plate.
- The cable channel remains open and visible.
- Parameter changes do not create inverted or overlapping geometry.
- OpenSCAD and FreeCAD dimensions match the documented defaults.
- Model orientation and origin are understandable.
- Exported files are generated only after visual and dimensional checks.

See `validation/checklist.md` for the full checklist.

## Limitations

- This is a self-directed CAD work sample.
- It is not a certified mechanical design.
- Dimensions are illustrative and should be reviewed before fabrication.
- Material choice, fastener selection, load capacity, installation conditions, and manufacturing tolerances are not validated here.
- The project demonstrates beginner-friendly CAD scripting and documentation, not professional CAD/AEC employment experience.

## Portfolio Submission Blurb

Scriptable CAD work sample: a parameterized desk cable management clamp and mounting bracket modeled in OpenSCAD and FreeCAD Python. The repository demonstrates reproducible CAD scripting, named design parameters, simple dimensional documentation, and a validation checklist. It is a self-directed technical sample from a Computer Science student / incoming software engineer with beginner CAD experience, focused on how software practices can support CAD workflows.
