import math
from typing import List, Tuple
from RandomNumberGenerator import RandomNumberGenerator
from utils import calculate_cmax, swap_move


def tabu_search(
    processing_times: List[List[int]],
    it_limit: int,
    kadencja: int,
    seed: int = 12345
) -> Tuple[List[int], int]:
    """
    Tabu Search dla problemu FP||Cmax (flow-shop permutacyjny).    
    Parametry:
    - processing_times : macierz n x m czasów przetwarzania (processing_times[i][j] = czas zadania i na maszynie j).
    - it_limit         : maksymalna liczba iteracji głównej pętli Tabu Search.
    - kadencja         : długość „łuku tabu” (ile iteracji zakaz pozostaje aktywny).
    - seed             : ziarno dla RandomNumberGenerator.          
    Zwraca:
    - best_perm : najlepsza permutacja znaleziona przez Tabu Search
    - best_cost : odpowiadające jej Cmax
    """

    n = len(processing_times)    
    rng = RandomNumberGenerator(seedValue=seed)

    # 1) Pi: początkowa losowa permutacja {0,1,...,n-1} (Fisher–Yates)
    pi = list(range(n))
    for k in range(n - 1, 0, -1):
        j = rng.nextInt(0, k)
        pi[k], pi[j] = pi[j], pi[k]

    # Koszt początkowej permutacji
    pi_cost = calculate_cmax(pi, processing_times)

    # Najlepsze globalne rozwiązanie (π*, C*)
    pi_star = pi.copy()
    pi_star_cost = pi_cost

    # 2) Inicjalizacja tabuList: macierz n×n, wypełniona zerami
    #    tabuList[j][k] będzie przechowywać iterację, do której ruch (j,k) jest tabu (zakazany)
    #    Jeżeli tabuList[j][k] >= it, ruch jest zabroniony; gdy tabuList[j][k] < it, ruch jest dozwolony.
    tabuList = [[0] * n for _ in range(n)]

    # 3) Główna pętla Tabu Search
    for it in range(1, it_limit + 1):
        best_cand_cost = math.inf
        best_j, best_k = -1, -1

        # 3a) Przeszukiwanie wszystkich ruchów (j < k)
        for j in range(n - 1):
            for k in range(j + 1, n):
                # Jeśli ruch (j,k) jest obecnie tabu i NIE łamiemy aspiracji, pomijamy
                # Jeżeli candidate_cost < best_global, możemy przełamać tabu
                # sprawdzamy, czy tabuList[j][k] < it (czyli już „wyszło” z tabu)
                if tabuList[j][k] >= it:
                    # ruch nadal tabu – możemy go rozważyć tylko, jeśli
                    # candidate będzie lepszy od najlepszej wartości globalnej (czyli aspiracja)
                    # obliczamy kandydata tylko gdy mamy szansę łamać tabu poprzez aspirację
                    candidate = swap_move(pi, j, k)
                    candidate_cost = calculate_cmax(candidate, processing_times)
                    if candidate_cost < pi_star_cost:
                        # Bierzemy go pod uwagę (łamiemy tabu z aspiracją)
                        if candidate_cost < best_cand_cost:
                            best_cand_cost = candidate_cost
                            best_j, best_k = j, k
                    # jeśli nie łamiemy aspiracji (candidate_cost >= pi_star_cost), to nie rozważamy
                else:
                    # ruch dozwolony (nie jest tabu) – policz koszt i ewentualnie oznacz jako najlepszy kandydat
                    candidate = swap_move(pi, j, k)
                    candidate_cost = calculate_cmax(candidate, processing_times)
                    if candidate_cost < best_cand_cost:
                        best_cand_cost = candidate_cost
                        best_j, best_k = j, k

        # 3b) Po przejściu wszystkich par (j,k) mamy najlepszy dozwolony ruch (best_j, best_k)
        #     Jeśli nie znaleziono żadnego ruchu (teoretycznie nie powinno się zdarzyć, bo zawsze
        #     jest asercja aspiracji, ale dodajmy check bezpieczeństwa):
        if best_j < 0 or best_k < 0:
            # Brak legalnego ruchu – wychodzimy z pętli
            break

        # 3c) Wykonujemy ruch
        pi = swap_move(pi, best_j, best_k)
        pi_cost = best_cand_cost

        # 3d) Ustawiamy tabu dla tego ruchu: zabronione do it + kadencja
        tabuList[best_j][best_k] = it + kadencja
        tabuList[best_k][best_j] = it + kadencja  # symetria

        # 3e) Asercja aspiracji już uwzględniona podczas wyboru; teraz aktualizujemy najlepsze globalne
        if pi_cost < pi_star_cost:
            pi_star = pi.copy()
            pi_star_cost = pi_cost

    # zwracamy najlepszą permutację i jej Cmax
    return pi_star, pi_star_cost
