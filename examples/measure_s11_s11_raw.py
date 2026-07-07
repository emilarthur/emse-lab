# examples/measure_s11_s11_raw.py
#
# The LOWEST level: raw SCPI strings sent straight down with vna.write() /
# vna.query(), typed exactly as they appear in the programming manual. No
# subsystem tree, no measure() -- just the wire.
#
# Measures the two transmission parameters of a 2-port DUT:
#   S21 = forward transmission (gain / insertion loss)
#   S12 = reverse transmission (isolation)
#
# (For friendlier ways to do this, compare load_instrument.py (subsystem tree)
#  and measure_vna.py (one measure() call).)

import matplotlib.pyplot as plt

from emse_lab.instruments.rohde_schwarz_znb40 import RohdeSchwarzZNB40

# --- Sweep settings (shared by the SCPI commands and the plot) ----------
START_HZ = 1e9    # 1 GHz
STOP_HZ = 40e9    # 40 GHz
POINTS = 201

vna = RohdeSchwarzZNB40(resource="TCPIP0::10.0.0.10::inst0::INSTR", verbose=True)

# --- Known state --------------------------------------------------------
vna.write("*RST")
vna.opc_wait()
vna.write("CALCulate:PARameter:DELete:ALL")

# --- Frequency sweep (SENSe) --------------------------------------------
vna.write(f"SENSe1:FREQuency:STARt {START_HZ}")
vna.write(f"SENSe1:FREQuency:STOP {STOP_HZ}")
vna.write(f"SENSe1:SWEep:POINts {POINTS}")

# --- Define the S11 and S22 traces (CALCulate:PARameter:SDEFine) --------
vna.write("CALCulate1:PARameter:SDEFine 'Trc_S11','S11'")
vna.write("CALCulate1:PARameter:SDEFine 'Trc_S22','S22'")

# --- Show them on screen (DISPlay) --------------------------------------
vna.write("DISPlay:WINDow1:STATe ON")
vna.write("DISPlay:WINDow1:TRACe1:FEED 'Trc_S11'")
vna.write("DISPlay:WINDow1:TRACe2:FEED 'Trc_S22'")

# --- Arm single-shot, trigger one sweep, wait (INITiate) ----------------
vna.write("INITiate1:CONTinuous OFF")
vna.write("INITiate:IMMediate:ALL")
vna.opc_wait()

# --- Read each trace back (select it, then CALCulate:DATA?) -------------
# The reply is a comma-separated ASCII list; turn it into floats by hand
# to keep this example fully at the raw-SCPI level.
def read_formatted_trace(trace_name: str) -> list[float | int]:
    vna.write(f"CALCulate1:PARameter:SELect '{trace_name}'")
    reply = vna.query("CALCulate1:DATA? FDATa").strip()
    return [float(value) for value in reply.split(",")] if reply else []

s11 = read_formatted_trace("Trc_S11")
s22 = read_formatted_trace("Trc_S22")

# --- Plot both on the same graph ----------------------------------------
step_hz = (STOP_HZ - START_HZ) / (POINTS - 1)
frequency_ghz = [(START_HZ + i * step_hz) / 1e9 for i in range(POINTS)]

plt.plot(frequency_ghz, s11, label="S11")
plt.plot(frequency_ghz, s22, label="S22")
plt.title("Transmission: S11 and S22")
plt.xlabel("Frequency (GHz)")
plt.ylabel("Magnitude (dB)")
plt.grid(True)
plt.legend()
plt.show()
