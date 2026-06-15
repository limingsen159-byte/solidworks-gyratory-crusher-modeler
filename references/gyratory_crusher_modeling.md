# Gyratory crusher modeling guide

## Component hierarchy

For a full crusher, decompose the model instead of creating one monolithic part.

1. Lower shell / main frame
   - revolved tapered shell
   - flange rings
   - rib features
   - inspection covers and mounting feet as simplified bosses when dimensions are missing
2. Upper shell / spider
   - top shell ring
   - spider arms
   - central hub
   - feed opening envelope
3. Crushing chamber
   - concave liners as segmented rings or a simplified revolved liner
   - mantle as revolved cone/frustum
   - discharge opening reference geometry
4. Motion/support group
   - main shaft
   - eccentric sleeve
   - bearing stack placeholders
   - hydraulic support piston placeholder
5. Drive group
   - bevel gear placeholder
   - pinion shaft placeholder
   - motor/drive interface as bounding geometry unless details are provided

## Parameter checklist

Ask for or infer these values before production-grade modeling:

- crusher type/model and nominal feed opening,
- overall height and maximum outside diameter,
- shell top/bottom diameters,
- shell wall thickness,
- mantle top/bottom diameters and height,
- concave liner profile,
- eccentric throw and shaft offset,
- main shaft diameter and length,
- spider arm count, width, height, and hub diameter,
- flange bolt patterns,
- discharge opening and adjustment range,
- material/thickness requirements for drawings or simulation.

## Concept defaults

When the user wants a concept model and does not provide exact dimensions, use clearly labeled placeholders. Good default behavior:

- model in millimeters,
- origin at crusher centerline and base plane,
- Z axis vertical,
- revolve shell/mantle/shaft profiles around the centerline,
- create separate parts for shell, mantle, shaft, spider,
- export both native and STEP files.

Never present a proportional concept as a verified engineering design.
