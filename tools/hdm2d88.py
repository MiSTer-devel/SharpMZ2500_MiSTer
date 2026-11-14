#!/usr/bin/env python3
"""Convert a raw MZ floppy image (.hdm, .2dd, .2d, .img: plain sector dump, no header) to D88 (the core reads D88 only).

  tools/hdm2d88.py IN.hdm OUT.d88

The geometry comes from the file size, 256-byte sectors numbered 1-16, tracks in D88 order (cylinder * 2 + head):

  655360 bytes  80 cylinders x 2 heads x 16 x 256  MZ-2500 2DD  (media 10h)
  327680 bytes  40 cylinders x 2 heads x 16 x 256  MZ-80B/2000 2D  (media 00h)

These ".hdm" files are not PC-98 HDM images (77 x 2 x 8 x 1024 = 1261568 bytes), so a PC-98 converter gives a disk
the IPL can't read. The bytes are copied as they are: like D88, a raw MZ dump holds the inverted media bytes (an
MZ-2500 boot sector starts FE B6 AF B3 = ~01 "IPL"), and the boot sector is C0 H1 R1 at file offset 1000h.
"""
import struct, sys

GEOMETRIES = {655360: (80, 0x10), 327680: (40, 0x00)}
HEADS, SECTORS, SECLEN = 2, 16, 256


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    d = open(src, 'rb').read()
    if len(d) not in GEOMETRIES:
        sys.exit('%s: %d bytes, expected one of %s (raw 256-byte-sector MZ dump)'
                 % (src, len(d), ', '.join(str(s) for s in GEOMETRIES)))
    cyls, media = GEOMETRIES[len(d)]
    tracks, p = [], 0
    for c in range(cyls):
        for h in range(HEADS):
            t = bytearray()
            for r in range(1, SECTORS + 1):
                t += struct.pack('<BBBBHBBB5xH', c, h, r, 1, SECTORS, 0x00, 0, 0, SECLEN)
                t += d[p:p + SECLEN]
                p += SECLEN
            tracks.append(bytes(t))
    hdr_len = 0x2B0
    offs, pos = [], hdr_len
    for t in tracks:
        offs.append(pos)
        pos += len(t)
    name = src.replace('\\', '/').rsplit('/', 1)[-1].rsplit('.', 1)[0][:16].encode('ascii', 'replace')
    header = name.ljust(17, b'\0') + bytes(9) + bytes([0, media]) + struct.pack('<I', pos)
    header += b''.join(struct.pack('<I', o) for o in (offs + [0] * 164)[:164])
    open(dst, 'wb').write(header + b''.join(tracks))
    boot = bytes(255 - x for x in d[0x1000:0x1007])
    print('%d cylinders x %d heads x %d x %d, %d bytes%s' % (cyls, HEADS, SECTORS, SECLEN, pos,
          ', MZ-2500 boot sector' if boot[1:7] == b'IPLPRO' else ''))


if __name__ == '__main__':
    main()
