# PRPPI

**PRPPI** is a protein redesign program aimed at increasing the affinity of protein-protein interactions. The tool analyzes interaction interfaces in PDB structures and calculates distances between residues.

## Requirements

* **Python**: >= 3.11
* **Dependencies**:
    * NumPy
    * BioPython
    * Click
    * PyYAML

## Installation

You can install this package using **Poetry** or **pip**.

### Option 1: Using Poetry (Recommended)

1.  Clone the repository:
    ```bash
    git clone https://github.com/a269ch/prppi.git
    cd prppi
    ```

2.  Install dependencies and the package:
    ```bash
    poetry install
    ```

3.  Run the tool:
    ```bash
    poetry run prppi <pdb_file>
    ```

### Option 2: Direct Install via Pip (Git Link)

You can install the package directly from the repository without manually cloning it. This is the fastest way to get the tool running.

```bash
pip install git+https://github.com/a269ch/prppi.git
```

### Option 3: Local Development (Editable Install)
If you have downloaded the source code and want changes to be reflected immediately, use the editable install mode:

```bash
pip install -e .
```

## Usage
Once installed, the prppi command will be available in your environment.

```bash
prppi [OPTIONS] PDB
```
Arguments
- PDB: Path to the PDB structure file (required).

Options
- -s1, --side_1 TEXT: Chain identifiers for the first side of the interface (default: defined in settings, usually 'A').
- -s2, --side_2 TEXT: Chain identifiers for the second side of the interface (default: defined in settings, usually 'B').
- --cutoff FLOAT: Distance cutoff in Angstroms. Default: 5.0.
- --groups: Residue grouping (default: None, uses internal configuration).
- --help: Show this message and exit.

## Example

```bash
prppi 1abc.pdb --side_1 A --side_2 B --cutoff 6.0
```
After the calculation finishes, the program will prompt you to press Enter. It will then open the resulting JSON file in the nano text editor.
