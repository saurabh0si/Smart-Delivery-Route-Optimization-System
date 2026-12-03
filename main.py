import heapq
import time
import random

graph = {
    "Warehouse": [("Sector 14", 4), ("Cyber Hub", 7)],
    "Sector 14": [("Warehouse", 4), ("Huda City", 5), ("Sohna Road", 3)],
    "Cyber Hub": [("Warehouse", 7), ("Huda City", 4), ("Manesar", 6)],
    "Huda City": [
        ("Sector 14", 5),
        ("Cyber Hub", 4),
        ("Sohna Road", 5),
        ("Badshahpur", 4),
    ],
    "Sohna Road": [
        ("Sector 14", 3),
        ("Huda City", 5),
        ("Badshahpur", 3),
        ("Faridabad", 8),
    ],
    "Badshahpur": [
        ("Huda City", 4),
        ("Sohna Road", 3),
        ("Faridabad", 6),
        ("Manesar", 7),
    ],
    "Faridabad": [("Sohna Road", 8), ("Badshahpur", 6), ("Manesar", 10)],
    "Manesar": [("Cyber Hub", 6), ("Badshahpur", 7), ("Faridabad", 10)],
}


orders = [
    {"id": "ORD-101", "dest": "Huda City", "priority": 5, "deadline": 30},
    {"id": "ORD-102", "dest": "Faridabad", "priority": 3, "deadline": 60},
    {"id": "ORD-103", "dest": "Badshahpur", "priority": 4, "deadline": 45},
    {"id": "ORD-104", "dest": "Manesar", "priority": 2, "deadline": 90},
]


def show_locations():
    print("\n--- DELIVERY HUBS & LOCATIONS ---")

    for count, place in enumerate(graph, 1):
        print(f"{count}. {place}")


def show_network():
    print("\n--- ROAD NETWORK (ADJACENCY LIST) ---")

    for place in graph:
        road_list = []

        for neighbour, km in graph[place]:
            road_list.append(f"{neighbour} ({km} km)")

        print(f"{place:<15} -> {', '.join(road_list)}")


def get_shortest_path(start, end, net):
    if start not in net or end not in net:
        return None, float("inf")

    dist = {node: float("inf") for node in net}
    prev = {node: None for node in net}

    dist[start] = 0.0
    pq = [(0.0, start)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        if u == end:
            break

        for v, w in net[u]:
            if v not in net:
                continue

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
    if start not in net or end not in net:
        return float("inf")

    dist = {node: float("inf") for node in net}
    dist[start] = 0
    visited = set()

    while len(visited) < len(net):
        u = None
        min_d = float("inf")

        for node in net:
            if node not in visited and dist[node] < min_d:
                min_d = dist[node]
                u = node

        if u is None:
            break

        if u == end:
            break

        visited.add(u)

        for v, w in net[u]:
            if v in net and v not in visited:
                if dist[u] + w < dist[v]:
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
        print("Stops    :", len(route) - 1)


def schedule_deliveries():
    pending = [item.copy() for item in orders]

    curr_loc = "Warehouse"
    total_km = 0
    clock = 0
    step = 1
    late_count = 0

    print("\n--- PRIORITY QUEUE DELIVERY SCHEDULE ---")
    print("Starting Location:", curr_loc)

    while pending:
        pq = []

        for item in pending:
            route, km = get_shortest_path(curr_loc, item["dest"], graph)

            if route is not None:
                heapq.heappush(pq, (-item["priority"], km, item["id"], item, route))

        if not pq:
            print("Warning: Remaining orders are unreachable.")
            break

        priority, km, order_id, chosen, route = heapq.heappop(pq)

        clock += km
        total_km += km

        on_time = clock <= chosen["deadline"]

        if on_time:
            status = "ON TIME"
        else:
            status = "LATE"
            late_count += 1

        print(f"\nStep {step}: {order_id}")
        print("Destination :", chosen["dest"])
        print("Priority    :", chosen["priority"])
        print("Path        :", " -> ".join(route))
        print("Distance    :", km, "km")
        print("Arrival     :", clock)
        print("Deadline    :", chosen["deadline"])
        print("Status      :", status)

        curr_loc = chosen["dest"]
        pending.remove(chosen)
        step += 1

    completed = len(orders) - len(pending)

    print("\n--- DELIVERY SUMMARY ---")
    print("Total Orders       :", len(orders))
    print("Completed Orders   :", completed)
    print("Late Deliveries    :", late_count)
    print("On-Time Deliveries :", completed - late_count)
    print("Total Distance     :", total_km, "km")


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
    print("\n--- PERFORMANCE BENCHMARKING ---")
    print("Min-Heap Dijkstra vs Linear Scan Dijkstra")

    print(f"\n{'Vertices':<12} | " f"{'Heap Average':<17} | " f"{'Linear Average':<17}")

    print("-" * 55)

    sizes = [10, 50, 100, 300, 500]
    runs = 10

    for s in sizes:
        g = make_random_graph(s)
        target = "Node_" + str(s - 1)

        heap_times = []
        basic_times = []

        for _ in range(runs):
            t1 = time.perf_counter()
            get_shortest_path("Node_0", target, g)
            heap_times.append((time.perf_counter() - t1) * 1000)

            t2 = time.perf_counter()
            dijkstra_basic("Node_0", target, g)
            basic_times.append((time.perf_counter() - t2) * 1000)

        heap_avg = sum(heap_times) / runs
        basic_avg = sum(basic_times) / runs

        print(f"{s:<12} | " f"{heap_avg:<14.4f} ms | " f"{basic_avg:<14.4f} ms")


def run_tests():
    print("\n--- AUTOMATED TEST SUITE ---")

    tests = []

    r1, d1 = get_shortest_path("Warehouse", "Warehouse", graph)
    tests.append(("Same Source and Destination", r1 == ["Warehouse"] and d1 == 0))

    r2, d2 = get_shortest_path("Warehouse", "Sohna Road", graph)
    tests.append(
        (
            "Valid Shortest Route",
            r2 == ["Warehouse", "Sector 14", "Sohna Road"] and d2 == 7,
        )
    )

    r3, d3 = get_shortest_path("Unknown Hub", "Huda City", graph)
    tests.append(("Invalid Location", r3 is None and d3 == float("inf")))

    disc_graph = {"A": [("B", 5)], "B": [("A", 5)], "C": []}

    r4, d4 = get_shortest_path("A", "C", disc_graph)
    tests.append(("Disconnected Graph", r4 is None and d4 == float("inf")))

    r5, d5 = get_shortest_path("A", "B", {})
    tests.append(("Empty Graph", r5 is None and d5 == float("inf")))

    r6, d6 = get_shortest_path("Warehouse", "Cyber Hub", graph)
    tests.append(("Direct Route", r6 == ["Warehouse", "Cyber Hub"] and d6 == 7))

    r7 = dijkstra_basic("Warehouse", "Sohna Road", graph)
    tests.append(("Linear Scan Dijkstra", r7 == 7))

    r8, d8 = get_shortest_path("Warehouse", "Manesar", graph)
    tests.append(("Manesar Route", r8 is not None and d8 != float("inf")))

    r9, d9 = get_shortest_path("Warehouse", "Faridabad", graph)
    tests.append(("Faridabad Route", r9 is not None and d9 != float("inf")))

    passed = 0

    for i, (name, result) in enumerate(tests, 1):
        status = "PASSED" if result else "FAILED"

        if result:
            passed += 1

        print(f"{i}. {name:<30} : {status}")

    print("\n--- TEST SUMMARY ---")
    print("Total Tests :", len(tests))
    print("Passed      :", passed)
    print("Failed      :", len(tests) - passed)

    if passed == len(tests):
        print("Result      : ALL TESTS PASSED")
    else:
        print("Result      : SOME TESTS FAILED")


def show_complexity():
    print("\n--- TIME AND SPACE COMPLEXITY ---")

    print("\n1. Graph Representation")
    print("   Space Complexity : O(V + E)")

    print("\n2. Add Location")
    print("   Average Time     : O(1)")

    print("\n3. Add Road")
    print("   Average Time     : O(1)")

    print("\n4. Dijkstra with Min-Heap")
    print("   Time Complexity  : O((V + E) log V)")
    print("   Space Complexity : O(V + E)")

    print("\n5. Dijkstra with Linear Scan")
    print("   Time Complexity  : O(V^2 + E)")
    print("   Space Complexity : O(V)")

    print("\n6. Greedy Delivery Scheduling")
    print("   Time Complexity  : O(K^2 (V + E) log V)")
    print("   Space Complexity : O(K + V + E)")

    print("\n7. Priority Queue")
    print("   Insert Operation : O(log K)")
    print("   Delete Operation : O(log K)")

    print("\nV = Vertices")
    print("E = Edges")
    print("K = Number of delivery orders")


def main():
    while True:
        print("\n" + "-" * 55)
        print("       SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
        print("-" * 55)

        print("1. View Delivery Locations")
        print("2. View Road Network Graph")
        print("3. Compute Shortest Delivery Route(Dijkstra)")
        print("4. Generate Priority-Based Delivery Schedule")
        print("5. Run Performance Benchmark")
        print("6. Run Automated Test Cases")
        print("7. Show Time and Space Complexity")
        print("8. Exit")

        ch = input("\nSelect an option (1-8): ").strip()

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
            show_complexity()

        elif ch == "8":
            print("\nThank you for using Smart Delivery Route Optimization System.")
            print("Session closed.")
            break

        else:
            print("\nInvalid input. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()