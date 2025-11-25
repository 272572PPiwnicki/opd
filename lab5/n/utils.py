from typing import List
import random

def calculate_cmax(permutation: List[int], processing_times: List[List[int]]) -> int:
    n = len(permutation)
    m = len(processing_times[0])
    C = [[0] * n for _ in range(m)]

    # Maszyna 0
    C[0][0] = processing_times[permutation[0]][0]
    for j in range(1, n):
        C[0][j] = C[0][j - 1] + processing_times[permutation[j]][0]

    # Kolejne maszyny
    for i in range(1, m):
        C[i][0] = C[i - 1][0] + processing_times[permutation[0]][i]
        for j in range(1, n):
            C[i][j] = max(C[i - 1][j], C[i][j - 1]) + processing_times[permutation[j]][i]

    return C[m - 1][n - 1]

def swap_move(perm: List[int]) -> List[int]:
    i, j = random.sample(range(len(perm)), 2)
    new = perm.copy()
    new[i], new[j] = new[j], new[i]
    return new
