import os
import sys
from math import gcd, isqrt, prod

# Odd primes below 10000 by a bytearray sieve.
_s = bytearray(b"\x01") * 5000
for _i in range(3, 100, 2):
    if _s[_i // 2]:
        _st = _i * _i // 2
        _s[_st::_i] = b"\x00" * (((len(_s) - 1 - _st) // _i) + 1)
PRIMES = [2 * i + 1 for i in range(1, 5000) if _s[i]]

# Prime blocks near 1400 bits: one gcd per block finds its factors.
BLOCKS = []
_cur = []
_bits = 0
for _p in PRIMES:
    _cur.append(_p)
    _bits += _p.bit_length()
    if _bits > 1400:
        BLOCKS.append(_cur)
        _cur = []
        _bits = 0
if _cur:
    BLOCKS.append(_cur)
BLOCKP = [prod(b) for b in BLOCKS]


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 4759123141:
        bases = (2, 7, 61)
    elif n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Pollard-Brent, gcd every 128 steps. A restart takes the next
    # polynomial constant and a fresh start; the high step cap keeps
    # the birthday advantage on hard semiprimes near 2^31.
    c = 1
    while True:
        y = c + 1
        r = 1
        q = 1
        g = 1
        x = y
        ys = y
        while g == 1 and r <= 1 << 18:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                m = r - k
                if m > 128:
                    m = 128
                while m >= 4:
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    q %= n
                    m -= 4
                while m:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    m -= 1
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g == 1 or g == n:
            c += 1
            continue
        return g


def factor_rest(m, out):
    # m is coprime to every prime below 10000.
    stack = [m]
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        if n < 100000000:
            out.append(n)
            continue
        r = isqrt(n)
        if r * r == n:
            stack.append(r)
            stack.append(r)
            continue
        if is_prime(n):
            out.append(n)
            continue
        d = rho(n)
        stack.append(d)
        stack.append(n // d)


def sigma(x):
    if x == 1:
        return 1
    fac = []
    tz = (x & -x).bit_length() - 1
    fac.extend([2] * tz)
    m = x >> tz
    if m > 1:
        for block, bp in zip(BLOCKS, BLOCKP):
            if m == 1:
                break
            if block[0] * block[0] > m:
                fac.append(m)
                m = 1
                break
            g = gcd(m, bp)
            if g == 1:
                continue
            for p in block:
                if g % p == 0:
                    g //= p
                    while m % p == 0:
                        fac.append(p)
                        m //= p
                    if g == 1:
                        break
    if m > 1:
        factor_rest(m, fac)
    fac.sort()
    res = 1
    i = 0
    while i < len(fac):
        p = fac[i]
        term = 1
        s = 1
        while i < len(fac) and fac[i] == p:
            term *= p
            s += term
            i += 1
        res *= s
    return res


def solve(xs):
    cache = {}
    out = []
    for x in xs:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(v)
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    data = None
    out_name = None
    try:
        names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        names.sort()
        fname = names[0]
        with open(os.path.join(in_dir, fname), "rb") as f:
            data = f.read()
        out_name = fname[:-3] + ".out"
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    n = nums[0]
    xs = nums[1:1 + n]
    lines = [str(v) for v in solve(xs)]
    text = "\n".join(lines) + ("\n" if lines else "")
    if out_name is not None:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, out_name), "w") as f:
                f.write(text)
            return
        except OSError:
            pass
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
