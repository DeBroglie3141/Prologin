# O(N * (N + M + Q))

def lire_entiers():
    while True:
        try:
            ligne = input()
        except EOFError:
            return
        for mot in ligne.split():
            yield int(mot)


def main():
    donnees = lire_entiers()

    N = next(donnees)
    M = next(donnees)
    R = next(donnees)
    Q = next(donnees)

    valeurs = [0] + [next(donnees) for _ in range(R)]

    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        depart = next(donnees)
        arrivee = next(donnees)
        adj[depart].append(arrivee)

    gisements = [[] for _ in range(N + 1)]
    for _ in range(Q):
        planete = next(donnees)
        ressource = next(donnees)
        gisements[planete].append(ressource)

    def atteignables(planete_interdite=0):
        vus = [False] * (N + 1)
        vus[1] = True
        pile = [1]
        while pile:
            v = pile.pop()
            for to in adj[v]:
                if to != planete_interdite and not vus[to]:
                    vus[to] = True
                    pile.append(to)
        return vus

    atteignables_avant = atteignables()

    perte_max = 0

    for u in range(2, N + 1):
        # Desactiver une planete non atteignable ne change rien.
        if not atteignables_avant[u]:
            continue

        atteignables_apres = atteignables(u)

        compteur = {}
        for v in range(1, N + 1):
            if not atteignables_avant[v] or atteignables_apres[v]:
                continue
            for r in gisements[v]:
                compteur[r] = compteur.get(r, 0) + 1

        perte = sum(valeurs[r] * c * c for r, c in compteur.items())
        if perte > perte_max:
            perte_max = perte

    print(perte_max)


main()
