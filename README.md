# PythonProbe

**A modular Python-based penetration testing and security assessment toolkit.**

PythonProbe is an open-source project written in Python, designed to bring multiple reconnaissance and security assessment capabilities together in one extensible toolkit.

The project aims to provide a collection of independent security modules that can be used to discover, analyze, and assess network infrastructure and web applications.

The long-term goal is to develop PythonProbe into a comprehensive penetration testing suite with a modular architecture, reusable components, and extensible functionality.

> [!IMPORTANT]
> **Documentation Notice:** PythonProbe is actively under development. The documentation may not always reflect the latest feature set, implementation details, or project structure. Some features described in this README are planned and have not yet been implemented. Refer to the source code for the most current implementation.

---

## Features

### Currently implemented

- **Subdomain Enumeration**
  - Discover responding subdomains using a custom wordlist.
  - Identify candidate subdomains through HTTP requests.

- **Directory Enumeration**
  - Discover potentially accessible directories and files.
  - Use custom wordlists and file extensions.
  - Identify potentially interesting HTTP responses.

- **TCP Port Scanning**
  - Scan a specified range of TCP ports.
  - Identify open ports.
  - Display likely services associated with common port numbers.
  - Resolve hostnames to IPv4 addresses.

### Planned features

The project is under active development. Planned capabilities include:

- **Reconnaissance**
  - DNS enumeration and analysis.
  - Expanded subdomain discovery.
  - WHOIS lookups.
  - Host and asset discovery.

- **Network Assessment**
  - Expanded TCP port scanning.
  - Service identification.
  - Banner collection.
  - Network service assessment.

- **Web Assessment**
  - HTTP security header analysis.
  - TLS configuration inspection.
  - Web technology detection.
  - Expanded content discovery.

- **Reporting**
  - Structured scan results.
  - JSON report generation.
  - HTML report generation.
  - Centralized finding management.

- **Core Improvements**
  - Modular architecture.
  - Configurable scan settings.
  - Controlled concurrent scanning.
  - Centralized logging and error handling.
  - Automated testing.

---

## Installation

### Requirements

- Python 3.8 or newer recommended.
- pip package manager.
- Internet or network connectivity for remote assessments.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PythonProbe.git
```

### 2. Navigate to the project directory

```bash
cd PythonProbe
```

### 3. Create a virtual environment

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install requests
```

### 5. Run PythonProbe

```bash
python3 toolkit.py
```

On Windows:

```powershell
python toolkit.py
```

---

## Usage

PythonProbe currently provides an interactive menu.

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

### 1. Subdomain Enumeration

Provide a target domain and a wordlist containing possible subdomain names.

Example wordlist:

```text
www
mail
ftp
dev
staging
api
admin
```

Example target:

```text
example.com
```

PythonProbe constructs HTTP requests for each candidate and reports hosts that respond.

### 2. Directory Enumeration

Provide a target URL, a wordlist, and a file extension.

Example wordlist:

```text
admin
login
dashboard
backup
config
uploads
```

Example target:

```text
https://example.com
```

Example extension:

```text
.html
```

The tool checks the generated paths and reports HTTP responses other than 404.

### 3. TCP Port Scanning

Provide an IP address or hostname and the maximum port number.

Example:

```text
Target: 192.168.1.10
Maximum port: 1024
```

PythonProbe attempts TCP connections across the specified port range and reports open ports with their likely common services.

---

## Project Architecture

PythonProbe is intended to follow a modular architecture in which individual security capabilities are separated into independent modules.

The planned structure is:

```text
PythonProbe/
│
├── README.md
├── LICENSE
├── pyproject.toml
├── .gitignore
│
├── docs/
│   ├── architecture.md
│   ├── installation.md
│   └── usage.md
│
├── src/
│   └── pythonprobe/
│       ├── __init__.py
│       ├── __main__.py
│       ├── config.py
│       │
│       ├── cli/
│       │   ├── __init__.py
│       │   └── app.py
│       │
│       ├── core/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── results.py
│       │   └── scope.py
│       │
│       ├── modules/
│       │   ├── recon/
│       │   │   ├── __init__.py
│       │   │   ├── subdomains.py
│       │   │   ├── dns.py
│       │   │   └── whois.py
│       │   │
│       │   ├── network/
│       │   │   ├── __init__.py
│       │   │   ├── ports.py
│       │   │   ├── services.py
│       │   │   └── banners.py
│       │   │
│       │   └── web/
│       │       ├── __init__.py
│       │       ├── directories.py
│       │       ├── headers.py
│       │       ├── technologies.py
│       │       └── tls.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   ├── http_client.py
│       │   ├── resolver.py
│       │   ├── tcp_client.py
│       │   └── wordlists.py
│       │
│       └── reporting/
│           ├── __init__.py
│           ├── console.py
│           ├── json_report.py
│           └── html_report.py
│
└── tests/
    ├── unit/
    └── integration/
```

This represents the intended architecture as the project develops. Not all components have been implemented yet.

The intended architecture will separate: 

- **CLI:** User interaction and command execution.
- **Core:** Shared data structures, configuration, and assessment scope.
- **Modules:** Individual reconnaissance and security assessment capabilities.
- **Services:** Reusable networking and utility functionality.
- **Reporting:** Result formatting and report generation.
- **Tests:** Unit and integration testing.

This separation is intended to make PythonProbe easier to maintain, test, and expand as additional capabilities are introduced.

---

## Authorized Use

**PythonProbe is intended for authorized security testing, educational purposes, and legitimate security assessments.**

Users are responsible for ensuring that they have explicit permission to assess any systems, networks, domains, or applications they target.

By using PythonProbe, you agree to:

- Only test systems that you own or have explicit authorization to assess.
- Obtain appropriate permission before conducting security assessments.
- Respect applicable laws, regulations, and organizational security policies.
- Avoid activities that disrupt services, compromise systems, or negatively affect other users.
- Take responsibility for how you use the software and any results it produces.

The developers and contributors are not responsible for misuse of this software, unauthorized testing, damages, or consequences arising from its use.

**Important:** PythonProbe is a security assessment toolkit, not a guarantee of system security. Its results may be incomplete or inaccurate and should be independently verified.

---

## Contributing

Contributions, bug reports, feature suggestions, and improvements are welcome.

When contributing, please:

1. Fork the repository.
2. Create a branch for your changes.
3. Keep new functionality modular and consistent with the existing architecture.
4. Include appropriate tests when introducing or modifying functionality.
5. Submit a pull request describing your changes.

For substantial changes, opening an issue first is recommended so the proposed functionality can be discussed.

---

## License

PythonProbe is distributed under the **MIT License**.

You are free to use, copy, modify, merge, publish, distribute, sublicense, and sell copies of the software, subject to the conditions of the license.

See the [LICENSE](LICENSE) file for the complete license text.

---

## Disclaimer

PythonProbe is provided "AS IS", without warranty of any kind, express or implied.

The software is developed for security assessment and educational purposes. The availability of a feature does not imply authorization to use it against any particular system.

Users are solely responsible for ensuring that their activities comply with applicable laws and that they have the necessary authorization.

---