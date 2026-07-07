# EMSE Lab

## Installation

Choose the installation method that best fits your workflow:

### 1. Editable Install (Recommended for Development)

**Best for 90% of development work.** Changes to your code are immediately reflected without reinstalling.

**Installation:**

Clone the repository into your workspace:

```bash
git clone git@github.com:emilarthur/emse-lab.git
cd emse-lab
```

Install in editable mode from your measurement project or anywhere:

```bash
pip install -e /path/to/emse-lab
```

**What `-e` means:** Python links to your folder instead of copying code. Any changes you make to the library are immediately reflected in your scripts—no reinstall needed.

**Use it in your code:**

```python
from emse_lab.instruments.rohde_schwarz_ZNB_40 import RohdeSchwarzZNB40

vna = RohdeSchwarzZNB40(resource="TCPIP0::10.0.0.10::inst0::INSTR")
print(vna.idn())
```

**Update:** Pull the latest changes directly in the cloned folder:

```bash
cd /path/to/emse-lab
git pull
```

**Remove:** Uninstall and delete the folder:

```bash
pip uninstall emse-lab
rm -rf /path/to/emse-lab
```

---

### 2. Install via PyPI (Stable Releases)
NOT AVAILABLE YET.

**Best for stable, published versions of the library.**

**Installation:**

```bash
pip install emse-lab
```

**Update:**

```bash
pip install --upgrade emse-lab
```

**Remove:**

```bash
pip uninstall emse-lab
```

---

### 3. Install from GitHub (Latest Development)

**Best for accessing the latest code without cloning into your project.**

**Installation:**

```bash
pip install git+https://github.com/emilarthur/emse-lab.git
```

**Update:**

```bash
pip install --upgrade git+https://github.com/emilarthur/emse-lab.git
```

**Remove:**

```bash
pip uninstall emse-lab
```

---

### 4. Local Path Dependency (Self-Contained Projects)

**Best for measurement projects that include emse-lab as a tracked dependency.**

Declare `emse-lab` in your measurement project's `pyproject.toml`:

```toml
[project]
dependencies = [
    "emse-lab @ file:///path/to/emse-lab",
    "numpy",
]
```

**Installation:**

```bash
pip install .
```

**Update:** Edit the path in `pyproject.toml` if needed, then:

```bash
pip install --upgrade .
```

**Remove:**

```bash
pip uninstall emse-lab
```

Or remove the dependency line from `pyproject.toml`.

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