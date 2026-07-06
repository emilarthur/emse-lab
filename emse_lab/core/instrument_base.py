# emse_lab/core/instrument_base.py
from abc import ABC, abstractmethod

import pyvisa

class InstrumentBase(ABC):

    verbose: bool
    inst_name: str

    def __init__(self, resource: str, verbose: bool = False):

        self.verbose = verbose

        self.rm = pyvisa.ResourceManager()
        self.inst = self.rm.open_resource(resource)


    def close(self):
        self.reset_instrument()
        self.inst.close()
        self.rm.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()

    @abstractmethod
    def reset_instrument(self):
        pass