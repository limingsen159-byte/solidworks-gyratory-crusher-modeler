# SOLIDWORKS 2022 COM workflow

## First-time local setup

Run these commands in the Codex project terminal on the user's Windows computer:

```powershell
python --version
pip install pywin32
python scripts/test_solidworks_connection.py
```

If connection fails:

1. Open SOLIDWORKS 2022 manually.
2. Start a blank part once so SOLIDWORKS finishes first-run setup.
3. Close blocking dialogs such as license prompts, add-in prompts, recovery prompts, and template prompts.
4. Rerun `test_solidworks_connection.py`.

## Preferred control route

Use Python COM automation:

```python
import win32com.client
sw = win32com.client.Dispatch("SldWorks.Application")
sw.Visible = True
```

Then create parts using SOLIDWORKS API calls such as sketches, revolve, extrude, cuts, patterns, fillets, and saves.

## Fallback route

If Python COM calls fail because of API signature differences, generate a VBA macro that uses the same sketch/profile logic. The user can run the macro in SOLIDWORKS through:

Tools > Macro > Run

Use the fallback especially when feature calls such as `FeatureRevolve2` or `FeatureExtrusion2` reject arguments.

## File saving

Default workspace:

`D:\codex-workspace\solidworks-gyratory-crusher`

Default outputs:

- `.SLDPRT` for single parts,
- `.SLDASM` for assemblies,
- `.STEP` for exchange,
- `.STL` only when mesh output is requested,
- `.SLDDRW` and `.PDF` when the user requests drawings.

## Practical notes

- Keep SOLIDWORKS visible while debugging.
- Save often after major feature groups.
- Put each major crusher component in its own file.
- Log assumptions to a JSON or Markdown file in the output folder.
- Do not overwrite existing production files unless the user explicitly approves.
