import base64, hashlib, sys

def rd(fn):
    data = open(fn, 'rb').read()
    b64 = b''
    for line in data.split(b'\n'):
        if b'-----' in line:
            continue
        b64 += line.strip()
    return base64.b64decode(b64)

def children(buf):
    out = []
    off = 0
    while off < len(buf):
        tag = buf[off]
        off += 1
        if tag & 0x80:
            n = tag & 0x7f
            ln = int.from_bytes(buf[off:off + n], 'big')
            off += n
        else:
            ln = tag
            off += 1
        out.append((tag, off, ln))
        off += ln
    return out

der = rd(sys.argv[1])
outer = children(der)[0]
tbs = children(der[outer[1]:outer[1] + outer[2]])[0]
kids = children(der[tbs[1]:tbs[1] + tbs[2]])
spki = kids[6]
spki_der = der[spki[1] - 0:spki[1] + spki[2]]
start = spki[1]
hdr = 0
tag = der[start]
start += 1
if tag & 0x80:
    n = tag & 0x7f
    hdr = n
    start += n
total = spki[2] + hdr + 1
spki_der = der[start - hdr - 1:start - hdr - 1 + total]
print(base64.b64encode(hashlib.sha256(spki_der).digest()).decode())