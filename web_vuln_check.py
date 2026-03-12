import socket

def check_security_headers(target_ip, port):

    try:

        s = socket.socket()

        s.settimeout(2)

        s.connect((target_ip, port))

        request = f"GET / HTTP/1.1\r\nHost: {target_ip}\r\n\r\n"

        s.send(request.encode())

        response = s.recv(4096).decode(errors="ignore")

        s.close()

        headers = response.split("\r\n")

        security_headers = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "X-XSS-Protection",
            "Strict-Transport-Security",
            "X-Content-Type-Options"
        ]

        missing = []

        for header in security_headers:

            found = False

            for line in headers:

                if header.lower() in line.lower():

                    found = True

                    break

            if not found:

                missing.append(header)

        return missing

    except:

        return []
