from RandomNumberGenerator import RandomNumberGenerator


def generate_instance(n, m, seed):
    rng = RandomNumberGenerator(seed)
    processing_times = [[0 for _ in range(m)] for _ in range(n)]

    for j in range(n):  # zadania
        for i in range(m):  # maszyny
            processing_times[j][i] = rng.nextInt(1, 29)
    
    return processing_times


def calculate_cmax(processing_times, permutation):
    n = len(permutation)
    m = len(processing_times[0])

    S = [[0] * n for _ in range(m)]  # macierz startow
    C = [[0] * n for _ in range(m)]  # macierz zakonczen

    for j in range(n):
        task = permutation[j]
        for i in range(m):
            if i == 0 and j == 0:
                S[i][j] = 0
            elif i == 0:
                S[i][j] = C[i][j - 1]
            elif j == 0:
                S[i][j] = C[i - 1][j]
            else:
                S[i][j] = max(C[i - 1][j], C[i][j - 1])
            C[i][j] = S[i][j] + processing_times[task][i]

    cmax = C[m - 1][n - 1]
    return cmax, S, C
