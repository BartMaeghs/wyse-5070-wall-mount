# Dell Wyse 5070 Slim wall mount

A two-piece, 3D-printable wall mount for the Dell Wyse 5070 Slim. The cradle mounts with four screws spaced **100 × 100 mm** apart. The PC lowers into the cradle, and the power adapter basket hooks onto the lower bar.

![CAD preview of the cradle and adapter basket](docs/preview.png)

## Print files

| Part | Download |
| --- | --- |
| PC cradle | [Cradle STL](print/main_cradle.stl) |
| Power adapter basket | [Basket STL](print/adapter_basket.stl) |

Print in PETG. Start with 0.2 mm layers, six perimeters, six top and bottom layers, and 40–50% infill. Place the cradle wall-side down and the basket bottom-side down. Check the slicer preview for support under the cradle overhangs and basket hooks. Remove any support residue from the hook slots before test-fitting the parts. The cradle's footprint is 196 × 194 mm before adding a brim.

## Fit

- **PC:** Designed around the Dell Wyse 5070 Slim's 184 × 35.6 × 184 mm enclosure. Remove the desktop stand before fitting.
- **Power adapter:** The basket has an internal length of 122 mm and depth of 36 mm. The reference adapter envelope is 120 × 35 × 55 mm (length × depth × height). Measure your adapter and check that its plugs clear the end stops.
- **Wall:** Allow roughly 196 × 275 mm of wall space and 68 mm of depth for the assembly, plus room for cables and lifting the PC out. Check that the cradle supports clear the vents on your unit.

## Installation

1. Fasten the cradle to the wall using four screws in the 100 × 100 mm pattern. Use fasteners suitable for your wall. The cradle has 5 mm through-holes, flat-bottomed 12 mm head recesses, and 8 mm of material beneath each screw head.
2. Hold the empty basket slightly raised, move it toward the wall, then lower both hooks onto the bar. To remove it, lift it about 15 mm and pull it forward.
3. Place the adapter in the basket. Lower the PC onto the cradle supports with its front and rear ports facing left and right. Leave slack in the cables so they cannot pull either part upward.

![Attaching and removing the power adapter basket](docs/Wyse5070_Attachment_Clear_View.gif)

## Design files

Edit [design.py](cad/design.py) and run `python cad/design.py` with CadQuery 2.7 and Matplotlib to regenerate the models and preview. The adapter dimensions are near the top of the script.

[Cradle STEP](cad/main_cradle.step) · [Basket STEP](cad/adapter_basket.step) · [Assembly STEP](cad/assembly.step)

The assembly STEP includes simplified PC and adapter envelopes for checking fit. The [CAD checks](docs/geometry_checks.json) and [STL mesh checks](docs/STL_checks.json) cover geometry. Load capacity and thermal performance have yet to be verified.

## References

- [Dell Wyse 5070 data sheet](https://www.delltechnologies.com/asset/en-gb/products/thin-clients/technical-support/Wyse_5070_executive_summary_and_data_sheet.pdf)

## License

The mount design, CadQuery source, and STEP and STL exports are licensed under [CC BY-NC 4.0](LICENSE).
