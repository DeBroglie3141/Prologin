
# O(n^3)


def main():
    n = int(input())
    a = list(map(int, input().split()))

    # dp[i][j] = 0 quand i > j (intervalle vide).
    dp = [[0] * (n + 1) for _ in range(n + 1)]

    for l in range(n - 1, -1, -1):
        # Pour la racine a[l], compteurs prefixe sur les positions suivantes.
        plus_grand = [0] * (n + 1)  # nb de a[i] > a[l] dans a[l+1..i]
        plus_petit = [0] * (n + 1)  # nb de a[i] < a[l] dans a[l+1..i]
        for i in range(l + 1, n):
            plus_grand[i] = plus_grand[i - 1] + (1 if a[i] > a[l] else 0)
            plus_petit[i] = plus_petit[i - 1] + (1 if a[i] < a[l] else 0)

        for r in range(l, n):
            meilleur = 10**18
            for k in range(l, r + 1):
                # Erreurs avec la racine a[l] :
                #   a[l+1..k] a gauche : valeurs > a[l]
                #   a[k+1..r] a droite : valeurs < a[l]
                erreurs_racine = (
                    plus_grand[k]
                    + plus_petit[r]
                    - plus_petit[k]
                )
                cout = (
                    dp[l + 1][k]
                    + dp[k + 1][r]
                    + erreurs_racine
                )
                if cout < meilleur:
                    meilleur = cout
            dp[l][r] = meilleur

    print(dp[0][n - 1])


main()
