# emse_lab/scpi/scpi_base.py

import time

from emse_lab.core.instrument_base import InstrumentBase

class SCPIInstrument(InstrumentBase):
    """SCPI Instrument"""

    # IO
    # TODO: This may live in another class

    def write(self, cmd: str):
        self.inst.write(cmd)

    def read(self) -> str:
        data = self.inst.read()
        return data

    def query(self, cmd: str) -> str:
        return self.inst.query(cmd)

    # Standard SCPI commands (star commands)

    def cls(self) -> None:
        self.write("*CLS")
        self.opc_wait()

    def idn(self) -> str:
        idn = self.inst.query("*IDN?")

        if self.verbose:
            print("Instrument ID: %s" % idn)

        return idn

        return self.query("*IDN?")

    def opc(self) -> str:
        return self.query("*OPC?")

    def rst(self) -> None:

        if self.verbose:
            print(f"Resetting {self.inst_name}")

        self.write("*RST")
        self.opc_wait()



    def opt(self) -> str:
        return self.query("*OPT?")

    def opc_wait(self, timeout_s: float = 10.0):
        t0 = time.time()

        while True:
            try:
                if self.opc().strip() == "1":
                    return
            except Exception:
                pass

            if time.time() - t0 > timeout_s:
                raise TimeoutError("OPC wait timeout")

            time.sleep(0.05)