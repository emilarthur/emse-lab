# emse_lab/instruments/rohde_schwarz_znb40/driver.py

from emse_lab.vna.vna_base import VNA, SParameter

# from instruments.rohde_schwarz_znb40.scpi.calculate.calculate import Calculate
from .scpi.common import MAX_FREQUENCY_HZ, MIN_FREQUENCY_HZ
from .scpi.configure import Configure
from .scpi.display import Display
from .scpi.enums import DataFormat
from .scpi.initiate import Initiate
from .scpi.sense import Sense

# The high-level measure() recipe hides channels from the caller, so it does
# all of its work on a single channel. (The low-level subsystem tree still
# takes an explicit channel everywhere.)
_MEASURE_CHANNEL = 1

class RohdeSchwarzZNB40(VNA):
    """Rohde & Schwarz ZNB40 vector network analyzer.

    Two ways to drive it:

    High-level (vendor-neutral, easy) -- see VNA.measure():
        vna.measure([SParameter.S11, SParameter.S21], 1e9, 40e9, 201)

    Low-level (datasheet, one call per SCPI command, Enum-guarded):
        vna.sense.frequency.start(1, 1e9)          # SENSe1:FREQuency:STARt
        vna.sense.sweep.points(1, 201)             # SENSe1:SWEep:POINts
        vna.calculate.parameter.define(1, "Trc1", SParameter.S11)

    And the raw escape hatch from SCPIInstrument is always there:
        vna.write("SENSe1:FREQ:STAR 1e9")
    """

    # Frequency range of the ZNB40 hardware (from the datasheet).
    MIN_FREQUENCY_HZ = MIN_FREQUENCY_HZ
    MAX_FREQUENCY_HZ = MAX_FREQUENCY_HZ

    def __init__(self, resource: str, verbose: bool = False) -> None:
        super().__init__(resource, verbose)

        # SCPI subsystems -- each mirrors a branch of the programming manual.
        self.sense = Sense(self)
        self.calculate = Calculate(self)
        self.display = Display(self)
        self.initiate = Initiate(self)
        self.configure = Configure(self)

        self.inst_name = self.idn().strip()

        # Start from a clean slate: remove any traces left from a prior session.
        self.calculate.parameter.delete_all()

        if verbose:
            print("VNA initialised")
            print()

    def reset_instrument(self):
        self.rst()

    # ------------------------------------------------------------------
    # VNA abstract primitives -- the easy measure() recipe, expressed in
    # datasheet-level subsystem calls.
    # ------------------------------------------------------------------

    def _configure_sweep(self, start_hz: float, stop_hz: float, points: int) -> None:
        channel = _MEASURE_CHANNEL
        self.sense.frequency.start(channel, start_hz)
        self.sense.frequency.stop(channel, stop_hz)
        self.sense.sweep.points(channel, points)
        self.initiate.continuous(channel, enabled=False)  # arm single-shot

    def _define_measurements(self, s_parameters: list[SParameter], show_on_display: bool) -> None:
        channel = _MEASURE_CHANNEL
        # One trace per S-parameter, named after it (e.g. "S11"), each in its own window.
        self.calculate.parameter.delete_all()
        for window, s_parameter in enumerate(s_parameters, start=1):
            trace_name = s_parameter.value
            self.calculate.parameter.define(channel, trace_name, s_parameter)
            if show_on_display:
                self.display.window.state(window, enabled=True)
                self.display.window.trace.feed(window, trace_number=window, name=trace_name)

    def _run_single_sweep(self) -> None:
        self.initiate.immediate.all()

    def _read_measurement(self, s_parameter: SParameter) -> list[float]:
        channel = _MEASURE_CHANNEL
        self.calculate.parameter.select(channel, s_parameter.value)
        return self.calculate.data(channel, DataFormat.FDATA)

    # ------------------------------------------------------------------
    # Convenience
    # ------------------------------------------------------------------

    def get_options(self) -> list[str]:
        # *OPT? -- installed hardware/software options
        return self.opt().strip().split(",")
