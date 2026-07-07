# emse_lab/instruments/rohde_schwarz_znb40/scpi/configure.py
#
# CONFigure subsystem: channel management.

from .common import on_off, parse_pairs


class ConfigureChannel:
    """CONFigure:CHANnel"""

    def __init__(self, instrument):
        self._instrument = instrument

    def catalog(self) -> dict[int, str]:
        # CONFigure:CHANnel:CATalog?  ->  '1,Ch1,2,Ch2'
        parts = parse_pairs(self._instrument.query("CONFigure:CHANnel:CATalog?"))
        return {int(parts[i]): parts[i + 1] for i in range(0, len(parts) - 1, 2)}

    def measure_all(self, enabled: bool) -> None:
        # CONFigure:CHANnel:MEASure:ALL  ON|OFF
        self._instrument.write(f"CONFigure:CHANnel:MEASure:ALL {on_off(enabled)}")


class Configure:
    """CONFigure root."""

    def __init__(self, instrument):
        self.channel = ConfigureChannel(instrument)
