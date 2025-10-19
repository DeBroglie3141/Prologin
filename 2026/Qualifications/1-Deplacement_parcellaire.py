def coords(x, N):
    c = (x - 1) // N + 1
    r = (x - 1) % N + 1
    return r, c

N = int(input())
A = int(input())
B = int(input())

rA, cA = coords(A, N)
rB, cB = coords(B, N)

print(abs(rA - rB) + abs(cA - cB))