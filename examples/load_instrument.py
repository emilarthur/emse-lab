# examples/load_instrument.py
import time
from emse_lab.instruments.rohde_schwarz_ZNB_40 import RohdeSchwarzZNB40

vna = RohdeSchwarzZNB40(resource="TCPIP0::10.0.0.10::inst0::INSTR", verbose=True)

# try:
vna.RST()

vna.write("CALC:PAR:DEL:ALL")

vna.write("CALC1:PAR:SDEF 'Trc1','S11'")
vna.write("DISP:WIND1:STAT ON")
vna.write("DISP:WIND1:TRAC1:FEED 'Trc1'")

vna.write("SENS1:SWE:POIN 200")

vna.write("INIT1:CONT OFF")
vna.write("INIT1:IMM")
vna.query("*OPC?")

vna.write("CALC1:PAR:SEL 'Trc1'")
data = vna.query("CALC1:DATA? FDAT")

print(data)



import numpy as np
import matplotlib.pyplot as plt

# Read SDATA from the VNA
# data = vna.query("CALC1:DATA? SDAT")

# Convert comma-separated string to float array
data = np.array(data.split(','), dtype=float)

# Convert interleaved Re,Im,Re,Im,... to complex numbers

# Get frequency axis
# freq = np.array(
#     vna.query("SENS1:FREQ:DATA?").split(','),
#     dtype=float
# )

# Plot |S11| in dB
plt.figure()
plt.plot( data)
plt.xlabel('Frequency (GHz)')
plt.ylabel('|S11| (dB)')
plt.title('S11 Magnitude')
plt.grid(True)

plt.show()