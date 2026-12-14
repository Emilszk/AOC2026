# Advent of Code 2026 – Python

Rozwiązania wszystkich 12 dni (obie części) [Advent of Code 2026](https://adventofcode.com/2026).

## Uruchomienie

```bash
pip install -r requirements.txt
# zapisz swoje dane jako inputs/day01.txt ... inputs/day12.txt
python run_all.py          # wszystkie dni
python day07.py            # jeden dzień (inputs/day07.txt)
python day07.py plik.txt   # jeden dzień, inny plik
python test_examples.py    # przykłady z treści zadań
```

Dane wejściowe nie są w repozytorium: autor AoC prosi, żeby ich nie publikować.

## Krótko o rozwiązaniach

| Dzień | Część 1 | Część 2 |
|---|---|---|
| 1 Dusty Shed | 3 najczęstsze ID (`Counter`) | 3 najrzadsze ID |
| 2 Fulminating Farmland | symulacja odległości do koloru | zachłannie: zawsze najdalszy dostępny kolor |
| 3 Foggy Forest | kwadraty równoległe do osi, wiersze jako maski bitowe | kwadraty pod dowolnym kątem: dla każdego wektora boku AND czterech przesuniętych siatek (numpy) |
| 4 Perilous Pier | najmniejszy okres zgodny ze znanymi kolorami | jeden długi kod: „złe” różnice pozycji liczone FFT, potem sprawdzanie wielokrotności okresu |
| 5 Rhythmic Factory | BFS do głębokości 3 | BFS po wszystkich wartościach ≤ 9999 |
| 6 Obscured Airfield | środek siatki: równa odległość do 4 rogów | współrzędne z odległości od dwóch rogów + przekształcenie wyznaczone z punktów 1, 2, 3 |
| 7 Lava Flows | propagacja położeń | dokładna eliminacja Gaussa (ułamki) – X nie jest nigdzie zdefiniowany wprost |
| 8 Word Pass | cofanie indeksu do ziarna (bez budowania napisu) | to samo dla pozycji ~10^14 |
| 9 Peaceful Parlor | propagacja ograniczeń (arc consistency) | jedna zamknięta pętla: SAT (CaDiCaL) + leniwe odcinanie podpętli |
| 10 Icy Expanse | A* po pozycjach robotów, heurystyka = przydział węgierski | tryb broadcast: A* po stanie wspólnym, heurystyka = dokładne odległości dla par przedziałów |
| 11 Sprawling Warehouse | symulacja | przeciwobraz {2026} liczony wstecz jako zbiór rozłącznych przedziałów |
| 12 Unfathomable Workshop | fraktal 19^10 × 19^10: dla każdego typu pokoju i poziomu tylko odległości między połączonymi przejściami na brzegach | ostatnia gwiazdka za komplet |

`brute12.py` – wolne BFS po pełnej mapie dnia 12, do sprawdzania małych poziomów.
