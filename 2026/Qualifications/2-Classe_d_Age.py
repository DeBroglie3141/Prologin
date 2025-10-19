def truc():
    N, T = int(input()), int(input())
    bornes = list(map(int, input().split()))
    avant = list(map(int, input().split()))
    apres = list(map(int, input().split()))

    L = [bornes[i] for i in range(N)]
    R = [bornes[i + 1] if i + 1 < N else 10**9 for i in range(N)]

    L_apres = [L[i] + T for i in range(N)]
    R_apres = [R[i] + T for i in range(N)]

    reste_avant = avant[:]
    reste_apres = apres[:]

    i = j = 0
    while i < N and j < N:
        if R_apres[i] <= L[j]:
            i += 1
        elif R[j] <= L_apres[i]:
            j += 1
        else:
            commun = min(reste_avant[i], reste_apres[j])
            reste_avant[i] -= commun
            reste_apres[j] -= commun

            if reste_avant[i] == 0:
                i += 1
            if reste_apres[j] == 0:
                j += 1

    partis = sum(reste_avant)
    nouveaux = sum(reste_apres)

    print(nouveaux)
    print(partis)

truc()