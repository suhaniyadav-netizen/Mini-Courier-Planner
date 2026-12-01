# packing.py
# Sorts parcels by urgency (Merge Sort) and picks the best load for the truck (0/1 Knapsack)


def sort_parcels(parcel_list):
    """
    Sorts parcels using Merge Sort:
      1. Most urgent deadline first (fewer hours left)
      2. Higher priority score first if deadlines match
    """
    if len(parcel_list) <= 1:
        return parcel_list

    middle = len(parcel_list) // 2
    left_side = sort_parcels(parcel_list[:middle])
    right_side = sort_parcels(parcel_list[middle:])

    return merge_lists(left_side, right_side)


def merge_lists(left_side, right_side):
    sorted_list = []
    left_index = 0
    right_index = 0

    while left_index < len(left_side) and right_index < len(right_side):
        left_item = left_side[left_index]
        right_item = right_side[right_index]

        if left_item.hours_left < right_item.hours_left:
            sorted_list.append(left_item)
            left_index += 1
        elif (
            left_item.hours_left == right_item.hours_left
            and left_item.priority_score >= right_item.priority_score
        ):
            sorted_list.append(left_item)
            left_index += 1
        else:
            sorted_list.append(right_item)
            right_index += 1

    while left_index < len(left_side):
        sorted_list.append(left_side[left_index])
        left_index += 1

    while right_index < len(right_side):
        sorted_list.append(right_side[right_index])
        right_index += 1

    return sorted_list


def fill_truck(parcels, max_weight):
    """
    Uses 0/1 Knapsack Dynamic Programming to pick the highest-priority
    set of parcels that fits inside the truck's weight limit.
    """
    total_items = len(parcels)
    table = [[0 for _ in range(max_weight + 1)] for _ in range(total_items + 1)]

    # Build the DP table row by row
    for row in range(1, total_items + 1):
        current_parcel = parcels[row - 1]
        item_weight = current_parcel.weight
        item_score = current_parcel.priority_score

        for cap in range(max_weight + 1):
            if item_weight <= cap:
                score_with_item = item_score + table[row - 1][cap - item_weight]
                score_without_item = table[row - 1][cap]

                if score_with_item > score_without_item:
                    table[row][cap] = score_with_item
                else:
                    table[row][cap] = score_without_item
            else:
                table[row][cap] = table[row - 1][cap]

    # Trace backwards to see which parcels made it onto the truck
    loaded_parcels = []
    left_behind_parcels = []
    space_left = max_weight

    for row in range(total_items, 0, -1):
        if table[row][space_left] != table[row - 1][space_left]:
            picked = parcels[row - 1]
            loaded_parcels.append(picked)
            space_left -= picked.weight
        else:
            left_behind_parcels.append(parcels[row - 1])

    loaded_parcels.reverse()
    left_behind_parcels.reverse()

    best_score = table[total_items][max_weight]
    return best_score, loaded_parcels, left_behind_parcels, table


def show_dp_table(table, parcels, max_weight):
    """Prints the Knapsack table clearly for easy checking."""
    print("\n--- Truck Packing DP Table (Rows: Parcels, Columns: Weight 0 to Max) ---")
    header = "Parcel \\ Weight | " + " ".join([f"{w:3d}" for w in range(max_weight + 1)])
    print(header)
    print("-" * len(header))

    first_row = "Empty           | " + " ".join([f"{val:3d}" for val in table[0]])
    print(first_row)

    for row in range(1, len(parcels) + 1):
        parcel = parcels[row - 1]
        name = f"{parcel.parcel_id}({parcel.weight}kg,{parcel.priority_score}pt)"
        row_text = f"{name:15s} | " + " ".join([f"{val:3d}" for val in table[row]])
        print(row_text)