# PythonProbe

**A modular Python-based penetration testing and security assessment toolkit.**

> [!IMPORTANT]
> **Documentation Notice:** PythonProbe is actively under development. Documentation may not fully reflect the current feature set or implementation. Some features described in future documentation may not yet be implemented.

## Overview

PythonProbe is an open-source project written in Python that brings reconnaissance and security assessment capabilities together in one extensible toolkit.

The goal is to develop a comprehensive penetration testing suite with independent modules, reusable components, and a modular architecture.

## Features

**Currently implemented:**

- **Subdomain Enumeration** – Discover responding subdomains using custom wordlists.
- **Directory Enumeration** – Identify potentially accessible web directories and files.
- **TCP Port Scanning** – Discover open TCP ports and identify likely common services.

More capabilities are planned as development progresses.

## Installation

**Requirements:** Python 3.8+ and pip.

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/PythonProbe.git
cd PythonProbe
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install requests
```

Run PythonProbe:

```bash
python3 toolkit.py
```

On Windows, use `venv\Scripts\activate` and `python toolkit.py`.

## Usage

PythonProbe currently provides an interactive menu:

```text
========================================
       Python Pentester Toolkit
========================================
  1. Subdomain Enumeration
  2. Directory Enumeration
  3. Port Scan
  4. Exit
========================================
```

Select an option and follow the prompts to configure the scan.

## Documentation

Detailed project documentation will be maintained separately:

- **Architecture** – Project structure and design decisions.
- **Usage** – Feature documentation and examples.
- **Roadmap** – Planned features and development priorities.
- **Installation** – Setup instructions and troubleshooting.

## Authorized Use

PythonProbe is intended for authorized security testing, educational purposes, and legitimate security assessments.

Only use PythonProbe against systems, networks, domains, and applications that you own or have explicit permission to test.

Users are responsible for complying with applicable laws and obtaining the necessary authorization before conducting security assessments.

The developers and contributors are not responsible for unauthorized use or damages resulting from the use of this software.

## License

PythonProbe is distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---