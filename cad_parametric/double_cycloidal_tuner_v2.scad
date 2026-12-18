// ============================================================================
// 3D-Printed-Cycloidal-Drive-V2 — 225:1 Double-Cycloidal Parametric Disk Pair
// Two 180-degree phase-offset disks (15:1 x 15:1 = 225:1) with FDM clearance
// ============================================================================

$fn = 64;

ring_pins        = 16;    // Each stage ratio = ring_pins - 1 = 15 -> 15*15 = 225:1
ring_pcd         = 56.0;
pin_d            = 5.0;
eccentricity     = 1.2;
disk_h           = 5.5;
bearing_6701_od  = 18.0;
mr106_od         = 10.0;
output_pcd       = 33.0;
fdm_clearance    = 0.15;
samples          = 240;

function cyc_xy(t, R, rp, e, N) =
    let(
        psi = atan2(sin((1 - N) * t), (R / (e * N)) - cos((1 - N) * t)),
        x = R * cos(t) - rp * cos(t + psi) - e * cos(N * t),
        y = -R * sin(t) + rp * sin(t + psi) + e * sin(N * t)
    ) [x, y];

module v2_disk() {
    pts = [for (i = [0 : samples - 1]) cyc_xy(i * 360 / samples, ring_pcd / 2, pin_d / 2 + fdm_clearance, eccentricity, ring_pins)];
    linear_extrude(height = disk_h)
        difference() {
            polygon(points = pts);
            circle(d = bearing_6701_od + fdm_clearance);
            for (k = [0 : 5]) {
                a = k * 60;
                translate([(output_pcd / 2) * cos(a), (output_pcd / 2) * sin(a)])
                    circle(d = mr106_od + 2 * eccentricity + fdm_clearance);
            }
        }
}

// Render balanced dual-disk pair side-by-side for print plate
translate([-34, 0, 0]) v2_disk();
translate([34, 0, 0]) rotate([0, 0, 180]) v2_disk();
