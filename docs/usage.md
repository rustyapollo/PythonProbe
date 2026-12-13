# Usage

This guide describes the functionality available in the current menu-driven version of PythonProbe. The examples explain the expected input format; only run scans against systems you own or are explicitly authorized to assess.

## Start the application

From the repository root, run:

```bash
python toolkit.py
```

On some Linux and macOS systems, use `python3 toolkit.py` instead.

The application displays this menu:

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

Enter the number of the operation you want to run.

## 1. Subdomain enumeration

Choose `1`, then provide:

1. A domain name, without `http://`, `https://`, or a path.
2. A path to a wordlist containing candidate subdomain labels, one per line.

Example wordlist:

```text
www
mail
dev
staging
api
```

For each entry, the current implementation constructs an HTTP URL in the form `http://<candidate>.<domain>` and sends a request. A responding HTTP endpoint is reported as a candidate.

### Important limitations

- The current implementation tests HTTP, not HTTPS, for subdomain candidates.
- It treats a completed HTTP request as evidence that the host responded; it does not verify that the response belongs to the intended application.
- Wildcard DNS, redirects, proxies, and shared hosting can produce misleading results.
- A failed request does not prove that a subdomain does not exist.

## 2. Directory and file enumeration

Choose `2`, then provide:

1. A target URL beginning with `http://` or `https://`.
2. A path to a wordlist containing path names, one per line.
3. A file extension, or press Enter to use `.html`.

Example wordlist:

```text
admin
login
dashboard
backup
uploads
```

For each entry, the current implementation requests a path in the form:

```text
<TARGET_URL>/<wordlist-entry><extension>
```

Responses with a status code other than `404` are reported as potentially interesting paths.

### Important limitations

- A response other than `404` does not prove that a real file or directory exists. Some servers return custom error pages or the same response for every path.
- Redirects and authentication pages can affect results.
- The current implementation appends the selected extension to every wordlist entry. For example, an entry of `admin` and an extension of `.html` produces `admin.html`.
- The current implementation does not provide separate directory and file modes.

## 3. TCP port scanning

Choose `3`, then provide:

1. An IP address or hostname.
2. The maximum TCP port to scan, from `1` to `65535`. Press Enter to use the default maximum of `1024`.

The scanner attempts TCP connections to ports beginning at `1` and ending at the selected maximum. Ports that accept a connection are reported as open.

The output includes a likely service label for a small set of common ports, such as SSH on port `22` and HTTPS on port `443`.

### Important limitations

- The scan is sequential and may take time, especially across large port ranges.
- A port number's common service label is only a guess; the service has not been independently identified.
- The current scanner checks TCP connections only. It does not perform UDP scanning.
- Network filtering, firewalls, rate limiting, and temporary connection failures can affect results.

## Wordlists

A wordlist is a plain-text file with one candidate per line. Blank lines are ignored. You can use your own wordlists and keep local wordlists in a directory such as `wordlists/`.

Avoid committing large third-party wordlists unless their licenses permit redistribution. Keep a record of the source and license for any wordlist you distribute.

## Exiting

Choose `4` to exit. The application also handles common terminal interruption signals so that the menu can be closed without a traceback.

## Responsible use

Only use PythonProbe against systems, networks, domains, and applications that you own or have explicit permission to assess. Start with low-impact tests, use conservative wordlists, and follow the rules agreed with the system owner.
