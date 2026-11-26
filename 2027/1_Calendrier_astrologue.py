N, J = int(input()), int(input())

periode = N*(N+1)/2

petit_J = J%periode


def truc(j, n):
    for i in range(1,n+1):
        if j <= 0:
            return (i-1)
        else:
            j -= i
        
if petit_J == 0:
    print(N)
else:
    print(truc(petit_J,N))

# + 1000 pts