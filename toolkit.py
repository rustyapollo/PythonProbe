import requests
import socket


# Load entries from a wordlist file
def load_wordlist(filepath):

    try:
        # Open the file using UTF-8 encoding
        with open(filepath, "r", encoding="utf-8") as file:

            # Remove whitespace and ignore empty lines
            words = [line.strip() for line in file if line.strip()]

        print(f"[*] Loaded {len(words)} entries from {filepath}")

        return words

    except OSError as error:
        # Handle missing files and other file access errors
        print(f"[!] Could not read wordlist: {error}")
        return []


# Enumerate possible subdomains using the supplied wordlist
def enumerate_subdomains(domain, wordlist):

    found = []

    # Remove unnecessary whitespace and trailing dots
    domain = domain.strip().lower().rstrip(".")

    # Make sure the input is a domain, not a complete URL
    if not domain or "://" in domain or "/" in domain:
        print("[!] Enter a valid domain without http:// or https://.")
        return found

    # Reuse one session for all HTTP requests
    with requests.Session() as session:

        for sub in wordlist:

            # Ignore empty entries
            sub = sub.strip()

            if not sub:
                continue

            # Build the subdomain URL
            url = f"http://{sub}.{domain}"

            try:
                # Send a request to check whether the host responds
                with session.get(url, timeout=3):
                    pass

                # Save and display responding subdomains
                print(f"[+] Found: {url}")
                found.append(url)

            except requests.RequestException:
                # Skip hosts that cannot be reached
                continue

    return found


# Enumerate possible directories and files on a web server
def enumerate_directories(target_url, wordlist, extension=".html"):

    found = []

    # Remove whitespace and trailing slashes
    target_url = target_url.strip().rstrip("/")

    # Validate the target URL
    if not target_url.startswith(("http://", "https://")):
        print("[!] Target URL must start with http:// or https://.")
        return found

    # Add a leading dot to the extension when needed
    extension = extension.strip()

    if extension and not extension.startswith("."):
        extension = "." + extension

    # Reuse one session for all HTTP requests
    with requests.Session() as session:

        for entry in wordlist:

            # Remove whitespace and surrounding slashes
            entry = entry.strip().strip("/")

            # Ignore empty entries
            if not entry:
                continue

            # Build the complete URL
            url = f"{target_url}/{entry}{extension}"

            try:
                # Request the current directory or file
                with session.get(url, timeout=3) as response:

                    # Report responses other than 404
                    if response.status_code != 404:
                        print(f"[+] {response.status_code} - {url}")
                        found.append(url)

            except requests.RequestException:
                # Skip connection errors and timeouts
                continue

    return found


# Resolve a hostname to an IPv4 address
def resolve_target(target):

    # Remove unnecessary whitespace
    target = target.strip()

    if not target:
        print("[!] No target entered.")
        return None

    try:
        # Resolve the hostname
        ip = socket.gethostbyname(target)

        # Display the resolved address when the input was a hostname
        if ip != target:
            print(f"[*] Resolved {target} to {ip}")

        return ip

    except socket.gaierror:
        # Handle DNS resolution failures
        print(f"[!] Could not resolve {target}")
        return None


# Check whether a TCP port is open
def probe_port(ip, port, timeout=0.5):

    # Make sure the port is within the valid TCP range
    if not 1 <= port <= 65535:
        return False

    try:
        # Create a TCP socket and close it automatically afterward
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:

            # Set the connection timeout
            sock.settimeout(timeout)

            # Attempt to connect to the target port
            result = sock.connect_ex((ip, port))

            # A result of zero means the port is open
            return result == 0

    except OSError:
        # Handle socket errors
        return False


# Scan a range of TCP ports on the target IP
def scan_ports(ip, port_range, timeout=0.5):

    open_ports = []

    # Check each port in the supplied range
    for port in port_range:

        if probe_port(ip, port, timeout):

            # Display and store open ports
            print(f"[+] Port {port} is open")
            open_ports.append(port)

    return open_ports


# Run subdomain enumeration
def run_subdomain_enum():

    # Get the target domain and wordlist location
    domain = input("Enter target domain: ").strip()
    wordlist_path = input("Enter wordlist path: ").strip()

    # Load the wordlist
    wordlist = load_wordlist(wordlist_path)

    if not wordlist:
        print("[!] No wordlist entries available.")
        return

    # Start enumeration
    results = enumerate_subdomains(domain, wordlist)

    # Display the total number of results
    print(f"\n[*] Found {len(results)} subdomain(s).")


# Run directory enumeration
def run_directory_enum():

    # Get the target URL
    target_url = input(
        "Enter target URL (e.g., http://10.10.10.5): "
    ).strip()

    # Get the wordlist location
    wordlist_path = input("Enter wordlist path: ").strip()

    # Use .html as the default extension
    extension = input(
        "Enter file extension (default: .html): "
    ).strip() or ".html"

    # Load the wordlist
    wordlist = load_wordlist(wordlist_path)

    if not wordlist:
        print("[!] No wordlist entries available.")
        return

    # Start directory enumeration
    results = enumerate_directories(target_url, wordlist, extension)

    # Display the total number of results
    print(f"\n[*] Found {len(results)} valid path(s).")


# Run a TCP port scan
def run_port_scan():

    # Get the target IP address or hostname
    target = input("Enter target IP or hostname: ").strip()

    # Get the maximum port number
    max_port_str = input(
        "Enter max port to scan (default: 1024): "
    ).strip() or "1024"

    try:
        # Convert the input to an integer
        max_port = int(max_port_str)

    except ValueError:
        print("[!] Invalid port number.")
        return

    # Validate the maximum port
    if not 1 <= max_port <= 65535:
        print("[!] Port must be between 1 and 65535.")
        return

    # Resolve the target before scanning
    ip = resolve_target(target)

    if not ip:
        return

    print(f"\n[*] Scanning {ip} (ports 1-{max_port})...\n")

    # Scan ports starting at 1 up to the selected maximum
    open_ports = scan_ports(ip, range(1, max_port + 1))

    # Associate common ports with their likely services
    common_services = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP",
        8080: "HTTP Proxy"
    }

    if open_ports:

        # Display the scan results in a table
        print(f"\n{'Port':<10}{'Likely Service':<20}")
        print("-" * 30)

        for port in sorted(open_ports):

            # Look up the likely service or use Unknown
            service = common_services.get(port, "Unknown")

            print(f"{port:<10}{service:<20}")

    else:
        print("[!] No open ports found.")


# Display the main menu
def show_menu():

    print("\n" + "=" * 40)
    print("       Python Pentester Toolkit")
    print("=" * 40)
    print("  1. Subdomain Enumeration")
    print("  2. Directory Enumeration")
    print("  3. Port Scan")
    print("  4. Exit")
    print("=" * 40)


# Main program loop
def main():

    # Display the authorized-use notice before presenting the toolkit menu
    print("\n" + "=" * 72)
    print("PYTHONPROBE - AUTHORIZED USE ONLY".center(72))
    print("=" * 72)
    print("Use PythonProbe only on systems you own or have explicit")
    print("permission from the system owner to assess.")
    print()
    print("You are responsible for ensuring that your use is authorized")
    print("and complies with applicable laws, regulations, and agreements.")
    print()
    print("Scanning may generate network traffic, trigger security alerts,")
    print("affect service availability, or cause unintended disruption.")
    print()
    print("DISCLAIMER")
    print("PYTHONPROBE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND.")
    print("IN NO EVENT SHALL THE AUTHORS, COPYRIGHT HOLDERS, OR")
    print("CONTRIBUTORS BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER")
    print("LIABILITY, WHETHER IN CONTRACT, TORT, OR OTHERWISE, ARISING")
    print("FROM, OUT OF, OR IN CONNECTION WITH THE SOFTWARE OR THE USE")
    print("OR OTHER DEALINGS IN THE SOFTWARE, TO THE FULLEST EXTENT")
    print("PERMITTED BY APPLICABLE LAW.")
    print("See the LICENSE file for the complete license terms.")
    print("=" * 72 + "\\n")

    # Connect menu choices to their corresponding functions
    actions = {
        "1": run_subdomain_enum,
        "2": run_directory_enum,
        "3": run_port_scan
    }

    while True:

        # Display the menu before each selection
        show_menu()

        try:
            choice = input("\nSelect an option: ").strip()

            # Exit the program
            if choice == "4":
                print("[*] Exiting toolkit. Goodbye.")
                break

            # Run the selected function
            elif choice in actions:
                print()
                actions[choice]()

            # Handle invalid menu selections
            else:
                print("[!] Invalid option. Enter 1-4.")

        except (KeyboardInterrupt, EOFError):
            # Exit cleanly when Ctrl+C or Ctrl+D is pressed
            print("\n[*] Exiting toolkit. Goodbye.")
            break


# Start the program when this file is executed directly
if __name__ == "__main__":
    main()
