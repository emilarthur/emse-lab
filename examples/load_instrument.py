# examples/load_instrument.py
#
# The LOW-LEVEL example: drive the ZNB40 one SCPI command at a time, grouped
# by subsystem exactly like the programming manual (vna.sense.frequency.start
# == "SENSe1:FREQuency:STARt"). Use this altitude when you need datasheet-level
# control. For the easy one-liner, see measure_vna.py.

import matplotlib.pyplot as plt

from emse_lab.instruments.rohde_schwarz_znb40 import RohdeSchwarzZNB40, SParameter
from emse_lab.instruments.rohde_schwarz_znb40.scpi.enums import DataFormat

# --- Sweep settings (shared by both channels and the plot) --------------
START_HZ = 1e9    # 1 GHz
STOP_HZ = 40e9    # 40 GHz
POINTS = 201

# --- Connect to the VNA -------------------------------------------------
vna = RohdeSchwarzZNB40(resource="TCPIP0::10.0.0.10::inst0::INSTR", verbose=True)

# Start from a known state.
vna.rst()
vna.calculate.parameter.delete_all()

# --- Set the frequency sweep (SENSe subsystem) --------------------------
for channel in (1, 2):
    vna.sense.frequency.start(channel, START_HZ)   # SENSe<Ch>:FREQuency:STARt
    vna.sense.frequency.stop(channel, STOP_HZ)     # SENSe<Ch>:FREQuency:STOP
    vna.sense.sweep.points(channel, POINTS)        # SENSe<Ch>:SWEep:POINts

# --- Define the traces (CALCulate subsystem) ----------------------------
vna.calculate.parameter.define(1, "Trc1", SParameter.S11)  # input match
vna.calculate.parameter.define(2, "Trc2", SParameter.S22)  # output match

# --- Show a window per trace and feed each in (DISPlay subsystem) -------
vna.display.window.state(1, enabled=True)
vna.display.window.state(2, enabled=True)
vna.display.window.trace.feed(1, trace_number=1, name="Trc1")
vna.display.window.trace.feed(2, trace_number=2, name="Trc2")

# --- Arm single-shot sweeps (INITiate subsystem) ------------------------
vna.initiate.continuous(1, enabled=False)
vna.initiate.continuous(2, enabled=False)

print(vna.configure.channel.catalog())

# --- Trigger one sweep on all channels and wait for it to finish --------
vna.initiate.immediate.all()

# --- Read each trace back (CALCulate:DATA?) -----------------------------
# Select the trace first, then read its formatted data.
vna.calculate.parameter.select(1, "Trc1")
trc1 = vna.calculate.data(1, DataFormat.FDATA)
vna.calculate.parameter.select(2, "Trc2")
trc2 = vna.calculate.data(2, DataFormat.FDATA)

# --- Plot both traces on the same graph ---------------------------------
# Build the shared frequency axis (linear ramp in GHz), no numpy needed.
step_hz = (STOP_HZ - START_HZ) / (POINTS - 1)
frequency_ghz = [(START_HZ + i * step_hz) / 1e9 for i in range(POINTS)]

plt.plot(frequency_ghz, trc1, label="Trc1 (S11)")
plt.plot(frequency_ghz, trc2, label="Trc2 (S22)")
plt.title("VNA traces")
plt.xlabel("Frequency (GHz)")
plt.ylabel("Magnitude (dB)")
plt.grid(True)
plt.legend()
plt.show()
