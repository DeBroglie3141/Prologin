from math import log2

t = int(input())
tailles = [int(input()) for _ in range(t)]

def nb_div_fac(n):
    est_p = [True] * (n + 1)
    est_p[0] = False
    if n >= 1:
        est_p[1] = False

    for i in range(2, int(n**0.5) + 1):
        if est_p[i]:
            for j in range(i * i, n + 1, i):
                est_p[j] = False

    truc = 1
    # formule de Legendre, cf TD Arithmétique
    for p in range(2, n + 1):
        if est_p[p]:
            exp = 0
            m = n
            while m:
                m //= p
                exp += m

            truc *= exp + 1

    return truc

def nb_chi_fac(n):
    x = 1
    for k in range(2, n + 1):
        x *= k
    return x.bit_length()

for machin in tailles:
    n = 1
    while machin != nb_chi_fac(n):
        n += 1
    print(nb_div_fac(n))

