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

def sni_of(h):
    try:
        off = 40
        sid = h[off]
        off = off + 1 + sid
        off += 1 + h[off]
        end = off + 2 + int.from_bytes(h[off:off + 2], 'big')
        off += 2
        while off < end:
            t = int.from_bytes(h[off:off + 2], 'big')
            l = int.from_bytes(h[off + 2:off + 4], 'big')
            off += 4
            if t == 0:
                n = int.from_bytes(h[off + 1:off + 3], 'big')
                return h[off + 3:off + 3 + n]
            off += l
    except Exception:
        pass
    return b'github.com'

def handle(c):
    try:
        h = c.recv(4096)
        if not h:
            c.close()
            return
        host = sni_of(h).decode()
        u = socket.create_connection((host, 443), timeout=15)
        u.sendall(h)
        threading.Thread(target=pipe, args=(c, u), daemon=True).start()
        threading.Thread(target=pipe, args=(u, c), daemon=True).start()
    except Exception:
        try:
            c.close()
        except Exception:
            pass

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 8443))
s.listen(64)
while True:
    c, a = s.accept()
    threading.Thread(target=handle, args=(c,), daemon=True).start()