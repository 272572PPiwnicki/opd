from helpers import generate_instance, calculate_F

def greedy_edd(p, w, d):
    """
    Sortuje zadania po rosnącym d_j (Earliest Due Date).
    Zwraca (permutacja, F).
    """
    perm = tuple(sorted(range(len(p)), key=lambda j: d[j]))
    F    = calculate_F(p, w, d, perm)
    return perm, F
