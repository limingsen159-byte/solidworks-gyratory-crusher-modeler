# Input and output modes

## Natural language input

Extract a structured parameter table. Example fields:

- overall_height_mm
- shell_bottom_dia_mm
- shell_top_dia_mm
- mantle_bottom_dia_mm
- mantle_top_dia_mm
- shaft_dia_mm
- spider_arm_count
- bolt_pattern_count
- output_formats

If a value is ambiguous, ask only for dimensions that materially change the model.

## Image or sketch input

Use the image as a reference only unless dimensions are visible. Ask for a scale dimension if none is provided. Convert the visible geometry into:

- main profiles,
- centerlines,
- hole/bolt locations,
- approximate proportions,
- missing-dimension assumptions.

## Table or Excel input

Map rows to components, parameters, and output files. Validate units and detect conflicting values before modeling. For batch generation, create one output folder per variant.

## Output modes

Support all requested modes when practical:

1. Native model: `.SLDPRT`, `.SLDASM`.
2. Neutral CAD: `.STEP`.
3. Mesh: `.STL` for 3D printing/preview only.
4. Drawing: `.SLDDRW` and `.PDF` when drawing templates or drawing requirements are provided.
5. Documentation: parameter JSON/CSV and assumption log.

## Completion checklist

Report:

- exact output folder,
- file list,
- which outputs succeeded or failed,
- modeling assumptions,
- next dimensions needed for accurate crusher design.
