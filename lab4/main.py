from helpers import generate_instance, print_schedule
from insa import insa

if __name__ == "__main__":
    n = 6   # liczba zadań
    m = 3   # liczba maszyn
    seed = 123

    ops = generate_instance(n, m, seed)

    print("Wygenerowane zadania:")
    for j in range(n):
        print(f"Zadanie {j+1}:")
        for i, op in enumerate(ops):
            if op["job_id"] == j:
                print(f"  Operacja {op['op_id']+1}: maszyna={op['machine']}, czas={op['processing_time']}")

    queues = insa(ops, m)
    cmax = print_schedule(ops, queues)
