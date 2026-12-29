from math import isqrt


def solve(p, a):
    inv2 = (p + 1) // 2
    s = pow(5, (p + 1) // 4, p)          # sqrt(5) mod p (possible car p % 20 == 11)
    phi = (1 + s) * inv2 % p             # nombre d'or dans F_p
    phi_inv = pow(phi, p - 2, p)
    g = phi * phi % p                    # g = phi^2 : gere la parite de n

    # On cherche n = 2k + r, avec k dans [0, K]
    N = min(p - 1, 10**11)               # la suite est p-1 periodique
    K = N // 2 + 1
    m = isqrt(4 * K) + 1                 # taille de la table (baby steps)

    # Baby steps : g^j -> j !!
    table = {}
    cur = 1
    for j in range(m):
        if cur not in table:
            table[cur] = j
        cur = cur * g % p
    giant = pow(cur, p - 2, p)           # g^(-m)

    # Pour chaque parite r et chaque racine x de l'equation du 2nd degre on veut g^k = x * phi^(-r)
    t_val, t_par = [], []
    for r in (0, 1):
        D = (5 * a * a + (4 if r == 0 else -4)) % p
        d = pow(D, (p + 1) // 4, p)      # racine carree (car p = 3 mod 4)
        if d * d % p != D:
            continue
        for e in {d, (-d) % p}:
            x = (a * s + e) * inv2 % p
            t_val.append(x * phi_inv % p if r else x)
            t_par.append(r)

    # Giant steps : on teste t * g^(-m*i), tkt ça marche
    for i in range(K // m + 2):
        for idx in range(len(t_val)):
            j = table.get(t_val[idx])
            if j is not None:
                return 2 * (i * m + j) + t_par[idx]
            t_val[idx] = t_val[idx] * giant % p
    return -1

p, a = int(input()), int(input())
print(solve(p, a))