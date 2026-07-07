# emse_lab/instruments/rohde_schwarz_znb40/scpi/sense.py
#
# SENSe subsystem. Each node mirrors a branch of the manual; each method maps
# to one command. Methods that carry a value both SET (value given) and QUERY
# (value omitted) -- exactly like the SCPI command / command? pair.

from .common import check_frequency
from .enums import SweepType


class SenseFrequency:
    """SENSe<Ch>:FREQuency"""

    def __init__(self, instrument):
        self._instrument = instrument

    def start(self, channel: int, frequency_hz: float | None = None) -> float | None:
        # SENSe<Ch>:FREQuency:STARt <freq>
        if frequency_hz is None:
            return float(self._instrument.query(f"SENSe{channel}:FREQuency:STARt?"))
        check_frequency(frequency_hz)
        self._instrument.write(f"SENSe{channel}:FREQuency:STARt {frequency_hz}")
        return None

    def stop(self, channel: int, frequency_hz: float | None = None) -> float | None:
        # SENSe<Ch>:FREQuency:STOP <freq>
        if frequency_hz is None:
            return float(self._instrument.query(f"SENSe{channel}:FREQuency:STOP?"))
        check_frequency(frequency_hz)
        self._instrument.write(f"SENSe{channel}:FREQuency:STOP {frequency_hz}")
        return None

    def center(self, channel: int, frequency_hz: float | None = None) -> float | None:
        # SENSe<Ch>:FREQuency:CENTer <freq>
        if frequency_hz is None:
            return float(self._instrument.query(f"SENSe{channel}:FREQuency:CENTer?"))
        check_frequency(frequency_hz)
        self._instrument.write(f"SENSe{channel}:FREQuency:CENTer {frequency_hz}")
        return None

    def span(self, channel: int, span_hz: float | None = None) -> float | None:
        # SENSe<Ch>:FREQuency:SPAN <freq>
        if span_hz is None:
            return float(self._instrument.query(f"SENSe{channel}:FREQuency:SPAN?"))
        self._instrument.write(f"SENSe{channel}:FREQuency:SPAN {span_hz}")
        return None


class SenseSweep:
    """SENSe<Ch>:SWEep"""

    def __init__(self, instrument):
        self._instrument = instrument

    def points(self, channel: int, points: int | None = None) -> int | None:
        # SENSe<Ch>:SWEep:POINts <points>          p. 1475 in v73
        if points is None:
            return int(float(self._instrument.query(f"SENSe{channel}:SWEep:POINts?")))
        if points < 0 or points > 100001:
            raise ValueError("points must be between 0 and 100001")
        self._instrument.write(f"SENSe{channel}:SWEep:POINts {points}")
        return None

    def type(self, channel: int, sweep_type: SweepType | None = None) -> str | None:
        # SENSe<Ch>:SWEep:TYPE  LIN|LOG|POW|CW|POIN|SEGM
        if sweep_type is None:
            return self._instrument.query(f"SENSe{channel}:SWEep:TYPE?").strip()
        self._instrument.write(f"SENSe{channel}:SWEep:TYPE {sweep_type.value}")
        return None

    def count(self, channel: int, count: int | None = None) -> int | None:
        # SENSe<Ch>:SWEep:COUNt <n>  -- number of sweeps (e.g. for averaging)
        if count is None:
            return int(float(self._instrument.query(f"SENSe{channel}:SWEep:COUNt?")))
        self._instrument.write(f"SENSe{channel}:SWEep:COUNt {count}")
        return None


class Sense:
    """SENSe root: groups the frequency and sweep branches."""

    def __init__(self, instrument):
        self.frequency = SenseFrequency(instrument)
        self.sweep = SenseSweep(instrument)
