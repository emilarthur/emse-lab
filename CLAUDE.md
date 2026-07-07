# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

`emse-lab` is a Python library for controlling lab measurement instruments (e.g. Vector Network Analyzers) over VISA using SCPI commands. It wraps `pyvisa` to provide typed, class-based instrument drivers.

## Setup & Commands

- For now we are working inside the package. In future this will be installed via `pip install git+ssh://github.com/emse-lab/emse-lab.git` or PyPI `pip install emse-lab`. Int those cases we will install for development (editable): `pip install -e .`
- There is currently **no test suite** (the `tests/` directory is empty), **no linter config**, and **no build/CI tooling** beyond `setuptools`. Do not assume `pytest`/`ruff`/etc. are wired up — if adding tests, `pytest` is the natural choice but must be added as a dependency first.
- Examples are run directly as scripts: `python examples/load_instrument.py`. Running examples requires a live instrument reachable at the hardcoded VISA resource address (e.g. `TCPIP0::10.0.0.10::inst0::INSTR`), plus a VISA backend installed on the machine.
- When i implement drivers, i want to use Enum's to protect and use values that exits in the datasheet. 
- I need the project to be written in a coding style that is easy to read and understand as we are RF Engineers, not Software Engineers. I want to be able to read the code and understand what it does without having to be a software engineer. I want the code to be self-documenting and easy to follow.
- I want to use as few dependencies, instead use standard libraries and pyvisa. I want to avoid using external libraries unless absolutely necessary. I want to keep the codebase as simple and lightweight as possible.

## Architecture

Instruments follow an inheritance chain, each layer in its own subpackage. A concrete driver has three layers below it always, plus an optional vendor-neutral *category* layer (e.g. VNA) when one exists for that instrument type:

1. **`emse_lab/core/instrument_base.py` — `InstrumentBase(ABC)`**
   Owns the connection lifecycle: creates the `pyvisa.ResourceManager`, opens the resource in `__init__`, and exposes `close()`. It is a context manager (`__enter__`/`__exit__` call `close()`). `close()` calls the abstract `reset_instrument()` before closing the VISA handle, so **every concrete instrument must implement `reset_instrument()`**. The raw pyvisa handle is `self.inst`.

2. **`emse_lab/scpi/scpi_base.py` — `SCPIInstrument(InstrumentBase)`**
   Adds the SCPI transport (`write`/`read`/`query`) and standard star-commands (`*IDN?` → `idn()`, `*RST` → `rst()`, `*CLS` → `cls()`, `*OPC?` → `opc()`, `*OPT?` → `opt()`). `opc_wait()` polls `*OPC?` until the instrument reports completion, and is the mechanism used to synchronize after long operations — call it after any command that isn't instantaneous.

3. **`emse_lab/vna/vna_base.py` — `VNA(SCPIInstrument, ABC)`** *(optional category layer)*
   The vendor-neutral, high-level interface for VNAs. The caller says *what* to measure; the concrete driver decides *how*. `measure(s_parameters, start_hz, stop_hz, points)` is a shared recipe written **once** here and returns a `SweepResult` (a dataclass carrying `frequency_hz` + `traces: {SParameter: [points]}`). It works on any VNA because it is expressed in terms of four abstract primitives every VNA driver fills in: `_configure_sweep`, `_define_measurements`, `_run_single_sweep`, `_read_measurement`. Portable RF concepts (`SParameter`) live here, not in a vendor driver. This is the layer to use for fast, vendor-independent scripting; drop to the concrete driver's methods when you need low-level, datasheet-specific control.

4. **`emse_lab/instruments/<vendor_model>/` — concrete driver package** (e.g. `rohde_schwarz_znb40/`)
   A package, not a single file, so the low-level SCPI surface can be split by subsystem:
   - `driver.py` — the `RohdeSchwarzZNB40(VNA)` class. Its `__init__` wires up the subsystem objects, and it implements the `VNA` abstract primitives (`_configure_sweep`, etc.) in terms of them. Also implements `reset_instrument()`.
   - `scpi/` — one module per SCPI subsystem (`sense.py`, `calculate.py`, `display.py`, `initiate.py`, `configure.py`), plus `enums.py` (datasheet value-sets) and `common.py` (shared parse helpers + hardware limits).

   **The low-level API is a deep object tree that mirrors the programming manual** — each SCPI node is a plain hand-written class holding a reference to the transport (the instrument), and the tree threads that reference down. So `vna.sense.frequency.start(1, 1e9)` maps 1:1 to `SENSe1:FREQuency:STARt`. This backend is deliberately mechanical, not "pretty" — datasheet fidelity is the goal there; the *readable* layer is `VNA.measure()`. Enums (`SweepType`, `DataFormat`) mean only valid arguments can be sent. Settable commands are **set/query dual-mode**: pass a value to set, omit it to read back (mirrors SCPI `CMD` vs `CMD?`). `verbose=True` (constructor kwarg, threaded through all layers) prints diagnostics.

There are **three altitudes** to drive an instrument, cleanest first:
- `vna.measure([SParameter.S11], 1e9, 40e9, 201)` — high-level, vendor-neutral, easy.
- `vna.sense.frequency.start(1, 1e9)` — low-level, datasheet-faithful, Enum-guarded.
- `vna.write("SENSe1:FREQ:STAR 1e9")` — raw SCPI escape hatch (from `SCPIInstrument`).

The two examples show the ends of that range: `examples/measure_vna.py` uses `VNA.measure()` (one call); `examples/load_instrument.py` drives the datasheet-level subsystem tree command by command.

### Conventions when adding an instrument

- Subclass the category layer if one exists for the instrument type (e.g. `VNA` for a network analyzer); otherwise subclass `SCPIInstrument`. Only subclass `InstrumentBase` directly if the instrument isn't SCPI-based.
- Organise the low-level SCPI as a subsystem object tree under `<vendor_model>/scpi/` (see `rohde_schwarz_znb40/`): one class per manual node, method names = the SCPI mnemonic, Enums for value-sets, set/query dual-mode methods. Each node takes the `instrument` in its `__init__` (to reach `write`/`query`/`opc_wait`) and passes it to its children. Then implement the category layer's abstract primitives (e.g. `_configure_sweep`) in `driver.py` using that tree.
- **No plotting/visualization in the library.** Drivers and `emse_lab/` do instrument I/O and return plain data (`list[float]`, `SweepResult`); the caller decides how to visualize. All plotting lives in `examples/`. `matplotlib` is deliberately **not** a dependency — `pyvisa` is the only runtime dependency.

[//]: # (- Implement `reset_instrument&#40;&#41;` — it is called automatically on `close&#40;&#41;`/context-manager exit.)
[//]: # (- Wrap raw SCPI strings in named methods rather than exposing them to callers; validate arguments and raise `ValueError` for out-of-range inputs &#40;see `set_sweep_points`&#41;.)
[//]: # (- Constructor signature is `&#40;resource: str, verbose: bool = False&#41;`; call `super&#40;&#41;.__init__&#40;resource, verbose&#41;` first.)
[//]: # (- Reference the instrument's programming manual in comments with page/version &#40;e.g. `# p. 1475 in v73`&#41;, matching existing style.)