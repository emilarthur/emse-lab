# emse_lab/instruments/rohde_schwarz_znb40/scpi/display.py
#
# DISPlay subsystem: diagram windows and the traces fed into them.

from .common import is_on, on_off


class DisplayWindowTrace:
    """DISPlay:WINDow<W>:TRACe<T>"""

    def __init__(self, instrument):
        self._instrument = instrument

    def feed(self, window: int, trace_number: int, name: str) -> None:
        # DISPlay:WINDow<W>:TRACe<T>:FEED '<name>'  -- put trace <name> in slot T of window W
        self._instrument.write(f"DISPlay:WINDow{window}:TRACe{trace_number}:FEED '{name}'")


class DisplayWindow:
    """DISPlay:WINDow<W>"""

    def __init__(self, instrument):
        self._instrument = instrument
        self.trace = DisplayWindowTrace(instrument)

    def state(self, window: int, enabled: bool | None = None) -> bool | None:
        # DISPlay:WINDow<W>:STATe  ON|OFF  -- show or hide a diagram window
        if enabled is None:
            return is_on(self._instrument.query(f"DISPlay:WINDow{window}:STATe?"))
        self._instrument.write(f"DISPlay:WINDow{window}:STATe {on_off(enabled)}")
        return None


class Display:
    """DISPlay root."""

    def __init__(self, instrument):
        self.window = DisplayWindow(instrument)
