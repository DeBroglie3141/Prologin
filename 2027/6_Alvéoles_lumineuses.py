
# Approche 0(n**3)
# Merci Wikipedia

n, m = int(input()), int(input())
allumees = set(map(int, input().split()))

# Forme affine : bits 0..n-1 = coefficients, bit n = constante
CONST = 1 << n

initial = []
pos = 0
for i in range(n):
    row = []
    for _ in range(i + 1):
        row.append(CONST if pos in allumees else 0)
        pos += 1
    initial.append(row)

# press_expr[i][j] = forme affine de x[i][j]
# On choisit x[i][0] = p_i pour chaque ligne i.
press_expr = [[1]]  # x[0][0] = p_0

# Les équations des lignes 0..n-2 déterminent chaque ligne suivante.
for i in range(n - 1):
    cur = press_expr[i]
    prev = press_expr[i - 1] if i > 0 else None

    r = [0] * (i + 1)
    for j in range(i + 1):
        v = initial[i][j] ^ cur[j]
        if j > 0:
            v ^= cur[j - 1]
        if j < i:
            v ^= cur[j + 1]
        if i > 0:
            if j > 0:
                v ^= prev[j - 1]
            if j < i:
                v ^= prev[j]
        r[j] = v

    nxt = [0] * (i + 2)
    nxt[0] = 1 << (i + 1)
    for j in range(i + 1):
        # x[i+1][j] XOR x[i+1][j+1] = r[j]
        nxt[j + 1] = nxt[j] ^ r[j]
    press_expr.append(nxt)

# Équations de la dernière ligne : système n x n.
last = press_expr[n - 1]
prev = press_expr[n - 2] if n > 1 else None
equations = []

for j in range(n):
    v = initial[n - 1][j] ^ last[j]
    if j > 0:
        v ^= last[j - 1]
    if j + 1 < n:
        v ^= last[j + 1]
    if n > 1:
        if j > 0:
            v ^= prev[j - 1]
        if j + 1 < n:
            v ^= prev[j]
    equations.append(v)

# Élimination de Gauss-Jordan sur GF(2).
pivot_cols = []
rank = 0

for col in range(n):
    pivot = -1
    for i in range(rank, n):
        if (equations[i] >> col) & 1:
            pivot = i
            break

    if pivot == -1:
        continue

    equations[rank], equations[pivot] = equations[pivot], equations[rank]
    pivot_row = equations[rank]

    for i in range(n):
        if i != rank and ((equations[i] >> col) & 1):
            equations[i] ^= pivot_row

    pivot_cols.append(col)
    rank += 1

# Variables libres restantes fixées à 0.
p_value = 0
for k, col in enumerate(pivot_cols):
    if (equations[k] >> n) & 1:
        p_value |= 1 << col

# Reconstruction des pressions.
answer = []
idx = 0
for i in range(n):
    for j in range(i + 1):
        form = press_expr[i][j]
        value = ((form & p_value).bit_count() & 1) ^ ((form >> n) & 1)
        if value:
            answer.append(idx)
        idx += 1

if answer:
    print(" ".join(map(str, answer)))
else:
    print(-1)

