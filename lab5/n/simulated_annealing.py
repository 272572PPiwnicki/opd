# simulated_annealing.py
import math
import random
from copy import deepcopy
from typing import List, Tuple
from utils import calculate_cmax
from utils import swap_move  # stały typ ruchu

def simulated_annealing(
    processing_times: List[List[int]],
    T0: float,
    Tend: float,
    L: int,
    alpha: float
) -> Tuple[List[int], int]:
    n = len(processing_times)

    # 1: T ← T0
    T = T0

    # 2: π ← InitSolution()
    pi = list(range(n))
    random.shuffle(pi)
    pi_cost = calculate_cmax(pi, processing_times)

    # π∗ ← π
    pi_star = pi.copy()
    pi_star_cost = pi_cost

    # 3: while T > Tend do
    while T > Tend:
        # 4: for k = 1 to L do
        for _ in range(L):
            # 5–6: i, j losowe indeksy
            candidate = swap_move(pi)

            # 7: πnew ← π.Move(i, j)
            candidate_cost = calculate_cmax(candidate, processing_times)

            # 8: if Calculate(πnew) > Calculate(π) then
            delta = pi_cost - candidate_cost
            if delta < 0:
                # 9–10: zaakceptuj z prawdopodobieństwem
                r = random.random()
                if r < math.exp(delta / T):
                    pi = candidate
                    pi_cost = candidate_cost
            else:
                # lepsze rozwiązanie – zaakceptuj
                pi = candidate
                pi_cost = candidate_cost

            # 14: if Calculate(π) < Calculate(π∗) then
            if pi_cost < pi_star_cost:
                pi_star = pi.copy()
                pi_star_cost = pi_cost

        # 18: T ← ReduceTemperature(T)
        T *= alpha  # geometric cooling

    # 19: return
    return pi_star, pi_star_cost
