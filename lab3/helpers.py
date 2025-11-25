from RandomNumberGenerator import RandomNumberGenerator

def generate_instance(n, seed):
    rng = RandomNumberGenerator(seed)
    
    performed_times = [rng.nextInt(1, 28) for _ in range(n)]
    
    A = sum(performed_times)
    
    # A lub 29
    X = 29

    weights = [rng.nextInt(1, 8) for _ in range(n)]

    due_dates = [rng.nextInt(1, X) for _ in range(n)]
    
    # Instancja jako lista krotek
    instance = [(performed_times[i], weights[i], due_dates[i]) for i in range(n)]
    
    return instance


def calculate_F(p, w, d, perm):
    """
    Oblicza F(π) = Σ w_j * T_j  dla permutacji 'perm'.
    p, w, d – listy z indeksami 0..n-1
    """
    time  = 0
    total = 0
    for j in perm:
        time  += p[j]
        Tj     = max(time - d[j], 0)
        total += w[j] * Tj
    return total



if __name__ == "__main__":
    instance = generate_instance(n=6, seed=123)
    print("Generated instance:")
    for idx, (p, w, d) in enumerate(instance, start=1):
        print(f"Task {idx}: p={p}, w={w}, d={d}")
