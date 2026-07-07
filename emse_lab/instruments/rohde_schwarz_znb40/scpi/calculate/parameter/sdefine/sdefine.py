import enum

class SParameter(enum.Enum):
    S11 = "S11"
    S12 = "S12"
    S21 = "S21"
    S22 = "S22"

class TraceName(enum.Enum):
    Trc1 = "Trc1"
    Trc2 = "Trc2"

class SDEFine:
    def __init__(self, channel:int, name:TraceName, s_parameter:SParameter) -> None:
        self.channel=channel; self.name=name; self.s_parameter=s_parameter

    def get(self) -> str:
        return f"CALCulate{self.channel}:PARameter:SDEFine '{self.name.value}','{self.s_parameter.value}'"

    def __str__(self): return self.get()