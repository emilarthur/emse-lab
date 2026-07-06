# EMSE Lab

## Installation

### 1. Editable Install (Recommended for Development)

**Best for 90% of development work.** Changes to your code are immediately reflected without reinstalling.

**Step 1 — Clone the repository**

```bash
git clone git@github.com:emilarthur/emse-lab.git
cd emse-lab
```

**Step 2 — Install in editable mode**

From your measurement project directory:

```bash
pip install -e ../emse-lab
```

Or from anywhere:

```bash
pip install -e ~/git/emse-lab
```

**What `-e` means:** Python links to your folder instead of copying code. Any changes you make are immediately reflected in your scripts—no reinstall needed.

**Step 3 — Use it in your code**

```python
from emse_lab.instruments.vna import RSZVA24

vna = RSZVA24(backend)
print(vna.identify())
```

### 2. Normal Install (for Stable Versions)

Once your library is stable and published:

```bash
pip install emse-lab
```

Or install directly from GitHub:

```bash
pip install git+https://github.com/yourname/emse-lab.git
```

### 3. Local Path Dependency (Self-Contained Projects)

Declare `emse-lab` in your measurement project's `pyproject.toml`:

```toml
[project]
dependencies = [
    "emse-lab @ file:///home/yourname/git/emse-lab",
    "numpy",
]
```

Then install:

```bash
pip install .
```

## Quick Start

Initialize an instrument by importing the desired instrument class and creating an instance:

```python
from emse_lab.instruments.rohde_schwarz_ZNB_40 import RohdeSchwarzZNB40

vna = RohdeSchwarzZNB40(
    resource="TCPIP0::10.0.0.10::inst0::INSTR",
    verbose=True # defaults to False
)

print(vna.idn())
```

The example above initializes a Rohde & Schwarz ZNB40 Vector Network Analyzer (VNA) at IP address `10.0.0.10` and prints its identification string.