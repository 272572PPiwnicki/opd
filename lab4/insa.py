from helpers import compute_Cmax_for_machine_queues
from collections import defaultdict

def insa(ops, m):
    """
    INSA dla J||Cmax: zwraca permutacje operacji osobno dla każdej maszyny.
    """
    machine_queues = {i: [] for i in range(1, m + 1)}  # kolejki per maszyna
    scheduled_ops = []  # operacje już przypisane (kolejność wstawiania)

    job_sums = defaultdict(int)
    for op in ops:
        job_sums[op["job_id"]] += op["processing_time"]

    order = sorted(
        range(len(ops)),
        key=lambda i: (ops[i]['op_id'], job_sums[ops[i]['job_id']])
    )


    for op_idx in order:
        op = ops[op_idx]
        machine = op['machine']
        best_cmax = None
        best_position = None

        # przetestuj wszystkie możliwe miejsca wstawienia w kolejce maszyny
        queue = machine_queues[machine]
        for pos in range(len(queue) + 1):
            temp_queues = {k: list(v) for k, v in machine_queues.items()}
            temp_queues[machine] = queue[:pos] + [op_idx] + queue[pos:]
            cmax = compute_Cmax_for_machine_queues(ops, temp_queues)

            if best_cmax is None or cmax < best_cmax:
                best_cmax = cmax
                best_position = pos

        # wstaw operację do najlepszego miejsca
        machine_queues[machine].insert(best_position, op_idx)
        scheduled_ops.append(op_idx)

    return machine_queues
