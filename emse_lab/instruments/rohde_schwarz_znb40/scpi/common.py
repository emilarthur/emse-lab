# emse_lab/instruments/rohde_schwarz_znb40/scpi/common.py
#
# Shared helpers for the ZNB40 SCPI subsystems.
#
# NOTE: This is the low-level backend. It mirrors the programming manual
# command-for-command and is NOT meant to read like prose -- the friendly,
# readable layer is VNA.measure(). Here we optimise for datasheet fidelity.

# Frequency range of the ZNB40 hardware (from the datasheet).
MIN_FREQUENCY_HZ = 100e3   # 100 kHz
MAX_FREQUENCY_HZ = 40e9    # 40 GHz


def check_frequency(frequency_hz: float) -> None:
    """Reject frequencies the ZNB40 hardware cannot reach."""
    if not (MIN_FREQUENCY_HZ <= frequency_hz <= MAX_FREQUENCY_HZ):
        raise ValueError(
            f"frequency {frequency_hz} Hz is outside the ZNB40 range "
            f"({MIN_FREQUENCY_HZ} Hz to {MAX_FREQUENCY_HZ} Hz)"
        )


def on_off(enabled: bool) -> str:
    return "ON" if enabled else "OFF"


def is_on(reply: str) -> bool:
    """Interpret a SCPI on/off query reply ('1'/'ON' vs '0'/'OFF')."""
    return reply.strip().upper() in ("1", "ON")


def parse_ascii_floats(raw: str) -> list[float]:
    """Turn a comma-separated ASCII reply into floats."""
    raw = raw.strip()
    if not raw:
        return []
    return [float(v) for v in raw.split(",")]


def parse_pairs(raw: str) -> list[str]:
    """Split a SCPI catalog reply (comma-separated), stripping quotes/whitespace."""
    raw = raw.strip().strip("'\"")
    return [part for part in raw.split(",") if part != ""]
