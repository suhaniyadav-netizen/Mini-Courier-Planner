# speed_test.py
# Tests how fast each algorithm runs on small, medium, and large inputs

import time
from models import create_random_data
from packing import sort_parcels, fill_truck
from routing import make_delivery_route


def run_speed_tests(make_chart=True):
    """Times sorting, truck packing, and route planning on growing datasets."""
    test_cases = [
        ("Small",       10,   6),
        ("Medium",      100,  15),
        ("Large",       500,  30),
        ("Extra Large", 1500, 60),
    ]

    summary = []

    print("\n=========================================================================")
    print(" SPEED TEST: RUNTIME COMPARISON ACROSS DATASET SIZES")
    print("=========================================================================")
    print(
        f"{'Size':<12} | {'Parcels':<7} | {'Stops':<5} | {'Limit':<5} | "
        f"{'Sort (ms)':<10} | {'Pack (ms)':<10} | {'Route (ms)':<10} | {'Total (ms)':<10}"
    )
    print("-" * 85)

    for size_name, parcel_count, stop_count in test_cases:
        city_map, parcels, max_weight = create_random_data(parcel_count, stop_count)

        # Time sorting
        start = time.perf_counter()
        sorted_parcels = sort_parcels(parcels)
        sort_ms = (time.perf_counter() - start) * 1000

        # Time truck packing
        start = time.perf_counter()
        _, loaded_parcels, _, _ = fill_truck(sorted_parcels, max_weight)
        pack_ms = (time.perf_counter() - start) * 1000

        # Time route planning
        start = time.perf_counter()
        make_delivery_route(city_map, loaded_parcels, home_depot="Depot")
        route_ms = (time.perf_counter() - start) * 1000

        total_ms = sort_ms + pack_ms + route_ms
        summary.append((size_name, parcel_count, stop_count, sort_ms, pack_ms, route_ms, total_ms))

        print(
            f"{size_name:<12} | {parcel_count:<7d} | {stop_count:<5d} | {max_weight:<5d} | "
            f"{sort_ms:<10.3f} | {pack_ms:<10.3f} | {route_ms:<10.3f} | {total_ms:<10.3f}"
        )

    if make_chart:
        save_runtime_chart(summary)

    return summary


def save_runtime_chart(summary):
    """Saves a line chart comparing execution times."""
    try:
        import matplotlib.pyplot as plt

        x_labels = [f"{item[0]}\n({item[1]}p, {item[2]}s)" for item in summary]
        sort_times = [item[3] for item in summary]
        pack_times = [item[4] for item in summary]
        route_times = [item[5] for item in summary]

        plt.figure(figsize=(9, 5))
        plt.plot(x_labels, sort_times, marker="o", linewidth=2, label="Merge Sort")
        plt.plot(x_labels, pack_times, marker="s", linewidth=2, label="0/1 Knapsack Packing")
        plt.plot(x_labels, route_times, marker="^", linewidth=2, label="Dijkstra + Route TSP")

        plt.title("Mini-Courier Planner: Speed Comparison")
        plt.xlabel("Dataset Size (Parcels, Stops)")
        plt.ylabel("Time Taken (milliseconds)")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.legend()
        plt.tight_layout()
        plt.savefig("runtime_comparison.png", dpi=150)
        print("\n[Saved] Chart saved as 'runtime_comparison.png'")
    except ImportError:
        print("\n[Tip] Run 'pip install matplotlib' if you want to generate the chart image.")