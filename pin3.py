import base64, sys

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
print('derlen', len(der))
c0 = children(der, 0, len(der))
print('c0', [(x[0], x[1], x[2]) for x in c0][:5])
tbs = c0[0]
kids = children(der, tbs[0], tbs[0] + tbs[1])
print('nkids', len(kids))
print('tags', [hex(der[k[2]]) for k in kids][:10])