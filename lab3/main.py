from helpers import generate_instance
from greedy   import greedy_edd
from bf import brute_force_twt
from dynamic_programming import dynamic_programming

if __name__ == "__main__":
    n, seed = 6, 1
    inst = generate_instance(n, seed)          # lista (p, w, d)
    p, w, d = zip(*inst)                       # rozpakowanie na 3 listy

    perm_g, F_g = greedy_edd(p, w, d)
    perm_b, F_b = brute_force_twt(p, w, d)

    print("Greedy EDD :", perm_g, "F =", F_g)
    print("Brute force:", perm_b, "F =", F_b)

    min_cost = dynamic_programming(inst)
    print(f"\nMinimal total weighted tardiness: {min_cost}")
