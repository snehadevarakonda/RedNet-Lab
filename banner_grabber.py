import socket

def grab_banner(target_ip, port):
    try:
        s = socket.socket()
        s.settimeout(2)

        s.connect((target_ip, port))

         # send HTTP request
        request = "GET / HTTP/1.1\r\nHost: {}\r\n\r\n".format(target_ip)
        s.send(request.encode())

        banner = s.recv(1024).decode(errors="ignore")

        s.close()

        if banner:
            # try to extract server header
            lines = banner.split("\n")
            for line in lines:
                if "Server:" in line:
                    return line.strip()

            return "HTTP service detected"

        return "No banner"

    except:
        return "No banner"
