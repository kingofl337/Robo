# MK1 side plate, two-piece fit check

A plastic copy of the plate for checking fit against the original parts. For fit checks only, not for use on the robot.

**Do not print this version.** The gauges showed that many hole positions are wrong by up to several millimeters. New files will follow from the flatbed scans.

Run the [check gauges](../gauges) first. Hole positions that came from photos may still move.

![Pieces](pieces.png)

| File | Size, mm | Notes |
|---|---|---|
| `01-gearbox-half.step` | 332.6 x 129.8 x 12.8 | Cover face down |
| `02-ten-hole-half.step` | 296.4 x 129.8 x 12.8 | Cover face down. Needs support in the small cover recess |
| `03-raised-rib.step` | 315 x 56 x 2.4 | Glues into the slot in the gearbox half |
| `04-splice-bar.step` | 40 x 28 x 2 | Glues to the pocket floor across the seam |
| `00-all-parts-assembled.step` | | For looking at only, not for printing |

Also needed: four 2 x 12 mm steel pins, a 2 mm drill, glue.

## Printing

- PLA, 0.4 mm nozzle, 0.2 mm layers, 4 walls.
- Scale X 100.17%, Y 100.05%, Z 100%, from the calibration bar. Keep the length along X and don't rotate.
- One half per plate.
- Supports only under the small cover recess on `02-ten-hole-half`. It is a 44 mm ceiling 1.5 mm above the bed.

## Assembly

1. Clean the pin holes with a 2 mm drill, turned by hand.
2. Fit the four pins dry and check that the halves close and lie flat.
3. Glue the seam and the splice bar, and clamp it flat.
4. Glue the rib into its slot. It should stand 1.2 mm above the cover face. It is thin where the 28 mm bore cuts into it.
5. Drill the small screw holes to size if screws are to go in. They print undersize.

## Differences from the plate model

- The seam, the pin holes and the rib slot (0.1 mm clearance a side).
- The thin L-shaped rib in the small cover recess is 0.2 mm taller, so it reaches the bed.

## Prints poorly

- The metal over the O-ring grooves is 0.4 mm in places, which is two layers.
- The sloped undersides of the tabs come out rough.
- Bores show position, not bearing fit.
