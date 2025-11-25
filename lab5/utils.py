from typing import List

def calculate_cmax(permutation: List[int], processing_times: List[List[int]], return_matrix: bool = False):
    n = len(permutation)
    m = len(processing_times[0])
    C = [[0] * n for _ in range(m)]

    C[0][0] = processing_times[permutation[0]][0]
    for j in range(1, n):
        C[0][j] = C[0][j - 1] + processing_times[permutation[j]][0]

    for i in range(1, m):
        C[i][0] = C[i - 1][0] + processing_times[permutation[0]][i]
        for j in range(1, n):
            C[i][j] = max(C[i - 1][j], C[i][j - 1]) + processing_times[permutation[j]][i]

    if return_matrix:
        return C[m - 1][n - 1], permutation, C
    else:
        return C[m - 1][n - 1]


def swap_move(perm: List[int], i: int, j: int) -> List[int]:
    new_perm = perm.copy()
    new_perm[i], new_perm[j] = new_perm[j], new_perm[i]
    return new_perm
