from itertools import permutations
from helpers import calculate_F

def brute_force_twt(p, w, d):
    best_perm = None
    best_F    = float("inf")

    for perm in permutations(range(len(p))):
        F = calculate_F(p, w, d, perm)
        if F < best_F:
            best_F, best_perm = F, perm

    return best_perm, best_F
