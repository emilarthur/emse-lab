# emse_lab/instruments/rohde_schwarz_znb40/scpi/calculate.py
#
# CALCulate subsystem: trace definitions (PARameter) and trace data (DATA?).

from emse_lab.vna.vna_base import SParameter

from .common import parse_ascii_floats, parse_pairs
from .enums import DataFormat


class CalculateParameter:
    """CALCulate<Ch>:PARameter"""

    def __init__(self, instrument):
        self._instrument = instrument

    def define(self, channel: int, name: str, s_parameter: SParameter) -> None:
        # CALCulate<Ch>:PARameter:SDEFine '<name>','<param>'
        self._instrument.write(f"CALCulate{channel}:PARameter:SDEFine '{name}','{s_parameter.value}'")

    def select(self, channel: int, name: str) -> None:
        # CALCulate<Ch>:PARameter:SELect '<name>'  (required before reading its data)
        self._instrument.write(f"CALCulate{channel}:PARameter:SELect '{name}'")

    def delete_all(self) -> None:
        # CALCulate:PARameter:DELete:ALL  -- every trace on all channels
        self._instrument.write("CALCulate:PARameter:DELete:ALL")

    def catalog(self, channel: int) -> dict[str, str]:
        # CALCulate<Ch>:PARameter:CATalog?  ->  'Trc1,S11,Trc2,S12'
        parts = parse_pairs(self._instrument.query(f"CALCulate{channel}:PARameter:CATalog?"))
        return {parts[i]: parts[i + 1] for i in range(0, len(parts) - 1, 2)}


class Calculate:
    """CALCulate root: groups PARameter, and reads trace DATA."""

    def __init__(self, instrument):
        self._instrument = instrument
        self.parameter = CalculateParameter(instrument)

    def data(self, channel: int, data_format: DataFormat = DataFormat.FDATA) -> list[float]:
        # CALCulate<Ch>:DATA? <format>  -- the active trace's points
        raw = self._instrument.query(f"CALCulate{channel}:DATA? {data_format.value}")
        return parse_ascii_floats(raw)
