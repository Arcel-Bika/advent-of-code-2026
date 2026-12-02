COULEURS = "roygbv"
INDICE = {c: i for i, c in enumerate(COULEURS)}

with open("input.txt") as f:
    s = f.read().strip()

seq = [INDICE[c] for c in s]


def distance(a, b):
    """Distance cyclique de a vers b, entre 1 et 6 (6 si même couleur)."""
    return (b - a - 1) % 6 + 1


def parcours_couleur(seq):
    # le robot part du rouge (indice 0)
    return sum(distance(a, b) for a, b in zip([0] + seq, seq))

print(parcours_couleur(seq))