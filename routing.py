# routing.py
# Finds shortest paths (Dijkstra) and builds the delivery order (Nearest-Neighbor TSP)


def find_shortest_paths(city_map, start_stop):
    """
    Runs Dijkstra's Algorithm from start_stop to find the shortest
    distance and previous stop for every location on the map.
    """
    all_stops = city_map.get_all_stops()
    shortest_dist = {stop: float("inf") for stop in all_stops}
    came_from = {stop: None for stop in all_stops}
    checked_stops = set()

    shortest_dist[start_stop] = 0

    while len(checked_stops) < len(all_stops):
        # Pick the unchecked stop with the smallest distance so far
        closest_stop = None
        smallest_distance = float("inf")

        for stop in all_stops:
            if stop not in checked_stops and shortest_dist[stop] < smallest_distance:
                smallest_distance = shortest_dist[stop]
                closest_stop = stop

        if closest_stop is None:
            break

        checked_stops.add(closest_stop)

        # Update distances to neighboring stops
        for neighbor, road_km in city_map.roads[closest_stop]:
            if neighbor not in checked_stops:
                new_distance = shortest_dist[closest_stop] + road_km
                if new_distance < shortest_dist[neighbor]:
                    shortest_dist[neighbor] = new_distance
                    came_from[neighbor] = closest_stop

    return shortest_dist, came_from


def get_road_steps(came_from, start_stop, end_stop):
    """Builds the step-by-step road path between two stops."""
    steps = []
    current = end_stop
    while current is not None:
        steps.append(current)
        if current == start_stop:
            break
        current = came_from[current]
    steps.reverse()
    return steps


def make_delivery_route(city_map, loaded_parcels, home_depot="Depot"):
    """
    Plans a round-trip delivery route starting and ending at the Depot:
      1. Uses Dijkstra to get shortest distances between required stops.
      2. Uses Nearest-Neighbor TSP to always drive to the closest remaining stop.
    """
    stops_to_visit = []
    for parcel in loaded_parcels:
        if parcel.stop_name not in stops_to_visit and parcel.stop_name != home_depot:
            stops_to_visit.append(parcel.stop_name)

    route_nodes = [home_depot] + stops_to_visit

    distance_table = {}
    path_table = {}

    for stop in route_nodes:
        dists, came_from = find_shortest_paths(city_map, stop)
        distance_table[stop] = dists
        path_table[stop] = came_from

    # Nearest-Neighbor route selection
    remaining_stops = set(stops_to_visit)
    current_stop = home_depot
    stop_order = [home_depot]
    trip_legs = []
    total_km = 0

    while remaining_stops:
        next_stop = None
        shortest_leg = float("inf")

        for candidate in remaining_stops:
            dist = distance_table[current_stop][candidate]
            if dist < shortest_leg:
                shortest_leg = dist
                next_stop = candidate

        road_steps = get_road_steps(path_table[current_stop], current_stop, next_stop)
        trip_legs.append((current_stop, next_stop, shortest_leg, road_steps))

        total_km += shortest_leg
        current_stop = next_stop
        stop_order.append(current_stop)
        remaining_stops.remove(current_stop)

    # Head back to the Depot after the last delivery
    if current_stop != home_depot:
        return_km = distance_table[current_stop][home_depot]
        return_steps = get_road_steps(path_table[current_stop], current_stop, home_depot)
        trip_legs.append((current_stop, home_depot, return_km, return_steps))
        total_km += return_km
        stop_order.append(home_depot)

    return stop_order, total_km, trip_legs, distance_table[home_depot]