# examples/measure_vna.py
#
# The same measurement as load_instrument.py, but using the high-level VNA
# layer. One measure() call sets up the sweep, creates the traces, shows them
# on screen, triggers a single sweep, and reads everything back.

import matplotlib.pyplot as plt

from emse_lab.instruments.rohde_schwarz_znb40 import RohdeSchwarzZNB40, SParameter

# --- Connect, measure, disconnect (the context manager resets on exit) --
with RohdeSchwarzZNB40("TCPIP0::10.0.0.10::inst0::INSTR", verbose=True) as vna:
    result = vna.measure(
        s_parameters=[SParameter.S11, SParameter.S22],
        start_hz=1e9,
        stop_hz=40e9,
        points=201,
    )

# --- Plot every measured S-parameter on the same graph ------------------
# result.frequency_hz is the shared x-axis -- no manual axis to build.
frequency_ghz = [f / 1e9 for f in result.frequency_hz]

for s_parameter, values in result.traces.items():
    plt.plot(frequency_ghz, values, label=s_parameter.name)

plt.title("VNA traces")
plt.xlabel("Frequency (GHz)")
plt.ylabel("Magnitude (dB)")
plt.grid(True)
plt.legend()
plt.show()
