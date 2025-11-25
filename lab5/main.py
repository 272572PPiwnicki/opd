from typing import List
from RandomNumberGenerator import RandomNumberGenerator
from simulated_annealing import simulated_annealing
from tabu_search import tabu_search
from brute_force import brute_force
from bnb import branch_and_bound


def generate_instance(n: int, m: int, low: int, high: int, rng) -> List[List[int]]:
    instance = []
    for _ in range(n):
        row = []
        for _ in range(m):
            row.append(rng.nextInt(low, high))
        instance.append(row)
    return instance


def main():

    n = 9  # liczba zadan
    m = 4  # liczba maszyn
    seed = 17  # ziarno

    rng = RandomNumberGenerator(seedValue=seed)
 
    instance = generate_instance(n, m, low=1, high=30, rng=rng)


    # Brute Force - do 10 bo za długo działa
    if n <= 10:
        best_perm_bf, best_cmax_bf = brute_force(instance)
        print("\n--- Brute Force ---")
        print("Najlepsza permutacja (BF):", best_perm_bf)
        print("Najlepszy Cmax (BF):", best_cmax_bf)
    else:
        print("\nBF pominiety")


    # BnB - do 12 bo za długo działa
    if n <= 12:
        best_perm_bnb, best_cmax_bnb = branch_and_bound(instance)
        print("\n--- Branch and Bound ---")
        print("Najlepsza permutacja (BnB):", best_perm_bnb)
        print("Najlepszy Cmax (BnB):", best_cmax_bnb)
    else:
        print("\nBNB pominiety")

    
    # SA    
    T0 = 1000.0
    Tend = 1e-3
    L = 100
    alpha = 0.95

    best_perm_sa, best_cmax_sa = simulated_annealing(
        processing_times=instance,
        T0=T0,
        Tend=Tend,
        L=L,
        alpha=alpha,
        rng=rng
    )

    print("\n--- Simulated Annealing ---")
    print("Najlepsza permutacja (SA):", best_perm_sa)
    print("Najlepszy Cmax (SA):", best_cmax_sa)
    

    # Tabu Search   
    it_limit = 500     # liczba iteracji Tabu Search
    kadencja = 7       # przykładowa długość tabu
    
    best_perm_tabu, best_cmax_tabu = tabu_search(
        processing_times=instance,
        it_limit=it_limit,
        kadencja=kadencja,
        seed=seed  
    )

    print("\n--- Tabu Search ---")
    print("Iteracji (Tabu):", it_limit, "Kadencja:", kadencja)
    print("Najlepsza permutacja (Tabu):", best_perm_tabu)
    print("Najlepszy Cmax (Tabu):", best_cmax_tabu)


if __name__ == "__main__":
    main()
