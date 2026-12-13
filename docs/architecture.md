# Architecture

This document describes the current structure of PythonProbe and the architecture the project is working toward. The proposed structure is a design target, not a claim that every component already exists.

## Current implementation

The initial version is a single-file, menu-driven script named `toolkit.py`. It currently provides three capabilities:

- Subdomain enumeration using HTTP requests and a wordlist.
- Web directory and file enumeration using HTTP requests and a wordlist.
- Sequential TCP port scanning over a user-selected port range.

The script also contains shared helpers for loading wordlists and resolving hostnames. User input, scanning logic, and terminal output currently live in the same file.

## Design goals

As PythonProbe grows, its codebase should follow these principles:

1. **One responsibility per module.** A module should implement one related capability rather than becoming a collection of unrelated tools.
2. **Separate interface from functionality.** CLI code should parse input and display results; scanner modules should perform the underlying work.
3. **Reuse shared services.** HTTP handling, DNS resolution, TCP connections, and wordlist loading should be implemented once and reused.
4. **Return structured results.** Scanner modules should return data rather than printing directly. This will make terminal output, JSON exports, and HTML reports possible without changing scanner logic.
5. **Keep dependencies understandable.** Security modules may depend on core models and shared services, but unrelated scanners should not depend on each other.
6. **Test components independently.** Unit tests should cover individual functions; integration tests should cover complete workflows.
7. **Make authorization scope explicit.** Future scan execution should validate targets against an explicitly configured assessment scope before performing network activity.

## Proposed package structure

The following is the intended direction as the project is modularized. Files should be added when their functionality is implemented, rather than creating a large number of empty modules in advance.

```text
PythonProbe/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── pyproject.toml
├── .gitignore
│
├── docs/
│   ├── architecture.md
│   ├── installation.md
│   ├── usage.md
│   └── roadmap.md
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
│       │   ├── scope.py
│       │   └── exceptions.py
│       │
│       ├── modules/
│       │   ├── recon/
│       │   │   ├── __init__.py
│       │   │   ├── subdomains.py
│       │   │   ├── dns.py
│       │   │   └── whois.py
│       │   ├── network/
│       │   │   ├── __init__.py
│       │   │   ├── ports.py
│       │   │   ├── services.py
│       │   │   └── banners.py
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
    ├── integration/
    └── fixtures/
```

## Responsibilities

| Component | Responsibility |
|---|---|
| `cli/` | Parse commands and options, invoke application functionality, and display output. |
| `core/` | Define shared data models, result formats, exceptions, and assessment-scope rules. |
| `modules/` | Implement individual reconnaissance, network, and web assessment capabilities. |
| `services/` | Provide reusable HTTP, DNS, TCP, and wordlist functionality. |
| `reporting/` | Format and export results. |
| `tests/` | Verify individual components and complete workflows. |
| `docs/` | Explain setup, usage, architecture, and project plans. |

## Where the current functions belong

When the single-file script is split into packages, the existing functions have natural destinations:

| Current function | Intended destination |
|---|---|
| `load_wordlist()` | `services/wordlists.py` |
| `enumerate_subdomains()` | `modules/recon/subdomains.py` |
| `enumerate_directories()` | `modules/web/directories.py` |
| `resolve_target()` | `services/resolver.py` |
| `probe_port()` | `services/tcp_client.py` |
| `scan_ports()` | `modules/network/ports.py` |
| Menu and input handlers | `cli/` |

The exact boundaries may change as the implementation develops. In particular, scanner functions should gradually stop printing directly and instead return structured results for the CLI and reporting components to display.

## Result model

A shared result format will allow different modules to report findings consistently. For example, a future `Finding` model could contain:

```python
from dataclasses import dataclass, field
from typing import Any, Dict


@dataclass
class Finding:
    module: str
    target: str
    title: str
    severity: str = "info"
    evidence: Dict[str, Any] = field(default_factory=dict)
```

This is an illustrative design, not a model currently used by the single-file implementation. The final model should be based on the needs of the scanners and reporting formats.

## Scope and safety

The current script relies on the operator to enter an authorized target; it does not yet implement a centralized scope or allowlist enforcement mechanism. A future `core/scope.py` component should provide explicit target validation and be used by every module before network activity begins. Documentation about authorized use does not replace technical scope controls.

## Architectural direction

The project should evolve incrementally:

1. Move the existing functions into the proposed modules without changing their behavior unnecessarily.
2. Separate CLI input/output from scanner logic.
3. Introduce shared result models and consistent error handling.
4. Add tests around the migrated functionality.
5. Add new capabilities only after the shared interfaces are stable.

This approach keeps the project usable while its architecture improves.
