"""Reusable helpers for SOLIDWORKS 2022 COM automation.
These helpers are intentionally conservative: they attach/launch SOLIDWORKS,
create documents from user defaults, save files, and provide validated paths.
Geometry scripts can import these helpers and then use the SOLIDWORKS API.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

DEFAULT_WORKSPACE = Path(r"D:\codex-workspace\solidworks-gyratory-crusher")

# Common SOLIDWORKS user preference constant values. These are stable across many
# versions, but scripts should still fall back to NewPart/NewAssembly if needed.
SW_DEFAULT_TEMPLATE_PART = 1
SW_DEFAULT_TEMPLATE_ASSEMBLY = 2
SW_DEFAULT_TEMPLATE_DRAWING = 3
SW_SAVE_AS_CURRENT_VERSION = 0
SW_SAVE_AS_OPTIONS_SILENT = 1


@dataclass
class SolidWorksSession:
    sw: object
    app_source: str


def ensure_workspace(path: str | Path | None = None) -> Path:
    workspace = Path(path) if path else DEFAULT_WORKSPACE
    workspace.mkdir(parents=True, exist_ok=True)
    return workspace


def connect_solidworks(visible: bool = True) -> SolidWorksSession:
    try:
        import pythoncom  # type: ignore
        import win32com.client  # type: ignore
    except Exception as exc:  # pragma: no cover - Windows-only dependency
        raise RuntimeError("pywin32 is required. Install with: pip install pywin32") from exc

    pythoncom.CoInitialize()
    try:
        sw = win32com.client.GetActiveObject("SldWorks.Application")
        source = "attached"
    except Exception:
        sw = win32com.client.Dispatch("SldWorks.Application")
        source = "launched"
    sw.Visible = visible
    return SolidWorksSession(sw=sw, app_source=source)


def get_default_template(sw: object, doc_type: int) -> Optional[str]:
    try:
        template = sw.GetUserPreferenceStringValue(doc_type)
        return template or None
    except Exception:
        return None


def new_part(sw: object) -> object:
    template = get_default_template(sw, SW_DEFAULT_TEMPLATE_PART)
    if template:
        model = sw.NewDocument(template, 0, 0, 0)
    else:
        model = sw.NewPart()
    if not model:
        raise RuntimeError("Could not create a new SOLIDWORKS part document.")
    return model


def save_as(model: object, path: str | Path) -> None:
    target = str(Path(path))
    try:
        ok = model.Extension.SaveAs(
            target,
            SW_SAVE_AS_CURRENT_VERSION,
            SW_SAVE_AS_OPTIONS_SILENT,
            None,
            0,
            0,
        )
    except Exception:
        ok = model.SaveAs(target)
    if ok is False:
        raise RuntimeError(f"SOLIDWORKS failed to save: {target}")


def millimeters(value: float) -> float:
    """SOLIDWORKS API length units are meters."""
    return float(value) / 1000.0


def degrees(value: float) -> float:
    import math
    return math.radians(float(value))
