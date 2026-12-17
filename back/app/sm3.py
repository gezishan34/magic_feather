"""SM3 国密哈希（纯 Python 实现）。

与 Hutool SmUtil.sm3 输出一致：对 UTF-8 字节求 SM3，返回 64 位小写十六进制字符串。
"""

IV = [
    0x7380166F, 0x4914B2B9, 0x172442D7, 0xDA8A0600,
    0xA96F30BC, 0x163138AA, 0xE38DEE4D, 0xB0FB0E4E,
]

_T = [0x79CC4519] * 16 + [0x7A879D8A] * 48


def _rotl(x, n):
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


def _p0(x):
    return x ^ _rotl(x, 9) ^ _rotl(x, 17)


def _p1(x):
    return x ^ _rotl(x, 15) ^ _rotl(x, 23)


def _ff(x, y, z, j):
    if j < 16:
        return x ^ y ^ z
    return (x & y) | (x & z) | (y & z)


def _gg(x, y, z, j):
    if j < 16:
        return x ^ y ^ z
    return ((x & y) | ((~x) & z)) & 0xFFFFFFFF


def _compress(v, block):
    w = [int.from_bytes(block[i * 4:(i + 1) * 4], "big") for i in range(16)]
    for j in range(16, 68):
        w.append(_p1(w[j - 16] ^ w[j - 9] ^ _rotl(w[j - 3], 15)) ^ _rotl(w[j - 13], 7) ^ w[j - 6])
    w1 = [w[j] ^ w[j + 4] for j in range(64)]

    a, b, c, d, e, f, g, h = v
    for j in range(64):
        ss1 = _rotl((_rotl(a, 12) + e + _rotl(_T[j], j % 32)) & 0xFFFFFFFF, 7)
        ss2 = ss1 ^ _rotl(a, 12)
        tt1 = (_ff(a, b, c, j) + d + ss2 + w1[j]) & 0xFFFFFFFF
        tt2 = (_gg(e, f, g, j) + h + ss1 + w[j]) & 0xFFFFFFFF
        d = c
        c = _rotl(b, 9)
        b = a
        a = tt1
        h = g
        g = _rotl(f, 19)
        f = e
        e = _p0(tt2)

    v2 = [a, b, c, d, e, f, g, h]
    return [(v[i] ^ v2[i]) & 0xFFFFFFFF for i in range(8)]


def sm3_hash(data: bytes) -> str:
    msg = bytearray(data)
    bit_len = len(msg) * 8
    msg.append(0x80)
    while len(msg) % 64 != 56:
        msg.append(0x00)
    msg += bit_len.to_bytes(8, "big")

    v = list(IV)
    for i in range(0, len(msg), 64):
        v = _compress(v, msg[i:i + 64])
    return "".join(f"{x:08x}" for x in v)
