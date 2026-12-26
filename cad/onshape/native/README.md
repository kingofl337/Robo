# Editable Onshape version

The working copy is the Part Studio "MK1 plate, editable" in the Onshape document "MK1 Model". Edit it there.

It is made only of normal Onshape features: dimensioned sketches, extrudes, fillets, planes, variables and Hole features. The origin is the center of the 28 mm bore. The Top plane is the cover face.

- Pocket sketches have square corners. The rounds are separate fillet features. Most use `#cornerRadius` and `#floorRadius`.
- Every hole is a tapped Hole feature, except the six 5 mm bored tab holes.
- The small cover groove was read from scans, so its sketch is fixed in place.
- Volume: 315,554 mm3, against 315,552 mm3 for Part Studio 1.

`part1.json` and `part2.json` are the feature definitions the studio was built from. `nat.py` and `nat2.py` wrote them. The electronics bay corners were finished by hand in Onshape, so they differ from `part2.json`.

Thread sizes are still to be confirmed on the real part. The six holes are 6-32, as set in the Onshape script.
