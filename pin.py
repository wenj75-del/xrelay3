import base64, hashlib, sys

def rd(fn):
    data = open(fn, 'rb').read()
    b64 = b''
    for line in data.split(b'\n'):
        if b'-----' in line:
            continue
        b64 += line.strip()
    return base64.b64decode(b64)

def children(buf, base):
    out = []
    off = base
    end = base + len(buf)
    while off < end:
        elem = off
        tag = buf[off]
        off += 1
        if tag & 0x80:
            n = tag & 0x7f
            ln = int.from_bytes(buf[off:off + n], 'big')
            off += n
        else:
            ln = tag
            off += 1
        out.append((off, ln, elem))
        off += ln
    return out

der = rd(sys.argv[1])
o0 = children(der, 0)[0]
tbs = children(der[o0[0]:o0[0] + o0[1]], o0[0])[0]
kids = children(der[tbs[0]:tbs[0] + tbs[1]], tbs[0])
sp = kids[6]
spki_der = der[sp[2]:sp[2] + (sp[0] - sp[2]) + sp[1]]
print(base64.b64encode(hashlib.sha256(spki_der).digest()).decode())