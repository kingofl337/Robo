# MK1 plate check gauges

Printed gauges for checking the side plate model against the real plate. STEP files, millimeters, true size. Positions come from the [flatbed scans](../../scans); the drawing is `drawings/MK1-design-dimensions.pdf`. None of the `-v2` pieces has been test printed yet.

Printer: 350 mm bed, PLA, 0.4 mm nozzle, 0.2 mm layers, 4 walls, no supports, every piece flat as it sits in the file. Scale X 100.17%, Y 100.05%, Z 100% (from the calibration bar). Import each plate file as one object and don't rotate or auto-arrange it.

## First: the gearbox rim template

`00-rim-template-and-19-plug.step` holds `12-gearbox-rim-v5` (129 x 124 mm) and `23-plug-19-tall`. Ribbed side, lettering up. Put in the 27.85 plug, then the 16 plug, and look straight down through the small holes. Every screw hole should show whole.

The ear reaches the hole at the edge of the plate, 2.400 in from the 28 mm bore. The ear's hole is 5.1 mm and the plate's hole should show centered in it. The thread is not confirmed. 10-32 is only a working guess.

Then push the tall 19 plug through the template into the 19 mm bore. It should drop in without force. The first 19 plug is too short to reach, because the bore sits 9.6 mm below the rim.

The first print of this template was drawn with the screws starting at 0 degrees, and every hole was off to the same side, so the 0.8 degree turn is real. See `drawings/MK1-rim-template-holes.png`.

![Rim template](rim-template.png)

## 1. Questions plate, print next

**Start with gauge A:** `00-gauge-A-and-sliders.step` has the gauge, its 28 bore slider and all three screw sliders. A uses one screw slider. The other two are for gauge C.

![Gauge A in use](gauge-A-in-use.png)

**Next:** `00-gauges-B-C-D-F-G.step`, about 238 x 129 mm. Gauge C uses the two spare sliders from the gauge A print. E is left out, because the rim template already checked that circle.

![Gauges B, C, D and F in use](gauges-B-C-D-F-in-use.png)

`00-questions-one-plate-v2.step`: 14 pieces, about 250 x 175 mm.

![Questions plate](plate-questions.png)

Gauges A to D: set the cones in the holes, then stand the matching slider in the hole that shows through the window. The longest line on each part is 0. Find the pair of lines that match best and count lines from 0. Each line is 0.1 mm, plus toward the + mark.

| Gauge | Side | Question | Reading |
|---|---|---|---|
| A, small window | cover | Distance between the long cover screw rows | 0 = 66.42 mm, -4 = 2.600 in, +2 to +3 = 2.625 in |
| A, large window | cover | Is the 28 mm bore in line with its screw? | 0 = yes |
| B, along | cover | Six-hole spacing, over two spaces | 0 = 26.16 mm, -3 = 26.00 mm |
| B, across | cover | Six-hole spacing across | 0 = 38.10 mm |
| C, 45.64 | cover | Port holes | 0 = 45.64 mm, +3 to +4 = 46.0 mm |
| C, 42.50 | cover | Port to black cover holes | 0 = 42.50 mm |
| D | ribbed | 28 mm bore to the nearest tab hole | 0 = 117.33 mm |
| E | ribbed | Rim screw circle. Turns on the 27.85 plug | The end whose hole centers is right: A 4.350 in, B 4.500 in |
| F | cover | End bore screws. Turns on the 19 plug | Center one, and the other three should center too |
| G | cover | Six-hole size | 4.0 mm, less 0.1 for each step still showing |

A reading is good to about 0.1 mm.

**Readings so far, 25 December:** gauge A read 0 in both windows. Gauges B, C and D were reported OK. F and G could not be used, because broken studs are still in those holes. The far end templates looked good, 26 December.

## 2. Far end templates, print next

`00-far-end-templates.step`: the ten-hole end and small cover templates with two 4.25 pins, about 234 x 119 mm. Also needs the 7.92 pin and a 2.28 pin.

![Far end templates in use](far-end-in-use.png)

## 3. All templates plate

`00-templates-one-plate-v4.step`: five templates and one 2.28 pin (the rim template is in its own file above), about 340 x 340 mm. No room for a brim. A triangle beside a hole marks a position that did not come out round or is uncertain.

![Templates plate](plate-templates.png)

| Template | Side | Locate with |
|---|---|---|
| `02-middle-v2` | cover | two 2.28 pins |
| `04-ten-hole-end-v2` | cover | two 4.25 pins |
| `06-small-cover-v2` | cover | 7.92 pin and a 2.28 pin |
| `08-gearbox-end-v2` | cover | 27.85 plug and a 2.28 pin |
| `12-gearbox-rim-v5` | ribbed | 27.85 plug and 16 plug, then the tall 19 plug as a check |
| `13-tab-strip-v2` | ribbed | two 5.0 pins |

## Still good from the first set

Pins 05, 07, 14 and 21, plugs 09 to 11, depth gauges 15 to 17, 18 groove and rib, 19 thickness, 20 corner radius and 22 spacing plugs. The first templates and the 2.9 pin were removed, because their hole positions came from stitched photos.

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
