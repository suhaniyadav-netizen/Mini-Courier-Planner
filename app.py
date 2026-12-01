# app.py
# Main program for the Mini-Courier Planner

from models import load_sample_data
from packing import sort_parcels, fill_truck, show_dp_table
from routing import make_delivery_route
from speed_test import run_speed_tests


def start_planner():
    print("=========================================================================")
    print("                          MINI-COURIER PLANNER                           ")
    print("=========================================================================")

    # 1. Load map and incoming parcels
    city_map, incoming_parcels, max_truck_weight = load_sample_data()
    city_map.show_map()

    print(f"\nTruck Weight Limit: {max_truck_weight} kg")
    print("\n--- Incoming Parcels ---")
    for parcel in incoming_parcels:
        print(" ", parcel)

    # 2. Sort parcels by deadline and priority
    sorted_parcels = sort_parcels(incoming_parcels)
    print("\n--- Step 1: Sorted Parcels (Most Urgent First) ---")
    for position, parcel in enumerate(sorted_parcels, start=1):
        print(f"  #{position}: {parcel}")

    # 3. Choose the best combination of parcels that fits in the truck
    best_score, loaded_parcels, left_behind, dp_table = fill_truck(
        sorted_parcels, max_truck_weight
    )
    show_dp_table(dp_table, sorted_parcels, max_truck_weight)

    used_weight = sum(parcel.weight for parcel in loaded_parcels)
    print("\n--- Step 2: Final Truck Loading Plan ---")
    print(f"  Total Priority Score : {best_score}")
    print(f"  Truck Weight Used    : {used_weight} / {max_truck_weight} kg")
    print("  Loaded Parcels       :")
    for parcel in loaded_parcels:
        print(f"    [LOADED] {parcel}")

    print("  Left Behind (Next Trip):")
    for parcel in left_behind:
        print(f"    [WAIT]   {parcel}")

    # 4. Find shortest distances and plan the delivery route
    stop_order, total_km, trip_legs, depot_distances = make_delivery_route(
        city_map, loaded_parcels, home_depot="Depot"
    )

    print("\n--- Step 3: Shortest Distances from Depot (Dijkstra) ---")
    for stop, dist in depot_distances.items():
        print(f"  Depot -> {stop:12s} : {dist} km")

    print("\n--- Step 4: Delivery Route Plan (Nearest-Neighbor TSP) ---")
    print("  Stop Order :", " -> ".join(stop_order))
    print("  Trip Legs  :")
    for leg_num, (from_stop, to_stop, dist, road_steps) in enumerate(trip_legs, start=1):
        road_path = " -> ".join(road_steps)
        print(f"    Leg {leg_num}: {from_stop} to {to_stop} ({dist} km) | Via: [{road_path}]")
    print(f"  Total Trip Distance : {total_km} km")


if __name__ == "__main__":
    start_planner()
    run_speed_tests(make_chart=True)