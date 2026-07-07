import enum

class SParameter(enum.Enum):
    S11 = "S11"
    S12 = "S12"
    S21 = "S21"
    S22 = "S22"


CALCulate<Ch>:PARameter:SELect <TraceName>

class SELect:

    def __init__(
        self,
        channel: int,
        name: str,
    ) -> None:

        return f"CALCulate{channel}:PARameter:SELect '{name}'"

