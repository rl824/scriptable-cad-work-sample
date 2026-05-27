// Parametric Desk Cable Management Clamp + Mounting Bracket
// Self-directed CAD work sample using dependency-free OpenSCAD.

plate_width = 80;
plate_depth = 38;
plate_thickness = 4;
clamp_wall_thickness = 4;
clamp_height = 28;
channel_width = 34;
channel_depth = 18;
channel_radius = 3;
screw_hole_diameter = 5;
screw_spacing = 55;
corner_radius = 4;
$fn = 48;

// Rounded rectangular plate centered on the origin.
module rounded_plate(width, depth, thickness, radius) {
    linear_extrude(height = thickness) {
        hull() {
            for (x = [-width / 2 + radius, width / 2 - radius]) {
                for (y = [-depth / 2 + radius, depth / 2 - radius]) {
                    translate([x, y, 0]) circle(r = radius);
                }
            }
        }
    }
}

// Two through-holes for mounting screws.
module screw_holes(spacing, diameter, height) {
    for (x = [-spacing / 2, spacing / 2]) {
        translate([x, 0, -1]) cylinder(h = height + 2, d = diameter);
    }
}

// Raised U-shaped clamp section with an open cable channel.
module cable_channel() {
    outer_width = channel_width + 2 * clamp_wall_thickness;
    outer_depth = channel_depth + clamp_wall_thickness;
    relief_radius = min(channel_radius, clamp_wall_thickness);

    translate([-outer_width / 2, -outer_depth / 2, plate_thickness]) {
        difference() {
            // Outer raised block for clamp walls.
            cube([outer_width, outer_depth, clamp_height]);

            // Cable clearance, open toward the front of the bracket.
            translate([clamp_wall_thickness, -1, clamp_wall_thickness]) {
                cube([
                    channel_width,
                    channel_depth + 1,
                    clamp_height + 1
                ]);
            }

            // Small rounded reliefs at the lower inside corners of the channel.
            for (x = [
                clamp_wall_thickness,
                clamp_wall_thickness + channel_width
            ]) {
                translate([x, -1, clamp_wall_thickness]) {
                    rotate([-90, 0, 0]) {
                        cylinder(
                            h = channel_depth + 1,
                            r = relief_radius
                        );
                    }
                }
            }
        }
    }
}

// Full bracket: rounded mounting plate, screw holes, and raised cable clamp.
module cable_clamp_bracket() {
    difference() {
        union() {
            rounded_plate(
                plate_width,
                plate_depth,
                plate_thickness,
                corner_radius
            );
            cable_channel();
        }

        screw_holes(
            screw_spacing,
            screw_hole_diameter,
            plate_thickness + clamp_height
        );
    }
}

cable_clamp_bracket();
