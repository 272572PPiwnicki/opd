import math
from typing import List, Tuple
from utils import calculate_cmax, swap_move


def simulated_annealing(
    processing_times: List[List[int]],
    T0: float,
    Tend: float,
    L: int,
    alpha: float,
    rng  
) -> Tuple[List[int], int]:
    
    n = len(processing_times)

    # tworzenie losowej początkowej permutacji
    pi = list(range(n))
    for k in range(n - 1, 0, -1):
        j = rng.nextInt(0, k)
        pi[k], pi[j] = pi[j], pi[k]

    pi_cost = calculate_cmax(pi, processing_times)
    pi_star = pi.copy()
    pi_star_cost = pi_cost

    T = T0
    while T > Tend:
        for _ in range(L):
            while True:
                i = rng.nextInt(0, n - 1)
                j = rng.nextInt(0, n - 1)
                if i != j:
                    break

            candidate = swap_move(pi, i, j)
            candidate_cost = calculate_cmax(candidate, processing_times)

            delta = pi_cost - candidate_cost
            if delta < 0:
                r_val = rng.nextFloat(0.0, 1.0)
                if r_val < math.exp(delta / T):
                    pi, pi_cost = candidate, candidate_cost
            else:
                pi, pi_cost = candidate, candidate_cost

            if pi_cost < pi_star_cost:
                pi_star = pi.copy()
                pi_star_cost = pi_cost

        T *= alpha

    # zwracamy najlepszą permutację i jej Cmax
    return pi_star, pi_star_cost
