# main.py
import random
from typing import List
from simulated_annealing import simulated_annealing

def generate_instance(n: int, m: int, low: int, high: int, seed: int) -> List[List[int]]:
    random.seed(seed)
    return [[random.randint(low, high) for _ in range(m)] for _ in range(n)]

def main():
    n = 50  # liczba zadań
    m = 5   # liczba maszyn
    seed = 123
    instance = generate_instance(n, m, 1, 30, seed)

    T0 = 1000.0
    Tend = 1e-3
    L = 100
    alpha = 0.95

    best_perm, best_cmax = simulated_annealing(instance, T0, Tend, L, alpha)

    print("\n--- Wynik SA ---")
    print("Najlepsza permutacja:", best_perm)
    print("Najlepszy Cmax:", best_cmax)

if __name__ == "__main__":
    main()
