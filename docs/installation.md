# Installation

This guide covers the current single-file version of PythonProbe. Installation instructions will be updated when the project is packaged and provides an installed `pythonprobe` command.

## Requirements

- Python 3.8 or newer.
- `pip`.
- Network access to the systems you are authorized to assess.

## 1. Get the source code

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/PythonProbe.git
cd PythonProbe
```

Replace `YOUR_USERNAME` with the GitHub account or organization that hosts the repository.

Alternatively, download the repository source and open a terminal in the project directory.

## 2. Create a virtual environment

A virtual environment keeps PythonProbe's dependencies separate from other Python projects.

### Linux and macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation because of the current execution policy, use an appropriate environment-management method for your system rather than changing system-wide security settings unnecessarily.

### Windows Command Prompt

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

## 3. Install dependencies

The current implementation uses the `requests` library for HTTP requests. Install it with:

```bash
python -m pip install requests
```

## 4. Run PythonProbe

The current version is a single script at the repository root:

### Linux and macOS

```bash
python3 toolkit.py
```

### Windows

```powershell
py toolkit.py
```

The interactive menu will appear in the terminal.

## 5. Verify the installation

If the menu appears, PythonProbe has started successfully. Select an option to use one of the currently implemented functions. Use a small wordlist and a lab system or another target that you are explicitly authorized to assess.

## Troubleshooting

### `ModuleNotFoundError: No module named 'requests'`

Confirm that the virtual environment is active, then run:

```bash
python -m pip install requests
```

### The script cannot find a wordlist

Check that the path entered at the prompt is correct. Relative paths are resolved from the directory in which the script is run. You can use an absolute path to avoid ambiguity.

### A hostname cannot be resolved

Check the spelling of the hostname and the DNS configuration of the machine running PythonProbe. A failed lookup does not establish that a target is offline.

### HTTP requests fail or time out

Check the target URL, network connectivity, DNS resolution, firewall rules, and whether the service is listening. The current implementation uses short request timeouts, so slow services may not respond within the configured period.

## Future packaging

The intended architecture uses a `src/pythonprobe/` package and a `pyproject.toml` file. Once that packaging work is implemented, installation will likely use an editable install during development:

```bash
python -m pip install -e .
```

That command is not applicable until the project has a working `pyproject.toml` and package entry point. The current supported launch method is `python toolkit.py`.
