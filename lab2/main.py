from RandomNumberGenerator import RandomNumberGenerator
from bf import brute_force
from helpers import calculate_cmax, generate_instance

from johnson import johnson
from bnb import branch_and_bound

if __name__ == "__main__":
    n = 8  # liczba zadan
    m = 2   # liczba maszyn
    seed = 5

    instance = generate_instance(n, m, seed)

    # permutacja naturalna
    permutacja = list(range(n))
    cmax, S, C = calculate_cmax(instance, permutacja)

    print("\n === Permutacja naturalna ===\n")
    print(f"Permutacja: {[i+1 for i in permutacja]}")

    print("\nMacierz S (czasy rozpoczecia):")
    for row in S:
        print(row)

    print("\nMacierz C (czasy zakonczenia):")
    for row in C:
        print(row)

    print(f"Cmax: {cmax}")

    # Johnson
    print("\n === Algorytm Johnsona ===\n")
    perm_johnson = johnson(instance)
    cmax_johnson, S_j, C_j = calculate_cmax(instance, perm_johnson)

    print("Permutacja (Johnson):", [i+1 for i in perm_johnson])
    print("\nMacierz S (Johnson):")
    for row in S_j:
        print(row)

    print("\nMacierz C (Johnson):")
    for row in C_j:
        print(row)

    print("Cmax (Johnson):", cmax_johnson)

    # BF
    print("\n === Algorytm Brute Force ===\n")
    perm_bf, cmax_bf = brute_force(instance)
    print("Najlepsza permutacja (BF):", [i+1 for i in perm_bf])
    print("Najlepsze Cmax (BF):", cmax_bf)

    # BnB
    print("\n === Algorytm Branch and Bound ===\n")
    perm_bnb, cmax_bnb = branch_and_bound(instance)
    print("Najlepsza permutacja (BnB):", [i+1 for i in perm_bnb])
    print("Najlepsze Cmax (BnB):", cmax_bnb)
