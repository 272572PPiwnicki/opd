import heapq
import copy
from RandomNumberGenerator import RandomNumberGenerator

# Funkcja generujaca instancje problemu
def generate_instance(n, seed, x_value):
    rng = RandomNumberGenerator(seed)
    p = [rng.nextInt(1, 29) for _ in range(n)] # Czas wykonania zadania
    A = sum(p) # Suma czasow wykonania
    r = [rng.nextInt(1, A) for _ in range(n)] # Czasy przygotowania
    q = [rng.nextInt(1, x_value) for _ in range(n)] # Czasy stygniecia
    instance = list(zip(r, p, q))
    return sorted(instance) # Sortujemy po rj

# Funkcja liczaca wartosc funkcji celu Cmax dla zadanej kolejnosci zadan
def calculate_cmax(order): 
    S = [0] * len(order) # Czasy rozpoczecia
    C = [0] * len(order) # Czasy zakonczenia
    Cmax = 0
    S[0] = order[0][0]
    C[0] = S[0] + order[0][1]
    Cmax = C[0] + order[0][2]
    for j in range(1, len(order)):
        S[j] = max(order[j][0], C[j-1])
        C[j] = S[j] + order[j][1]
        Cmax = max(Cmax, C[j] + order[j][2])
    return Cmax, C

# Algorytm Schrage (bez przerwan)
def schrage(instance):
    N = sorted(instance, key=lambda x: x[0]) # Zadania nieuszeregowane, sortujemy po r
    G = [] # Zadania gotowe do realizacji
    order = [] # Kolejnosc zadan
    t = N[0][0] # Czas poczatkowy
    while G or N:
        while N and N[0][0] <= t:
            rj, pj, qj = N.pop(0)
            heapq.heappush(G, (-qj, rj, pj, qj)) # Dodajemy do kolejki z najwiekszym qj
        if G:
            _, rj, pj, qj = heapq.heappop(G)
            order.append((rj, pj, qj))
            t += pj
        else:
            t = N[0][0]
    return order, calculate_cmax(order)[0]

# Algorytm Schrage z przerwaniami
def schrage_pmtn(instance):
    N = sorted(instance, key=lambda x: x[0])
    G = []
    t = 0
    Cmax = 0
    l = (0, 0, 0)  # (pozostaly czas, czas startu, q)
    current_p = 0
    while G or N:
        while N and N[0][0] <= t:
            rj, pj, qj = N.pop(0)
            heapq.heappush(G, (-qj, rj, pj, qj))
            if current_p > 0 and qj > l[2]:
                remaining = current_p - (t - l[1])
                if remaining > 0:
                    heapq.heappush(G, (-l[2], 0, remaining, l[2]))
                current_p = 0
        if G:
            _, _, pj, qj = heapq.heappop(G)
            l = (pj, t, qj)
            current_p = pj
            next_r = N[0][0] if N else float('inf')
            exec_time = min(current_p, next_r - t)
            t += exec_time
            current_p -= exec_time
            if current_p == 0:
                Cmax = max(Cmax, t + qj)
        elif N:
            t = N[0][0]
    return Cmax

# Funkcje pomocnicze dla Carliera
def find_b(order, Cmax):
    _, C = calculate_cmax(order)
    for i in range(len(order) - 1, -1, -1):
        if Cmax == C[i] + order[i][2]:
            return i
    return None

def find_a(order, b, Cmax):
    for i in range(b + 1):
        sum_p = sum(order[j][1] for j in range(i, b + 1))
        if Cmax == order[i][0] + sum_p + order[b][2]:
            return i
    return None

def find_c(order, a, b):
    for i in range(b - 1, a - 1, -1):
        if order[i][2] < order[b][2]:
            return i
    return None

# Algorytm Carliera
def carlier(instance, UB=float('inf')):
    global best_order
    order, U = schrage(instance)
    if U < UB:
        UB = U
        best_order = order

    b = find_b(order, U)
    a = find_a(order, b, U)
    c = find_c(order, a, b)
    if c is None:
        return UB

    r_c, p_c, q_c = order[c]
    K = order[c + 1:b + 1]
    if not K:
        return UB

    r_K = min(job[0] for job in K)
    q_K = min(job[2] for job in K)
    p_K = sum(job[1] for job in K)

    old_r_c = r_c
    order[c] = (max(r_c, r_K + p_K), p_c, q_c)
    LB = schrage_pmtn(copy.deepcopy(order))
    if LB < UB:
        UB = carlier(copy.deepcopy(order), UB)
    order[c] = (old_r_c, p_c, q_c)

    old_q_c = q_c
    order[c] = (r_c, p_c, max(q_c, q_K + p_K))
    LB = schrage_pmtn(copy.deepcopy(order))
    if LB < UB:
        UB = carlier(copy.deepcopy(order), UB)
    order[c] = (r_c, p_c, old_q_c)

    return UB

def main():
    n = 6
    seed = 3
    x_value = 70 # dla n=6 i seed=3 A=70    dla n=10 i seed=17 A=162    dla n=6 i seed=7 A=82    dla n=10 i seed=7 A=152
    # dla x_value = A, Cmax zwracana przez Schrage_pmtn i Carliera jest sobie rowne JEDNAK NIE ZAWSZE

    instance = generate_instance(n, seed, x_value)
    print("Instancja:")
    for i, (r, p, q) in enumerate(instance, 1):
        print(f"zadanie {i}: r={r}, p={p}, q={q}")

    print("--- Schrage (bez przerwan) ---")
    schrage_order, schrage_cmax = schrage(instance)
    print(f"Cmax = {schrage_cmax}")
    for i, (r, p, q) in enumerate(schrage_order, 1):
        print(f"zadanie {i}: r={r}, p={p}, q={q}")

    print("--- Schrage z przerwaniami (pmtn) ---")
    schrage_pmtn_cmax = schrage_pmtn(instance)
    print(f"Cmax = {schrage_pmtn_cmax}")

    print("--- Carlier (dokladne rozwiazanie) ---")
    UB = carlier(instance)
    print(f"Optymalne Cmax = {UB}")
    print("Best order:")
    for i, (r, p, q) in enumerate(best_order, 1):
        print(f"zadanie {i}: r={r}, p={p}, q={q}")

if __name__ == "__main__":
    main()
