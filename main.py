from scanner.web_vuln_check import check_security_headers
from scanner.banner_grabber import grab_banner
from core.input_handler import get_target
from core.logger import log_info
from core.url_parser import parse_target
from scanner.tcp_syn_scan import syn_scan

def main():
    print("=== RedNet Offensive Lab ===")

    target = get_target()

    if not target:
        print("No target provided.")
        return

    ip, port = parse_target(target)

    if ip is None:
        print("Invalid target.")
        return

    print(f"Resolved IP: {ip}")

    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))

    ports = range(start_port, end_port + 1)
    results = syn_scan(ip, ports)

    print("\nScan Results:")

    for port, status in results.items():
        banner = ""

        if status == "Open":
           banner = grab_banner(ip, port)
           missing_headers = check_security_headers(ip, port)

           if missing_headers:
               print("   ⚠ Missing security headers:")
               for h in missing_headers:
                   print(f"   - {h}")


        print(f"Port {port}: {status} | {banner}")

        log_info(f"{ip}:{port} -> {status} | {banner}")

if __name__ == "__main__":
    main()
