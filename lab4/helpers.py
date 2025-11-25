from RandomNumberGenerator import RandomNumberGenerator
import math

def generate_instance(n, m, seed):
    """
    Generuje instancję problemu J||Cmax.
    Każda operacja to słownik zawierający:
      - job_id: numer zadania
      - op_id: indeks operacji w zadaniu
      - processing_time: czas przetwarzania
      - machine: numer maszyny (1..m)
    """
    rng = RandomNumberGenerator(seed)
    instance = []

    for job_id in range(n):
        num_ops = rng.nextInt(1, math.floor(m * 1.2))
        for op_id in range(num_ops):
            processing_time = rng.nextInt(1, 29)
            machine = rng.nextInt(1, m)  # maszyny od 1 do m
            instance.append({
                "job_id": job_id,
                "op_id": op_id,
                "processing_time": processing_time,
                "machine": machine
            })

    return instance


def compute_Cmax_for_machine_queues(ops, machine_queues):
    """
    Liczy Cmax na podstawie osobnych kolejek maszyn (zgodne z modelem J||Cmax).
    """
    machine_ready = dict()
    job_ready = dict()
    op_end_times = dict()

    for machine_id in machine_queues:
        for op_idx in machine_queues[machine_id]:
            op = ops[op_idx]
            job = op['job_id']
            op_id = op['op_id']
            p = op['processing_time']

            ready_m = machine_ready.get(machine_id, 0)
            ready_j = job_ready.get(job, 0)

            start_time = max(ready_m, ready_j)
            end_time = start_time + p

            machine_ready[machine_id] = end_time
            job_ready[job] = end_time
            op_end_times[op_idx] = end_time

    return max(op_end_times.values())


def print_schedule(ops, machine_queues):
    """
    Wypisuje harmonogram: start/koniec operacji na każdej maszynie oraz Cmax.
    """
    machine_ready = dict()
    job_ready = dict()
    op_times = dict()  # {op_idx: (start, end)}

    print("\nHarmonogram:")

    for machine in sorted(machine_queues.keys()):
        print(f"Maszyna {machine}:")
        for op_idx in machine_queues[machine]:
            op = ops[op_idx]
            job = op["job_id"]
            op_id = op["op_id"]
            p = op["processing_time"]

            ready_m = machine_ready.get(machine, 0)
            ready_j = job_ready.get(job, 0)

            start = max(ready_m, ready_j)
            end = start + p

            machine_ready[machine] = end
            job_ready[job] = end
            op_times[op_idx] = (start, end)

            print(f"  Zadanie {job+1}, Operacja {op_id+1}: start={start}, koniec={end}")

    cmax = max(end for start, end in op_times.values())
    print(f"\nOstateczne Cmax: {cmax}")
    return cmax
