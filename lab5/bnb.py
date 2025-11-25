from utils import calculate_cmax


def branch_and_bound(processing_times):
    n = len(processing_times)
    m = len(processing_times[0])
    best_cmax = float('inf')
    best_perm = []

    def bound(partial_perm, remaining_tasks):
        if not partial_perm:
            return 0
        _, _, C = calculate_cmax(partial_perm, processing_times, return_matrix=True)
        cmax_partial = C[m - 1][len(partial_perm) - 1]
        remaining_sum = sum(processing_times[j][m - 1] for j in remaining_tasks)
        return cmax_partial + remaining_sum

    def bnb(partial_perm, remaining_tasks):
        nonlocal best_cmax, best_perm

        if not remaining_tasks:
            cmax, _, _ = calculate_cmax(partial_perm, processing_times, return_matrix=True)
            if cmax < best_cmax:
                best_cmax = cmax
                best_perm = partial_perm.copy()
        else:
            lb = bound(partial_perm, remaining_tasks)
            if lb < best_cmax:
                for j in remaining_tasks:
                    new_perm = partial_perm + [j]
                    new_remaining = remaining_tasks.copy()
                    new_remaining.remove(j)
                    bnb(new_perm, new_remaining)

    bnb([], list(range(n)))
    return best_perm, best_cmax
