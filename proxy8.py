import socket, threading

def pipe(a, b):
    try:
        while True:
            d = a.recv(65536)
            if not d:
                break
            b.sendall(d)
    except Exception:
        pass
    try:
        b.shutdown(socket.SHUT_WR)
    except Exception:
        pass

def handle(c):
    try:
        h = c.recv(4096)
        if not h:
            c.close()
            return
        line = h.split(b'\r\n')[0].decode()
        parts = line.split(' ')
        if parts[0] == 'CONNECT':
            host, port = parts[1].rsplit(':', 1)
            u = socket.create_connection((host, int(port)), timeout=20)
            c.sendall(b'HTTP/1.1 200 Connection established\r\n\r\n')
        else:
            c.close()
            return
        threading.Thread(target=pipe, args=(c, u), daemon=True).start()
        threading.Thread(target=pipe, args=(u, c), daemon=True).start()
    except Exception:
        try:
            c.close()
        except Exception:
            pass

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 8080))
s.listen(64)
while True:
    c, a = s.accept()
    threading.Thread(target=handle, args=(c,), daemon=True).start()