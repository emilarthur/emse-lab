# emse_lab/instruments/rohde_schwarz_znb40/scpi/enums.py
#
# The value-sets the datasheet allows for ZNB40 commands. Using these Enums
# means only valid arguments can ever be sent -- a typo won't reach the wire.

import enum


class SweepType(enum.Enum):
    """SENSe<Ch>:SWEep:TYPE"""
    LIN = "LINear"
    LOG = "LOGarithmic"
    POW = "POWer"
    CW = "CW"
    POINT = "POINt"
    SEGMENT = "SEGMent"


class DataFormat(enum.Enum):
    """CALCulate<Ch>:DATA? <format> -- which flavour of trace data to read back."""
    FDATA = "FDATa"   # formatted data (exactly what the diagram shows)
    SDATA = "SDATa"   # unformatted complex S-parameter data (real, imag pairs)
    MDATA = "MDATa"   # measured data before formatting
