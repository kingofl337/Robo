# MK1 plate check gauges

**Out of date.** These were made before the flatbed scans, and most of the photo-placed holes in them are wrong. New ones will follow.

Printed templates and gauges for checking the side plate model against the real plate. STEP files, millimeters, true size.

![All pieces](overview.png)

Printer: 350 mm bed, PLA, 0.4 mm nozzle, 0.2 mm layers, 3 to 4 walls, no supports, flat side down. Use a brim on the tab strip.

## Everything on one plate

`00-all-gauges-one-plate.step` holds every piece below except the calibration bar, with two each of the 2.9, 4.25 and 5.0 pins. That is 23 pieces, laid out for a 350 mm bed (about 342 x 344 mm).

![One plate](one-plate.png)

- Import it as one object, so the pieces keep their places. Center it on the bed and don't rotate or auto-arrange it.
- Scale the whole object by the calibration values. The effect on the small gauges is under 0.15 mm.
- There is no room for a brim. The smallest gap between pieces is 2.8 mm.

## Print order

| File | Print | Checks | Scale |
|---|---|---|---|
| `01-calibration-bar` | 1 | The printer itself. Print first. | 100% |
| `02-middle` | 1 | Cover side: six holes, port and black-piece standoffs, cover screws, large window | calibrated |
| `03-pin-2.9` | 2 | Locates `02-middle` in the six holes | 100% |
| `04-ten-hole-end` | 1 | Cover side: ten-hole grid, antenna and edge holes | calibrated |
| `05-pin-4.25` | 2 | Locates `04-ten-hole-end` | 100% |
| `06-small-cover` | 1 | Cover side: small cover screws and window. Sits inside `04-ten-hole-end` | calibrated |
| `07-pin-7.92` | 1 | Locates `06-small-cover` in the large threaded hole | 100% |
| `08-gearbox-end` | 1 | Cover side: bores, cover screws, end-bore screws | calibrated |
| `09-plug-27.85` | 1 | Locates `08-gearbox-end` and `12-gearbox-rim` in the large bore | 100% |
| `10-plug-16` | 1 | Lines up the templates at the 16 mm bore. Marks show any error in bore distance | 100% |
| `11-plug-19` | 1 | End bore size | 100% |
| `12-gearbox-rim` | 1 | Ribbed side: gearbox rim screws and bores | calibrated |
| `13-tab-strip` | 1 | Ribbed side: six tab holes, 12 in overall | calibrated |
| `14-pin-5.0` | 2 | Locates `13-tab-strip` | 100% |
| `15-depth-4.0-and-4.8` | 1 | Six-hole pocket depth, rail to grid rib step | 100% |
| `16-depth-5.85-and-9.6` | 1 | Plain pocket depth, gearbox depth | 100% |
| `17-depth-10.5-and-11.5` | 1 | Pocket depths beside the gearbox and at the edge | 100% |
| `18-groove-and-rib` | 1 | O-ring groove 1.95 x 1.6, rib 1.7 x 1.2 | 100% |
| `19-thickness` | 1 | 8.0, 12.8 edge, 14.0 over the rib | 100% |
| `20-corner-radius-stick` | 1 | Pocket corner radius: 3.175 and one size either side | 100% |
| `21-pin-2.28` | 1 | Cover screw holes. Fragile, print a spare | 100% |

## Calibration

Let the bar cool, then measure outside to outside:

- X 200: full length of the long side
- X 100: from the corner end to the step
- Y 100: full length of the short leg

Printed walls also come out slightly fat, which adds a fixed amount to every outside length. Comparing the two X lengths cancels that out:

- X scale = 100 / (X 200 - X 100)
- Wall growth = X 100 - (X 200 - X 100)
- Y scale = 100 / (Y 100 - wall growth)

Results for the first print (PLA): X 200 = 199.82, X 100 = 99.99, Y 100 = 100.11.
Wall growth is about 0.16 mm. **Use X 100.17%, Y 100.05%, Z 100%** for the pieces marked calibrated.

Print the calibrated pieces in the same direction on the bed as the scale was worked out.

## Reading the templates

- Scrape off loose corrosion so the template sits flat. Put it on with the text facing you and the arrow toward the gearbox end.
- Push the locating pins or plug in first, then look through the other holes.
- The sight holes are 1 mm larger than the real holes. An even ring means the position is right. If the template covers any part of the real hole, it is more than 0.5 mm off.
- A raised ring around a hole means its spacing was measured with calipers. A hole with no ring was placed from photos, so a miss there is more likely. Two measured holes have no ring because there was no room: one corner of the ten-hole grid, and the port hole in the window notch.
- Pins and plugs are 0.25 mm under size. They check fit, not exact diameter.
- The small cover pad shape and the tab lip position are guesses.

## Spacing plugs

`22-spacing-plugs.step` holds four pairs of plugs for measuring the distance between two holes with calipers. Still current. Print at 100%, pins up, no supports, 0.12 mm layers if possible.

The dimples give the pin size: one is 3.3 mm, two is 3.4, three is 3.5, four is 3.6.

1. Use the largest pair that goes in without force. Seat the plugs flat on the cover side.
2. Measure across the outside of both posts, then between the insides, down near the flange.
3. Add the two and halve the total. That is the center distance. The post's printed size cancels out.

For the six holes, measure hole 1 to hole 3 along the plate and halve the center distance to get the spacing.
