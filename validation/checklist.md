# Validation Checklist

Use this checklist before exporting screenshots or fabrication-oriented files. The model is a portfolio work sample, not a certified mechanical design.

## OpenSCAD Checks

- Open `openscad/parametric_cable_clamp.scad` without parser errors.
- Preview with `F5` and render with `F6`.
- Confirm the rounded mounting plate appears centered and flat.
- Confirm screw holes are visible and fully cut through the mounting plate.
- Confirm the raised clamp section is attached to the plate.
- Confirm the cable channel opening remains visible from the front.
- Change one parameter at a time and confirm the model still renders.

## FreeCAD Checks

- Run `freecad/generate_cable_clamp.py` inside FreeCAD's Python environment.
- Confirm the generated document contains a solid named `Parametric_Cable_Clamp`.
- Confirm `cable_clamp.FCStd` saves successfully.
- Inspect the model in axonometric view and confirm the same design intent as the OpenSCAD model.
- Confirm boolean cuts for screw holes and channel clearance are visible.

## Dimensional Checks

- README dimensions match the script parameters.
- Plate width, depth, and thickness match the documented defaults.
- Screw hole diameter is large enough to be visible and cut through the plate.
- Screw spacing fits within the plate width with reasonable edge distance.
- Cable channel width and depth remain smaller than the outer clamp dimensions.
- Channel radius is no larger than the available wall thickness.
- Clamp wall thickness remains positive after parameter changes.

## Visual Checks

- Model origin and orientation are understandable.
- The mounting plate reads as the base of the part.
- The cable channel reads as an open U-shaped clamp section.
- Rounded corners are visible on the plate.
- There are no obvious floating bodies, inverted walls, or accidental self-intersections.
- The part looks like a practical under-desk or workbench cable-management bracket.

## Export Checks

- Export only after visual and dimensional review.
- Confirm STL, STEP, or OBJ exports are generated from the final rendered solid.
- Open exported files in a viewer before attaching them to a portfolio or application.
- Keep generated export files out of Git unless they are intentionally added.

## Common Failure Modes

- Screw spacing larger than plate width, causing holes to intersect the plate edge.
- Channel width too large for the clamp wall thickness and outer clamp body.
- Clamp height too small to show a usable cable passage.
- Plate thickness too thin to make screw holes or the clamp base visually clear.
- README dimensions drifting out of sync with script defaults.
- FreeCAD boolean operations failing after extreme parameter changes.
