"""Paths and launch commands shared by the panel, monitor and tray."""
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
LOCAL = Path(os.environ['LOCALAPPDATA']) / 'SEU-WLAN'
if getattr(sys, 'frozen', False):
    DATA = LOCAL
    DATA.mkdir(parents=True, exist_ok=True)
    PANEL = [sys.executable]
    MONITOR = [sys.executable, '--monitor']
    PROFILE = LOCAL / 'SelfServiceEdge'
    CHANNEL = 'msedge'
else:
    DATA = ROOT
    pythonw = str(Path(sys.executable).with_name('pythonw.exe'))
    PANEL = [pythonw, str(ROOT / 'control.pyw')]
    MONITOR = [pythonw, str(ROOT / 'monitor.py')]
    PROFILE = LOCAL / 'SelfService'
    CHANNEL = None
