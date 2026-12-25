# MK1 side plate for Onshape

**Out of date. Don't use this version yet.** It draws the plate from before the flatbed scans, with many holes and outlines several millimeters off. A new script will follow once the templates confirm the dimensions.

`mk1-side-plate.fs` is an Onshape FeatureScript. It draws the plate from sketches, extrudes, cuts and fillets, with the dimensions editable in the feature dialog.

## Use it

1. In an Onshape document, click **+** at the bottom left and choose **Create Feature Studio**.
2. Delete what is in it, paste in the whole of `mk1-side-plate.fs`, and click **Commit**.
3. If the first two lines are flagged, put back the two lines Onshape wrote there (`FeatureScript ...;` and `import(...)`) and keep the rest.
4. In a Part Studio, open **Add custom features** at the right end of the toolbar, pick this document, and add the features.

## Features

- **MK1 side plate** draws the whole plate in one step.
- **MK1 stage 1** to **stage 6** draw the same plate in stages: blank, ribbed-side pockets, gearbox, standoffs, cover side and square seat, holes. Add them in order. Your own features can go between them.

Use one or the other, not both in the same Part Studio.

"Keep the sketches" leaves every sketch in place, for use in your own features.

## What changes from the dialog, and what doesn't

Depths, heights, hole sizes, bores, hole spacings and the corner radius of the straight-sided pockets are in the dialog. The outlines of the odd-shaped pockets, the ribs in the gearbox and the seal groove paths are lists of points near the top of the script.

## Checks

The script's steps were rebuilt in another CAD tool and matched the plate model: 333,448 against 333,447 cubic mm, with no difference on 86 slices. It has not been run in Onshape itself.

Many positions are still scaled from photos. Not ready to cut.
