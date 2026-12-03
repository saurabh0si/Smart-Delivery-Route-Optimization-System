import heapq
import time
import random

graph = {
    "Warehouse": [("Sector 14", 4), ("Cyber Hub", 7)],
    "Sector 14": [("Warehouse", 4), ("MG Road", 5), ("Sohna Road", 3)],
    "Cyber Hub": [("Warehouse", 7), ("Huda City", 4), ("Sohna Road", 6)],
    "MG Road": [("Sector 14", 5), ("Huda City", 6), ("Sohna Road", 4)],
    "Huda City": [("Cyber Hub", 4), ("MG Road", 6), ("Sohna Road", 5)],
    "Sohna Road": [
        ("Sector 14", 3),
        ("Cyber Hub", 6),
        ("MG Road", 4),
        ("Huda City", 5),
    ],
}

orders = [
    {"id": "ORD-101", "dest": "Huda City", "priority": 5, "deadline": 30},
    {"id": "ORD-102", "dest": "MG Road", "priority": 3, "deadline": 60},
    {"id": "ORD-103", "dest": "Sohna Road", "priority": 4, "deadline": 45},
    {"id": "ORD-104", "dest": "Cyber Hub", "priority": 2, "deadline": 90},
]


def show_locations():
    print("\n--- DELIVERY HUBS & LOCATIONS ---")
    count = 1
    for place in graph:
        print(str(count) + ".", place)
        count += 1


def show_network():
    print("\n--- ROAD NETWORK (ADJACENCY LIST) ---")
    for place in graph:
        road_list = []
        for nbr, km in graph[place]:
            road_list.append(nbr + " (" + str(km) + " km)")
        print(f"{place:<15} -> {', '.join(road_list)}")


def get_shortest_path(start, end, net):
    if start not in net or end not in net:
        return None, float("inf")

    dist = {}
    prev = {}
    for node in net:
        dist[node] = float("inf")
        prev[node] = None

    dist[start] = 0
    pq = [(0, start)]

    while len(pq) > 0:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        if u == end:
            break

        for v, w in net[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(pq, (dist[v], v))

    if dist[end] == float("inf"):
        return None, float("inf")

    route = []
    temp = end
    while temp is not None:
        route.append(temp)
        temp = prev[temp]
    route.reverse()

    return route, dist[end]


def dijkstra_basic(start, end, net):
    dist = {}
    for node in net:
        dist[node] = float("inf")
    dist[start] = 0
    visited = []

    while len(visited) < len(net):
        u = None
        min_d = float("inf")
        for node in net:
            if node not in visited and dist[node] < min_d:
                min_d = dist[node]
                u = node

        if u is None or u == end:
            break

        visited.append(u)
        for v, w in net[u]:
            if v not in visited and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    return dist[end]


def find_route():
    show_locations()
    src = input("\nEnter starting hub: ").strip()
    dst = input("Enter destination hub: ").strip()

    if src not in graph or dst not in graph:
        print("Error: Invalid location entered.")
        return

    route, total_km = get_shortest_path(src, dst, graph)
    if route is None:
        print("No route exists between", src, "and", dst)
    else:
        print("\n--- OPTIMIZED SHORTEST ROUTE ---")
        print("Route    :", " -> ".join(route))
        print("Distance :", total_km, "km")


def schedule_deliveries():
    pending = []
    for item in orders:
        pending.append(item.copy())

    curr_loc = "Warehouse"
    total_km = 0
    step = 1

    print("\n--- GREEDY DELIVERY SCHEDULE (PRIORITY + NEAREST NEIGHBOR) ---")
    while len(pending) > 0:
        chosen = None
        chosen_km = float("inf")
        chosen_route = None

        for item in pending:
            route, km = get_shortest_path(curr_loc, item["dest"], graph)
            if route is None:
                continue

            if chosen is None:
                chosen = item
                chosen_km = km
                chosen_route = route
            elif item["priority"] > chosen["priority"]:
                chosen = item
                chosen_km = km
                chosen_route = route
            elif item["priority"] == chosen["priority"] and km < chosen_km:
                chosen = item
                chosen_km = km
                chosen_route = route

        if chosen is None or chosen_route is None:
            print("Warning: Remaining orders are unreachable.")
            break

        print(
            f"Step {step}: [{chosen['id']}] {chosen['dest']} "
            f"(Priority: {chosen['priority']}) | Path: {' -> '.join(chosen_route)} | +{chosen_km} km"
        )

        total_km += chosen_km
        curr_loc = chosen["dest"]
        pending.remove(chosen)
        step += 1

    print("\nTotal Tour Distance Covered:", total_km, "km")


def make_random_graph(n):
    g = {}
    for i in range(n):
        g["Node_" + str(i)] = []

    for i in range(n - 1):
        w = random.randint(1, 10)
        u = "Node_" + str(i)
        v = "Node_" + str(i + 1)
        g[u].append((v, w))
        g[v].append((u, w))

    for i in range(0, n - 3, 2):
        w = random.randint(2, 15)
        u = "Node_" + str(i)
        v = "Node_" + str(i + 3)
        g[u].append((v, w))
        g[v].append((u, w))

    return g


def run_benchmark():
    print("\n--- PERFORMANCE BENCHMARKING: MIN-HEAP vs LINEAR SCAN ---")
    print(
        f"{'Vertices (V)':<15} | {'Min-Heap O((V+E)logV)':<24} | {'Linear Scan O(V^2)':<20}"
    )
    print("-" * 65)

    sizes = [10, 50, 100, 300]
    for s in sizes:
        g = make_random_graph(s)
        target = "Node_" + str(s - 1)

        t1 = time.perf_counter()
        get_shortest_path("Node_0", target, g)
        t_heap = (time.perf_counter() - t1) * 1000

        t2 = time.perf_counter()
        dijkstra_basic("Node_0", target, g)
        t_basic = (time.perf_counter() - t2) * 1000

        print(f"{s:<15} | {t_heap:<21.4f} ms | {t_basic:<17.4f} ms")


def run_tests():
    print("\n--- AUTOMATED TEST SUITE (PHASE 4 VALIDATION) ---")

    r1, d1 = get_shortest_path("Warehouse", "Warehouse", graph)
    res1 = "PASSED" if r1 == ["Warehouse"] and d1 == 0 else "FAILED"
    print("1. Boundary (Same Source & Dest) :", res1)

    r2, d2 = get_shortest_path("Warehouse", "Sohna Road", graph)
    res2 = (
        "PASSED"
        if r2 == ["Warehouse", "Sector 14", "Sohna Road"] and d2 == 7
        else "FAILED"
    )
    print("2. Valid Shortest Route (7 km)   :", res2)

    r3, d3 = get_shortest_path("Unknown Hub", "MG Road", graph)
    res3 = "PASSED" if r3 is None and d3 == float("inf") else "FAILED"
    print("3. Invalid Location Handling     :", res3)

    disc_graph = {"A": [("B", 5)], "B": [("A", 5)], "C": []}
    r4, _ = get_shortest_path("A", "C", disc_graph)
    res4 = "PASSED" if r4 is None else "FAILED"
    print("4. Disconnected Graph Handling   :", res4)

    r5, _ = get_shortest_path("A", "B", {})
    res5 = "PASSED" if r5 is None else "FAILED"
    print("5. Empty Graph Boundary Case     :", res5)


def main():
    while True:
        print("\n" + "-" * 55)
        print("       SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
        print("-" * 55)
        print("1. View Delivery Locations")
        print("2. View Road Network Graph")
        print("3. Compute Shortest Delivery Route (Dijkstra)")
        print("4. Generate Greedy Delivery Schedule")
        print("5. Run Complexity & Performance Benchmark")
        print("6. Run Automated Test Cases")
        print("7. Exit")

        ch = input("\nSelect an option (1-7): ").strip()

        if ch == "1":
            show_locations()
        elif ch == "2":
            show_network()
        elif ch == "3":
            find_route()
        elif ch == "4":
            schedule_deliveries()
        elif ch == "5":
            run_benchmark()
        elif ch == "6":
            run_tests()
        elif ch == "7":
            print(
                "Thank you for using the Smart Delivery Route Optimization System. Session closed."
            )
            break
        else:
            print("Invalid input. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
