import base64, hashlib, sys

def rd(fn):
    data = open(fn, 'rb').read()
    b64 = b''
    for line in data.split(b'\n'):
        if b'-----' in line:
            continue
        b64 += line.strip()
    return base64.b64decode(b64)

def children(buf, base, end):
    out = []
    off = base
    while off < end:
        elem = off
        off += 1
        lb = buf[off]
        off += 1
        if lb & 0x80:
            n = lb & 0x7f
            ln = int.from_bytes(buf[off:off + n], 'big')
            off += n
        else:
            ln = lb
        out.append((off, ln, elem))
        off += ln
    return out

der = rd(sys.argv[1])
c0 = children(der, 0, len(der))
tbs = c0[0]
kids = children(der, tbs[0], tbs[0] + tbs[1])
sp = kids[6]
spki_der = der[sp[2]:sp[2] + (sp[0] - sp[2]) + sp[1]]
print(base64.b64encode(hashlib.sha256(spki_der).digest()).decode())