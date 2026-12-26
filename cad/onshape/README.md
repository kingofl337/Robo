# MK1 side plate in Onshape

`mk1-side-plate.fs` draws the plate in Onshape from the model the check gauges confirmed. Built and checked in Onshape on 26 December with library version 3149: 47 features, no errors, one part, 315,476 mm3, which is the volume the source model predicts.

**Not ready to cut.** Thread sizes and some depths are still guesses.

## Features

| Feature | What it does |
|---|---|
| MK1 shape | Draws one of 29 shapes from its own sketch. Add them in number order. Depth and floor radius can be changed. |
| MK1 holes | Adds one of 18 groups of same-size holes, each from its own sketch, with Onshape's own Hole feature. Thread and blind depth can be changed. |
| MK1 side plate | Draws everything in one feature. Not yet tried in Onshape. |

The outlines are in the script, so change an outline there and not in the sketch.

## Threads

| Thread | Holes | Basis |
|---|---|---|
| None, bored 5 mm | 6 tab holes | Measured |
| 3/8-16 | Square seat | Measured 7.92 mm |
| 4-40 | Cover, standoff and antenna screws | Cover screw holes measured 2.28 mm. The antenna screws are a guess |
| 10-32 | Ten-hole grid, rail, edge, pad and antenna holes | Guess |
| 8-32 | Four around the 19 mm bore | Guess from the scans |
| 6-32 | Six holes | Set in the Onshape script, not confirmed on the part |

## Use in another document

1. Create a Feature Studio, replace its contents with `mk1-side-plate.fs`, and commit.
2. In an empty Part Studio, open the custom feature menu at the end of the toolbar.
3. Add MK1 shape 01 to 29, then MK1 holes 01 to 18.
