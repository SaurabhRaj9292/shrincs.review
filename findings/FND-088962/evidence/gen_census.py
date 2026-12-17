import hashlib
p = 2**521 - 1
class LCG:
    def __init__(self, seed): self.x = (seed << 16) | 0x330E
    def byte(self):
        self.x = (0x5DEECE66D * self.x + 0xB) % (1 << 48)
        return self.x >> 40
lcg = LCG(871002724)
stream = bytes(lcg.byte() for _ in range(20*160))
def S(k): return stream[20*k:20*k+20]
def c_of(sb):
    Si = int.from_bytes(sb, 'big'); c = 0
    for j in range(4):
        Wj = int.from_bytes(hashlib.sha1(((Si+j) % (1<<160)).to_bytes(20,'big')).digest(), 'big')
        if j == 0: c |= (Wj & ((1<<40)-1)) << 480
        else: c |= Wj << (480 - 160*j)
    return c % p
lines = ["default(parisizemax, 8000000000); default(parisize, 2000000000);", "p = 2^521-1;", "A = -3;"]
qr = []
for k in range(120, 160):
    c = c_of(S(k)); v = (-27*pow(c, p-2, p)) % p
    if pow(v, (p-1)//2, p) == 1:
        b = pow(v, (p+1)//4, p)
        qr.append(k)
        lines.append(f"E = ellinit([A, {b}], p); n = ellcard(E); print(\"S_{k}+ \", n, \" prime=\", isprime(n), \" %1993=\", n%1993, \" %31=\", n%31, \" %101=\", n%101, \" %7=\", n%7, \" %5=\", n%5, \" %3=\", n%3);")
        bm = (p - b) % p
        lines.append(f"E = ellinit([A, {bm}], p); n = ellcard(E); print(\"S_{k}- \", n, \" prime=\", isprime(n), \" %1993=\", n%1993, \" %31=\", n%31, \" %101=\", n%101, \" %7=\", n%7, \" %5=\", n%5, \" %3=\", n%3);")
print('QR-valid:', qr, len(qr))
open('census.gp','w').write('\n'.join(lines)+'\nquit\n')
