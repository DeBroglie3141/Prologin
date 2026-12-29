
def resoudre():
    n = int(input())
    m = int(input())

    aretes = []
    voisins = [[] for _ in range(n)]
    for _ in range(m):
        a,b,c = map(int, input().split())
        aretes.append((a, b, c))
        voisins[a].append((b, c))
        voisins[b].append((a, c))

    if m == 0:
        print("OUI")
        return

    # Bruteforce stupide
    for cible in range(n):
        decalage = [None] * n
        decalage[0] = 0
        pile = [0]
        possible = True

        while pile and possible:
            u = pile.pop()
            for v, canal in voisins[u]:
                attendu = (cible - canal - decalage[u]) % n
                if decalage[v] is None:
                    decalage[v] = attendu
                    pile.append(v)
                elif decalage[v] != attendu:
                    possible = False
                    break

        if possible:
            print("OUI")
            return

    print("NON")


resoudre()
