# emse_lab/vna/vna_base.py

import enum
from abc import abstractmethod
from dataclasses import dataclass

from emse_lab.scpi.scpi_base import SCPIInstrument


class SParameter(enum.Enum):
    """The S-parameters of a 2-port VNA (a = stimulus port, b = response port: Sba)."""
    S11 = "S11"  # port 1 input match
    S21 = "S21"  # forward transmission (gain / insertion loss)
    S12 = "S12"  # reverse transmission (isolation)
    S22 = "S22"  # port 2 output match


@dataclass
class SweepResult:
    """One VNA sweep: the frequency axis every trace shares, plus one trace per S-parameter.

    - frequency_hz : the x-axis, in Hz
    - traces       : {SParameter: [points]} -- the measured values, in the display format
    """
    frequency_hz: list[float | int]
    traces: dict[SParameter, list[float | int]]


class VNA(SCPIInstrument):
    """Vendor-neutral, high-level VNA interface.

    The caller says *what* to measure ("give me S11 and S21 from 1 to 40 GHz");
    each concrete VNA driver decides *how* (which traces, windows, and SCPI
    commands that takes on its hardware).

    ``measure()`` is the shared recipe -- it is written once here and works on
    every VNA. A new VNA only has to fill in the four small primitives below.
    """

    def measure(
        self,
        s_parameters: list[SParameter],
        start_hz: float | int,
        stop_hz: float | int,
        points: int,
        show_on_display: bool = True,
    ) -> SweepResult:
        """Run one single-shot sweep and return the measured S-parameters.

        Example:
            result = vna.measure([SParameter.S11, SParameter.S21], 1e9, 40e9, 201)
        """
        self._configure_sweep(start_hz, stop_hz, points)
        self._define_measurements(s_parameters, show_on_display)
        self._run_single_sweep()

        traces = {s_parameter: self._read_measurement(s_parameter) for s_parameter in s_parameters}
        frequency_hz = self._frequency_axis(start_hz, stop_hz, points)
        return SweepResult(frequency_hz=frequency_hz, traces=traces)

    @staticmethod
    def _frequency_axis(start_hz: float | int, stop_hz: float | int, points: int) -> list[float | int]:
        """The frequency axis of a linear sweep, in Hz (linspace without numpy)."""
        if points < 2:
            return [start_hz] * points
        step_hz = (stop_hz - start_hz) / (points - 1)
        return [start_hz + i * step_hz for i in range(points)]

    # ------------------------------------------------------------------
    # Primitives every VNA driver must implement
    # ------------------------------------------------------------------

    @abstractmethod
    def _configure_sweep(self, start_hz: float | int, stop_hz: float | int, points: int) -> None:
        """Set the frequency range and number of points, and arm single-shot sweeps."""

    @abstractmethod
    def _define_measurements(self, s_parameters: list[SParameter], show_on_display: bool) -> None:
        """Set up the instrument to measure each requested S-parameter."""

    @abstractmethod
    def _run_single_sweep(self) -> None:
        """Trigger one sweep and block until it has finished."""

    @abstractmethod
    def _read_measurement(self, s_parameter: SParameter) -> list[float | int]:
        """Read back the points for one already-measured S-parameter."""