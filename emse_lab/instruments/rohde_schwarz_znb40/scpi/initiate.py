# emse_lab/instruments/rohde_schwarz_znb40/scpi/initiate.py
#
# INITiate subsystem: triggering / arming sweeps.

from .common import is_on, on_off


class InitiateImmediate:
    """INITiate:IMMediate"""

    def __init__(self, instrument):
        self._instrument = instrument

    def all(self) -> None:
        # INITiate:IMMediate:ALL  -- trigger one sweep on all channels, then wait
        self._instrument.write("INITiate:IMMediate:ALL")
        self._instrument.opc_wait()


class Initiate:
    """INITiate root."""

    def __init__(self, instrument):
        self._instrument = instrument
        self.immediate = InitiateImmediate(instrument)

    def continuous(self, channel: int, enabled: bool | None = None) -> bool | None:
        # INITiate<Ch>:CONTinuous  ON|OFF  -- OFF arms single-shot sweeps
        if enabled is None:
            return is_on(self._instrument.query(f"INITiate{channel}:CONTinuous?"))
        self._instrument.write(f"INITiate{channel}:CONTinuous {on_off(enabled)}")
        return None
