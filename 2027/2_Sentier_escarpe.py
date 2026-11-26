repos, N = int(input()), int(input())
chemin = list(map(int, input().split()))

def machintruc(j):
    if j == 0:
        return [chemin[1]]
    elif j == N-1:
        return [chemin[N-2]]
    else:
        borne_basse = max(chemin[j-1], chemin[j+1]) - 2
        borne_haute = min(chemin[j-1], chemin[j+1]) + 2
        return range(borne_basse, borne_haute + 1)


def endurance_min(chemin):
    deficit = 0
    endurance = 0
    for i in range(N-1):
        a,b = chemin[i], chemin[i+1]
        if abs(a-b) > 2:
            return -1
        if a < b:
            cout = (b-a)**2
        else:
            cout = a-b
        endurance = max(endurance, deficit + cout)
        deficit = max(0, deficit + cout - repos)
    return endurance

reponse = float('inf')
if N == 1:
    print(0)
else:
    for j in range(N):
        a = chemin[j]
        for machin in machintruc(j):
            chemin[j] = machin
            e = endurance_min(chemin)
            if e != -1:
                reponse = min(reponse, e)
        chemin[j] = a

    if reponse == float('inf'):
        print(-1)
    else:
        print(reponse)

# + 3000 - 40 :(