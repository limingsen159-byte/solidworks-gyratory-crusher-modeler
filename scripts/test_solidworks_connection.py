"""Test whether Python/Codex can control SOLIDWORKS through COM on Windows.
Run on the user's Windows machine, not inside a Linux sandbox:
    python test_solidworks_connection.py
"""
from __future__ import annotations

import sys


def main() -> int:
    try:
        import pythoncom  # type: ignore
        import win32com.client  # type: ignore
    except Exception as exc:
        print("ERROR: pywin32 is not available. Install with: pip install pywin32")
        print(f"Details: {exc}")
        return 2

    try:
        pythoncom.CoInitialize()
        try:
            sw = win32com.client.GetActiveObject("SldWorks.Application")
            source = "attached to running SOLIDWORKS"
        except Exception:
            sw = win32com.client.Dispatch("SldWorks.Application")
            source = "launched SOLIDWORKS"
        sw.Visible = True
        revision = getattr(sw, "RevisionNumber", lambda: "unknown")()
        print(f"OK: {source}")
        print(f"SOLIDWORKS revision: {revision}")
        return 0
    except Exception as exc:
        print("ERROR: Could not connect to SOLIDWORKS COM API.")
        print("Try opening SOLIDWORKS manually once, then rerun this script.")
        print(f"Details: {exc}")
        return 1
    finally:
        try:
            pythoncom.CoUninitialize()
        except Exception:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
