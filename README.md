# Mini-Courier Planner

**Course:** Design & Analysis of Algorithms (`ETCCDA302`)  
**Programme:** B.Tech Computer Science & Engineering (Cyber Security)  
**Faculty:** Dr. Shweta Agarwal  
**Institution:** K.R. Mangalam University, Gurugram, Haryana  

---

## 1. Problem Statement & Objective

Courier and logistics systems must balance strict vehicle weight limits, varying customer delivery deadlines, and complex road networks. **Mini-Courier Planner** is an integrated Python prototype that combines four core algorithmic paradigms—**Divide & Conquer (Merge Sort)**, **Dynamic Programming (0/1 Knapsack)**, **Greedy Graph Search (Dijkstra's Algorithm)**, and **Approximation Algorithms (Nearest-Neighbor TSP)**—into a single automated dispatch pipeline.

Given a set of incoming parcels and a weighted city road graph, the system:
1. Prioritizes incoming parcels by delivery deadline and priority score.
2. Selects the optimal combination of parcels that fits inside a delivery vehicle's maximum weight capacity.
3. Computes exact shortest road paths between the depot and required customer drop-off stops.
4. Generates an efficient round-trip delivery sequence starting and ending at the `Depot`.
5. Benchmarks execution times across small, medium, and large datasets and plots a runtime comparison chart.

---

## 2. Project Directory Structure

```text
courier_planner/
├── app.py                   # Entry point executing the full planner workflow and speed tests
├── models.py                # Parcel and CityMap data structures + sample & random dataset generators
├── packing.py               # Merge Sort prioritization and 0/1 Knapsack truck loading + DP table display
├── routing.py               # Dijkstra's shortest path solver and Nearest-Neighbor TSP route planner
├── speed_test.py            # Multi-scale performance benchmarking and matplotlib runtime chart generator
├── runtime_comparison.png   # Auto-generated runtime comparison graph across dataset sizes
├── screenshots/             # Terminal execution screenshots of running app.py
│   ├── execution_output_1.png
│   └── execution_output_2.png
└── README.md                # Complete project documentation, sample trace, and viva guide
```

---

## 3. System Architecture & Workflow

```text
┌───────────────────┐     ┌───────────────────┐     ┌───────────────────────┐     ┌──────────────────────┐     ┌────────────────────────┐
│  Incoming Parcels │ ──► │    Merge Sort     │ ──► │   0/1 Knapsack DP     │ ──► │ Dijkstra's Algorithm │ ──► │  Nearest-Neighbor TSP  │
│   & City Map      │     │ (Urgency Ranking) │     │ (Optimal Truck Load)  │     │  (Shortest Paths)    │     │  (Ordered Route Tour)  │
└───────────────────┘     └───────────────────┘     └───────────────────────┘     └──────────────────────┘     └────────────────────────┘
      Phase 1                   Phase 2A                    Phase 2B                      Phase 3A                     Phase 3B
```

---

## 4. Phase-by-Phase Implementation Details

### Phase 1: Courier Problem Design & Data Structures (`models.py`)
* **`Parcel` Class:** Models each package with five attributes:
  * `parcel_id` (`str`): Unique identifier (e.g., `"P101"`).
  * `stop_name` (`str`): Destination node on the city map (e.g., `"Sector_14"`).
  * `weight` (`int`): Weight in kilograms (integer values allow exact indexing into the DP table).
  * `priority_score` (`int`): Importance or revenue value of delivering the package.
  * `hours_left` (`int`): Remaining deadline window in hours (smaller means more urgent).
* **`CityMap` Class:** Represents the delivery network as an undirected weighted graph using an **Adjacency List** (`dict` mapping each location to a list of `(neighbor_stop, distance_km)` tuples).
  * *Why Adjacency List?* City road networks are sparse ($E \ll V^2$). An adjacency list uses $O(V + E)$ space instead of $O(V^2)$ for an adjacency matrix, and scanning connected roads from any stop takes $O(\text{degree}(v))$ time.
* **Dataset Generators:**
  * `load_sample_data()`: Creates a 6-stop, 10-road network (`Depot`, `Sector_14`, `Cyber_Hub`, `MG_Road`, `Golf_Course`, `Sohna_Road`) with 7 parcels and a `15 kg` truck limit for step-by-step verification.
  * `create_random_data(total_parcels, total_stops)`: Generates connected random graphs and synthetic parcel manifests of arbitrary scale for Phase 4 performance testing.

### Phase 2: Package Prioritization & Truck Loading (`packing.py`)
* **Step 2A — Urgency Sorting via Merge Sort (`sort_parcels`):**
  * Recursively splits the parcel list into halves and merges them using two comparison keys:
    1. Fewer `hours_left` (earliest deadline first).
    2. Higher `priority_score` first when two parcels have identical deadlines.
  * *Why Merge Sort?* Guarantees $O(n \log n)$ worst-case time complexity (unlike Quick Sort's $O(n^2)$ worst case) and is a **stable** sorting algorithm.
* **Step 2B — Optimal Box Filling via 0/1 Knapsack DP (`fill_truck`):**
  * Each parcel is an indivisible unit (`1` = load onto truck, `0` = defer to next trip).
  * Builds a 2D bottom-up table `table[row][cap]` of dimensions $(n + 1) \times (W + 1)$ using the recurrence:
    $$\text{table}[i][w] = \begin{cases} \max\big(\text{score}_i + \text{table}[i-1][w - \text{weight}_i],\ \text{table}[i-1][w]\big) & \text{if } \text{weight}_i \le w \\ \text{table}[i-1][w] & \text{otherwise} \end{cases}$$
  * Backtracks from `table[n][W]` to `table[0][0]` to extract `loaded_parcels` and `left_behind_parcels`, and prints the complete DP matrix using `show_dp_table()`.

### Phase 3: Shortest Paths & Route Planning (`routing.py`)
* **Step 3A — Shortest Path Computation via Dijkstra’s Algorithm (`find_shortest_paths`):**
  * Extracts the unique delivery stops required by `loaded_parcels` alongside `Depot`.
  * Computes shortest road distances (`distance_table`) and predecessor trees (`path_table`) between every pair of stops so indirect shortcuts through intermediate intersections are discovered automatically.
* **Step 3B — Delivery Tour via Nearest-Neighbor TSP (`make_delivery_route`):**
  * Begins at `Depot`, repeatedly moves to the closest unvisited delivery stop based on Dijkstra's shortest-path distances, records the exact road-by-road path (`get_road_steps`), and returns to `Depot` after the final drop-off.
  * *Why Nearest-Neighbor Approximation?* Exact Travelling Salesperson Problem (TSP) optimization is NP-hard and requires $O(k!)$ time. Nearest-Neighbor runs in $O(k^2)$ time (for $k$ stops) and produces near-optimal routes in milliseconds.

### Phase 4: Performance Testing & Optimization Analysis (`speed_test.py`)
`run_speed_tests()` benchmarks all three stages across four dataset sizes (`Small`, `Medium`, `Large`, `Extra Large`) using `time.perf_counter()` and saves `runtime_comparison.png`.

| Stage / Algorithm | Time Complexity | Space Complexity | Bottleneck & Future Optimization |
| :--- | :--- | :--- | :--- |
| **Merge Sort** | $O(n \log n)$ | $O(n)$ | Fast even at 1,500+ parcels. *Optimization:* Switch to Insertion Sort for tiny subarrays ($n \le 16$) to reduce recursive call overhead. |
| **0/1 Knapsack DP** | $O(n \cdot W)$ | $O(n \cdot W)$ | Pseudo-polynomial in capacity $W$; dominates runtime when both $n$ and $W$ grow large. *Optimization:* Compress the DP table to a **1D rolling array** of size $O(W)$ or apply Branch-and-Bound for high-capacity vehicles. |
| **Dijkstra’s Algorithm** | $O(V^2 + E)$ per stop | $O(V)$ | Uses a linear scan to pick the minimum-distance unvisited node. *Optimization:* Upgrade to a binary min-heap (`heapq`) to achieve $O((V + E) \log V)$ on large city road graphs. |
| **Nearest-Neighbor TSP** | $O(k^2)$ | $O(k)$ | Greedy nearest-stop selection can occasionally cause crossing legs. *Optimization:* Add a **2-opt local search** swap pass after initial tour construction to shorten total distance. |

### Phase 5: Documentation & Submission Artifacts
* Complete modular Python source files (`app.py`, `models.py`, `packing.py`, `routing.py`, `speed_test.py`).
* Auto-generated performance graph (`runtime_comparison.png`).
* Comprehensive `README.md` with architecture diagrams, full trace outputs, complexity tables, and viva Q&A notes.

---

## 5. Setup & Execution Guide

### Prerequisites
* **Python 3.8 or higher**
* **`matplotlib`** (required only to generate `runtime_comparison.png`)

### Running the Project
1. Navigate into the `courier_planner` folder:
   ```bash
   cd courier_planner
   ```
2. Install `matplotlib` (if not already installed):
   ```bash
   pip install matplotlib
   ```
3. Run the main application:
   ```bash
   python app.py
   ```

---

## 6. Complete Sample Execution Trace (Default Dataset)

Running `python app.py` executes the default `15 kg` truck scenario (7 parcels across 6 city locations) followed by the multi-scale speed test:

### A. Sorted Parcels (After Merge Sort)
1. `P104` -> `Golf_Course` | Weight: `3kg`, Priority: `45`, Due in: `1h`
2. `P102` -> `Cyber_Hub` | Weight: `6kg`, Priority: `70`, Due in: `2h`
3. `P106` -> `Cyber_Hub` | Weight: `2kg`, Priority: `25`, Due in: `2h`
4. `P101` -> `Sector_14` | Weight: `4kg`, Priority: `40`, Due in: `3h`
5. `P105` -> `Sohna_Road` | Weight: `7kg`, Priority: `80`, Due in: `4h`
6. `P103` -> `MG_Road` | Weight: `5kg`, Priority: `50`, Due in: `5h`
7. `P107` -> `Sector_14` | Weight: `4kg`, Priority: `35`, Due in: `6h`

### B. 0/1 Knapsack DP Table (`Capacity = 0..15 kg`)

```text
Parcel \ Weight |   0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
---------------------------------------------------------------------------------
Empty           |   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0   0
P104(3kg,45pt)  |   0   0   0  45  45  45  45  45  45  45  45  45  45  45  45  45
P102(6kg,70pt)  |   0   0   0  45  45  45  70  70  70 115 115 115 115 115 115 115
P106(2kg,25pt)  |   0   0  25  45  45  70  70  70  95 115 115 140 140 140 140 140
P101(4kg,40pt)  |   0   0  25  45  45  70  70  85  95 115 115 140 140 155 155 180
P105(7kg,80pt)  |   0   0  25  45  45  70  70  85  95 115 125 140 150 155 165 180
P103(5kg,50pt)  |   0   0  25  45  45  70  70  85  95 115 125 140 150 155 165 180
P107(4kg,35pt)  |   0   0  25  45  45  70  70  85  95 115 125 140 150 155 165 180
```

### C. Final Truck Loading Plan
* **Maximum Priority Score Achieved:** `180`
* **Truck Weight Used:** `15 / 15 kg`
* **Loaded Parcels:** `P104` (`3 kg`), `P102` (`6 kg`), `P106` (`2 kg`), `P101` (`4 kg`)
* **Left Behind (Next Trip):** `P105` (`7 kg`), `P103` (`5 kg`), `P107` (`4 kg`)

### D. Dijkstra Shortest Distances from Depot
* `Depot -> Depot`: `0 km`
* `Depot -> Sector_14`: `4 km`
* `Depot -> Cyber_Hub`: `7 km` (via `Depot -> Sector_14 -> Cyber_Hub`, shorter than direct `8 km` road)
* `Depot -> MG_Road`: `9 km` (via `Depot -> Sector_14 -> Cyber_Hub -> MG_Road`)
* `Depot -> Golf_Course`: `13 km` (via `Depot -> Sector_14 -> Cyber_Hub -> Golf_Course`)
* `Depot -> Sohna_Road`: `10 km` (via `Depot -> Sohna_Road`)

### E. Final Delivery Route (Nearest-Neighbor TSP)
* **Stop Order:** `Depot -> Sector_14 -> Cyber_Hub -> Golf_Course -> Depot`
* **Leg-by-Leg Breakdown:**
  * **Leg 1:** `Depot` to `Sector_14` (`4 km`) | Via: `[Depot -> Sector_14]`
  * **Leg 2:** `Sector_14` to `Cyber_Hub` (`3 km`) | Via: `[Sector_14 -> Cyber_Hub]`
  * **Leg 3:** `Cyber_Hub` to `Golf_Course` (`6 km`) | Via: `[Cyber_Hub -> Golf_Course]`
  * **Leg 4:** `Golf_Course` to `Depot` (`13 km`) | Via: `[Golf_Course -> Cyber_Hub -> Sector_14 -> Depot]`
* **Total Round-Trip Distance:** `26 km`

### F. Execution Output & Runtime Chart Screenshots

**Terminal Output — Part 1 (City Map, Incoming Parcels, Merge Sort & 0/1 Knapsack DP Table):**

![Execution Output Part 1](screenshots/execution_output_1.png)

**Terminal Output — Part 2 (Truck Loading Plan, Dijkstra Shortest Paths, TSP Route & Speed Test):**

![Execution Output Part 2](screenshots/execution_output_2.png)

**Runtime Comparison Chart (`runtime_comparison.png`):**

![Runtime Comparison Chart](runtime_comparison.png)

---

## 7. Viva & Demonstration Preparation Notes

1. **Why use 0/1 Knapsack instead of Fractional Knapsack?**  
   Couriers cannot split a physical box into fractions. Fractional Knapsack (Greedy by value/weight ratio) fails to guarantee the optimal integer combination, whereas 0/1 Knapsack Dynamic Programming guarantees the maximum possible priority score within the weight limit.
2. **Why sort parcels before running 0/1 Knapsack if Knapsack maximizes `priority_score`?**  
   Notice in the DP table above that two combinations (`{P104, P102, P106, P101}` and `{P102, P106, P105}`) tie at `180` points for `15 kg`. Because the parcels are sorted by `hours_left` first, earlier-deadline parcels appear in earlier rows and are favored during backtracking, while also keeping deferred parcels ranked for the next dispatch.
3. **Why run Dijkstra before Nearest-Neighbor TSP?**  
   Real city maps do not have direct roads between every pair of stops. Dijkstra computes the true shortest path across intermediate roads (for example, `Depot -> Sector_14 -> Cyber_Hub` = `7 km` instead of the direct `8 km` road) before Nearest-Neighbor chooses the next stop.
4. **Why is Nearest-Neighbor TSP an approximation algorithm?**  
   Because it makes locally greedy choices at each step without looking ahead, it runs in fast $O(k^2)$ polynomial time instead of $O(k!)$ exponential time, trading guaranteed global optimality for real-time speed.