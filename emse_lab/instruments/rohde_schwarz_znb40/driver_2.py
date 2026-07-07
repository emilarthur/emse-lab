# emse_lab/instruments/rohde_schwarz_znb40/driver.py
import scpi
from emse_lab.vna.vna_base import VNA, SParameter

# from instruments.rohde_schwarz_znb40.scpi.calculate.calculate import Calculate
# from .scpi.common import MAX_FREQUENCY_HZ, MIN_FREQUENCY_HZ
# from .scpi.configure import Configure
# from .scpi.display import Display
# from .scpi.enums import DataFormat
# from .scpi.initiate import Initiate
# from .scpi.sense import Sense
# #

from scpi.scpi import SCPI

vna.write(SCPI.CALCulate.PARameter.SDEFine(1, TraceName.Trc1, SParameter.S11).get())

# _MEASURE_CHANNEL = 1
#
# class RohdeSchwarzZNB40(VNA):
#
#
#     def __init__(self, resource: str, verbose: bool = False) -> None:
#         super().__init__(resource, verbose)
#
#         self.inst_name = self.idn().strip()
#
#         # Start from a clean slate: remove any traces left from a prior session.
#         self.calculate.parameter.delete_all()
#
#         if verbose:
#             print("VNA initialised")
#             print()
#
#     def reset_instrument(self):
#         self.rst()
#
#
#     def _configure_sweep(self, start_hz: float, stop_hz: float, points: int) -> None:
#         cmd = .scpi.calculate.calculate.CALCulate.PARameter.SDEFine
#     def _define_measurements(self, s_parameters: list[SParameter], show_on_display: bool) -> None:
#         pass
#
#
#     def _run_single_sweep(self) -> None:
#         pass
#
#
#     def _read_measurement(self, s_parameter: SParameter) -> list[float]:
#         pass