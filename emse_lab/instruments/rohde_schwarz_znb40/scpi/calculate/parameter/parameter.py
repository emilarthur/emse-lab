
from .sdefine.sdefine import SDEFine

class PARameter:
    """CALCulate<Ch>:PARameter"""

    from rohde_schwarz_znb40.scpi.calculate.parameter.sdefine import SDEFine



    # def __init__(self, instrument):
    #     self._instrument = instrument

    # def select(self, channel: int, name: str) -> None:
    #     # CALCulate<Ch>:PARameter:SELect '<name>'  (required before reading its data)
    #     self._instrument.write(f"CALCulate{channel}:PARameter:SELect '{name}'")
    #
    # def delete_all(self) -> None:
    #     # CALCulate:PARameter:DELete:ALL  -- every trace on all channels
    #     self._instrument.write("CALCulate:PARameter:DELete:ALL")
    #
    # def catalog(self, channel: int) -> dict[str, str]:
    #     # CALCulate<Ch>:PARameter:CATalog?  ->  'Trc1,S11,Trc2,S12'
    #     parts = parse_pairs(self._instrument.query(f"CALCulate{channel}:PARameter:CATalog?"))
    #     return {parts[i]: parts[i + 1] for i in range(0, len(parts) - 1, 2)}