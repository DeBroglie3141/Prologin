p, a = int(input()), int(input())

def truc():
    n = 0
    u, v = 0,1
    for _ in range(p):
        v, u = (u + v) % p, v
        n += 1
        if u == a:
            return n

if a == 0:
    print(0)
else :
    print(truc())