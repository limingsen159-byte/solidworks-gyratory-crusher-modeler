---
name: solidworks-gyratory-crusher-modeler
description: create and control solidworks 2022 models for gyratory crusher mechanical equipment on a windows computer. use when the user asks codex or chatgpt to directly operate solidworks, build 3d parametric parts or assemblies, convert natural-language dimensions, sketches/images, or tables into editable solidworks files, generate sldprt/sldasm/slddrw/step/stl/pdf outputs, or automate modeling workflows for crusher shells, mantles, concaves, eccentric assemblies, shafts, bearings, spiders, liners, bases, and related mining machinery.
---

# SolidWorks Gyratory Crusher Modeler

Use this skill to help Codex control a local Windows installation of SOLIDWORKS 2022 and create editable gyratory crusher models. Prefer real SOLIDWORKS objects and features over mesh-only geometry.

## Default execution strategy

1. Confirm the requested model scope: part, assembly, drawing, or full machine layout.
2. Convert the user's input into a parameter table before running scripts. Accept:
   - natural-language dimensions,
   - hand sketch or reference image descriptions,
   - Excel/CSV dimension tables,
   - pasted BOMs or design notes.
3. Use the local SOLIDWORKS COM API through Python when Codex has Windows execution access.
4. If COM control fails, generate a VBA macro fallback and tell the user how to run it in SOLIDWORKS.
5. Save outputs to the default workspace unless the user specifies another path:
   `D:\codex-workspace\solidworks-gyratory-crusher`.
6. For every modeling run, produce at least:
   - editable native file: `.SLDPRT` or `.SLDASM`,
   - neutral exchange file: `.STEP`,
   - optional manufacturing/preview outputs when requested: `.STL`, `.PDF`, `.SLDDRW`.

## Local setup assumptions

The target computer should have:

- Windows.
- SOLIDWORKS 2022 desktop installed and licensed.
- Python available to Codex.
- `pywin32` installed with `pip install pywin32`.
- A writable project directory such as `D:\codex-workspace\solidworks-gyratory-crusher`.

Before complex modeling, run `scripts/test_solidworks_connection.py` from the user's local Codex environment. Do not assume SOLIDWORKS COM works until that check succeeds.

## Modeling workflow

### 1. Build the parameter plan first

Before creating geometry, write a short parameter plan with:

- units, usually millimeters,
- coordinate system and origin,
- main components,
- key diameters, heights, tapers, offsets, bolt counts, and clearances,
- output files to save.

For missing dimensions, choose one of these approaches:

- Ask the user when the missing value is functionally important.
- Use a clearly labeled placeholder only for visual/concept models.
- Use common proportional defaults only for early concept models and mark them as assumptions.

### 2. Prefer assembly decomposition for gyratory crushers

For a full gyratory crusher, model as an assembly with separate components:

- main frame or lower shell,
- upper shell / spider frame,
- concave liner set,
- mantle,
- main shaft,
- eccentric sleeve,
- drive gear / pinion placeholder,
- bearing housings,
- hydraulic support / adjustment elements,
- feed opening and discharge opening reference geometry.

For each component, create separate `.SLDPRT` files and then insert into one `.SLDASM` where possible.

### 3. Use SOLIDWORKS feature-first construction

Prefer operations that remain editable in SOLIDWORKS:

- sketches with named dimensions,
- extrude boss/base,
- revolve boss/base for cones, shells, mantles, shafts, and liners,
- extrude cut / revolve cut for hollows and profiles,
- circular pattern for bolts, ribs, liners, or holes,
- fillet/chamfer for manufacturable edges,
- reference planes and axes for assemblies.

Avoid STL-only output unless the user requests mesh export.

### 4. Use scripts bundled with this skill

- `scripts/test_solidworks_connection.py`: verify that Python can attach to or launch SOLIDWORKS.
- `scripts/solidworks_com_helpers.py`: reusable helpers for COM connection, units, saving, and rough feature creation.
- `scripts/create_gyratory_concept.py`: generate a simplified parametric gyratory crusher concept model and export native/neutral formats. Use it as a starting point, then customize per user dimensions.
- `references/gyratory_crusher_modeling.md`: component breakdown, parameter checklist, and default concept assumptions.
- `references/solidworks_2022_com_workflow.md`: local execution and troubleshooting steps.
- `references/input_output_modes.md`: how to handle natural language, image/sketch, table, and export requests.

### 5. Validate before final response

After executing locally, check:

- files exist in the output folder,
- SOLIDWORKS did not show unresolved errors,
- model tree contains editable features when possible,
- neutral exports open or were saved without API errors,
- assumptions and missing dimensions are documented.

If the local environment blocks execution, provide the generated Python/VBA script and exact steps to run it in SOLIDWORKS.

## Response pattern

When reporting completion to the user, include:

- what was modeled,
- saved file paths,
- output formats created,
- assumptions made,
- what to open first in SOLIDWORKS,
- any follow-up dimensions needed for production-grade accuracy.

Keep safety and engineering limits clear: do not claim a concept model is structurally validated, manufacturable, or production-ready unless the user provides analysis requirements and the model has been checked accordingly.
