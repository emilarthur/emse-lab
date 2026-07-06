# emse_lab/instruments/rohde_schwarz_ZNB_40.py

import struct
from emse_lab.scpi.scpi_base import SCPIInstrument

class RohdeSchwarzZNB40(SCPIInstrument):

    def __init__(self, resource: str, verbose: bool = False) -> None:
        super().__init__(resource, verbose)
        self.inst_name = self.idn().strip()

        # Delete all traces (to initialize)
        self.write(f"CALCulate:PARameter:DELete:ALL")

        if verbose:
            print(f"VNA initialised")
            print()

    def reset_instrument(self):
        self.rst()


    def get_options(self) -> list[str]:
        options = self.opt()
        return list(options.strip("\n").split(","))


    # Set enable or disable all measurements
    def configure_channel_measurement(self, state: str):
        if state == "ON" or state == "OFF":
            self.write(f'CONFigure:CHANnel:MEASure:ALL {state}')
        else:
            raise ValueError("state must be 'ON' or 'OFF'")


    def query_binary_block(self, cmd: str) -> tuple:
        """Query and parse IEEE block binary data format (#3804...).
        
        Returns tuple of floats parsed from the binary block.
        
        Example:
            floats = vna.query_binary_block("CALC1:DATA? FDAT")
        """
        self.write(cmd)
        data = self.inst.read_raw()
        
        # Parse block header: #<digit_count><length>
        # Example: #3804 means 3 digits for length, length is 804 bytes
        if not data.startswith(b'#'):
            raise ValueError(f"Invalid block format: {data[:20]}")
        
        # Find the null terminator or start of binary data
        header_end = data.index(b'\x00') if b'\x00' in data else len(data)
        block_header = data[:header_end].decode('ascii').strip()
        
        # Parse header: #3804 -> digit_count=3, length=804
        digit_count = int(block_header[1])
        block_length = int(block_header[2:2+digit_count])
        
        # Extract binary data (after header and null terminator)
        binary_start = header_end + 1
        binary_data = data[binary_start:binary_start+block_length]
        
        # Convert bytes to 32-bit floats (big-endian)
        num_floats = block_length // 4
        floats = struct.unpack(f'>{num_floats}f', binary_data)
        return floats