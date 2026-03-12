from urllib.parse import urlparse
import socket

def parse_target(target):
    if not target.startswith("http"):
        target = "http://" + target

    parsed = urlparse(target)
    hostname = parsed.hostname
    port = parsed.port

    if port is None:
        port = 80

    try:
        ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        return None, None

    return ip, port
