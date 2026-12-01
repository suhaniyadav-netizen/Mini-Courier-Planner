# models.py
# Defines the Parcel, CityMap, and sample data for the courier planner

import random


class Parcel:
    """Represents a single delivery package."""

    def __init__(self, parcel_id, stop_name, weight, priority_score, hours_left):
        self.parcel_id = parcel_id            # Package ID (e.g., "P101")
        self.stop_name = stop_name            # Delivery location name
        self.weight = int(weight)             # Weight in kg
        self.priority_score = int(priority_score)  # Importance / value score
        self.hours_left = int(hours_left)     # Hours left before deadline

    def __repr__(self):
        return (
            f"Parcel({self.parcel_id} -> {self.stop_name} | "
            f"Weight: {self.weight}kg, Priority: {self.priority_score}, Due in: {self.hours_left}h)"
        )


class CityMap:
    """Stores delivery stops and the road distances between them."""

    def __init__(self):
        # Dictionary mapping each stop to a list of (connected_stop, distance_km)
        self.roads = {}

    def add_stop(self, stop_name):
        if stop_name not in self.roads:
            self.roads[stop_name] = []

    def add_road(self, first_stop, second_stop, distance_km):
        self.add_stop(first_stop)
        self.add_stop(second_stop)
        self.roads[first_stop].append((second_stop, distance_km))
        self.roads[second_stop].append((first_stop, distance_km))

    def get_all_stops(self):
        return list(self.roads.keys())

    def show_map(self):
        print("\n--- City Road Map ---")
        for stop, neighbors in self.roads.items():
            links = ", ".join([f"{place} ({dist} km)" for place, dist in neighbors])
            print(f"  {stop:12s} -> {links}")


def load_sample_data():
    """Returns a small, easy-to-follow dataset for testing and viva walkthroughs."""
    city_map = CityMap()
    road_list = [
        ("Depot", "Sector_14", 4),
        ("Depot", "Cyber_Hub", 8),
        ("Depot", "Sohna_Road", 10),
        ("Sector_14", "Cyber_Hub", 3),
        ("Sector_14", "MG_Road", 5),
        ("Cyber_Hub", "MG_Road", 2),
        ("Cyber_Hub", "Golf_Course", 6),
        ("MG_Road", "Golf_Course", 4),
        ("MG_Road", "Sohna_Road", 7),
        ("Golf_Course", "Sohna_Road", 5),
    ]
    for first_stop, second_stop, distance_km in road_list:
        city_map.add_road(first_stop, second_stop, distance_km)

    parcels = [
        Parcel("P101", "Sector_14",   weight=4, priority_score=40, hours_left=3),
        Parcel("P102", "Cyber_Hub",   weight=6, priority_score=70, hours_left=2),
        Parcel("P103", "MG_Road",     weight=5, priority_score=50, hours_left=5),
        Parcel("P104", "Golf_Course", weight=3, priority_score=45, hours_left=1),
        Parcel("P105", "Sohna_Road",  weight=7, priority_score=80, hours_left=4),
        Parcel("P106", "Cyber_Hub",   weight=2, priority_score=25, hours_left=2),
        Parcel("P107", "Sector_14",   weight=4, priority_score=35, hours_left=6),
    ]

    max_truck_weight = 15
    return city_map, parcels, max_truck_weight


def create_random_data(total_parcels, total_stops, seed=42):
    """Creates random test data of any size for speed testing."""
    random.seed(seed)
    city_map = CityMap()
    stops = ["Depot"] + [f"Area_{i}" for i in range(1, total_stops)]

    # Connect all stops in a chain so every stop is reachable
    for i in range(len(stops) - 1):
        distance = random.randint(2, 15)
        city_map.add_road(stops[i], stops[i + 1], distance)

    # Add extra connecting roads
    extra_roads = total_stops * 2
    for _ in range(extra_roads):
        stop_a = random.choice(stops)
        stop_b = random.choice(stops)
        if stop_a != stop_b:
            city_map.add_road(stop_a, stop_b, random.randint(2, 20))

    parcels = []
    customer_stops = stops[1:]
    for i in range(1, total_parcels + 1):
        parcel = Parcel(
            parcel_id=f"P{i:04d}",
            stop_name=random.choice(customer_stops),
            weight=random.randint(1, 10),
            priority_score=random.randint(10, 100),
            hours_left=random.randint(1, 24),
        )
        parcels.append(parcel)

    max_truck_weight = max(20, total_parcels * 2)
    return city_map, parcels, max_truck_weight