def dynamic_programming(instance):
    n = len(instance)
    performed_times = [p for (p, w, d) in instance]
    weights = [w for (p, w, d) in instance]
    due_dates = [d for (p, w, d) in instance]
    
    memory = [float('inf')] * (2 ** n)
    memory[0] = 0  # Koszt pustego zbioru = 0

    # Precompute sums of processing times for all subsets
    processing_sums = [0] * (2 ** n)
    for subset in range(1, 2 ** n):
        last_task = (subset & -subset).bit_length() - 1
        subset_without_last = subset ^ (1 << last_task)
        processing_sums[subset] = processing_sums[subset_without_last] + performed_times[last_task]

    # Main dynamic programming loop
    for subset in range(1, 2 ** n):
        for j in range(n):
            if (subset & (1 << j)) != 0:  # if task j is in subset
                prev_subset = subset ^ (1 << j)
                completion_time = processing_sums[subset]
                tardiness = max(completion_time - due_dates[j], 0)
                cost = memory[prev_subset] + weights[j] * tardiness
                memory[subset] = min(memory[subset], cost)
    
    # Result for the full set
    return memory[(2 ** n) - 1]
