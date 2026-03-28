#!/usr/bin/env python3
"""Diffie-Hellman key exchange from scratch."""
import sys,random

def is_prime(n,k=20):
    if n<2: return False
    if n<4: return True
    if n%2==0: return False
    d,r=n-1,0
    while d%2==0: d//=2; r+=1
    for _ in range(k):
        a=random.randrange(2,n-1)
        x=pow(a,d,n)
        if x==1 or x==n-1: continue
        for _ in range(r-1):
            x=pow(x,2,n)
            if x==n-1: break
        else: return False
    return True

def gen_prime(bits=32):
    while True:
        n=random.getrandbits(bits)|1|(1<<(bits-1))
        if is_prime(n): return n

def main():
    random.seed(42)
    # Use a safe-ish prime for demo
    p = gen_prime(64); g = 2
    # Alice
    a = random.randrange(2, p-1)
    A = pow(g, a, p)
    # Bob
    b = random.randrange(2, p-1)
    B = pow(g, b, p)
    # Shared secret
    sa = pow(B, a, p)
    sb = pow(A, b, p)
    print(f"Prime p: {p}")
    print(f"Generator g: {g}")
    print(f"\nAlice: private={a}, public={A}")
    print(f"Bob:   private={b}, public={B}")
    print(f"\nAlice's shared secret: {sa}")
    print(f"Bob's shared secret:   {sb}")
    print(f"Match: {'✓' if sa==sb else '✗'}")
if __name__=="__main__": main()
