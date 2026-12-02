COULEURS = "roygbv"
INDICE = {c: i for i, c in enumerate(COULEURS)}

with open("input.txt") as f:
    s = f.read().strip()

seq = [INDICE[c] for c in s]

def distance_maximale(s):
    restant = [s.count(c) for c in COULEURS]
    pos, total = 0, 0
    while True:
        # Couleur disponible la plus lointaine : on recule depuis pos
        # (d = 0 -> même couleur, distance 6 ; d = 1 -> distance 5 ; ...)
        for d in range(6):
            c = (pos - d) % 6
            if restant[c]:
                break
        else:
            return total
        # 1re instruction de cette couleur : 6 - d, toutes les suivantes : 6
        total += (6 - d) + 6 * (restant[c] - 1)
        restant[c] = 0
        pos = c


print(distance_maximale(s))