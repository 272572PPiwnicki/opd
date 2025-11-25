from itertools import permutations
from utils import calculate_cmax 

def brute_force(processing_times):
    n = len(processing_times)
    best_perm = None
    best_cmax = float('inf')

    for perm in permutations(range(n)):
        cmax, _, _ = calculate_cmax(processing_times, perm)
        if cmax < best_cmax:
            best_cmax = cmax
            best_perm = perm

    return best_perm, best_cmax
