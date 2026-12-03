# Smart Delivery Route Optimization System

An interactive, menu-driven Python system designed to model urban delivery networks as weighted graphs, compute shortest delivery routes using Dijkstra's algorithm with a Min-Heap, and optimize multi-order dispatch schedules using a Greedy priority-and-proximity strategy.

## Features & Project Phases
- **Graph Representation:** Models delivery hubs as vertices and road distances (in km) as undirected weighted edges using an Adjacency List (`dict` + `list` of tuples).
- **Shortest Path Engine (Dijkstra + Min-Heap):** Uses Python's `heapq` priority queue to compute optimal paths in $O((V + E) \log V)$ time.
- **Greedy Delivery Scheduler:** Dispatches pending orders by prioritizing urgency (`priority` level) and breaking ties via nearest-neighbor distance from the current hub.
- **Performance Benchmarking:** Compares execution runtime between Min-Heap Dijkstra $O((V + E) \log V)$ and Linear Scan Dijkstra $O(V^2)$ across varying graph sizes ($V = 10, 50, 100, 300$).
- **Automated Test Suite:** Validates boundary conditions, disconnected graphs, invalid locations, empty graphs, and known shortest-path distances.

## Project Structure
```text
Smart-Delivery-Route-Optimization-System/
├── main.py                                       # Connected CLI application (all modules)
├── README.md                                     # Documentation and execution steps
├── screenshots/                                  # Terminal execution traces & test results
└── Smart_Delivery_Route_Optimization_Report.pdf  # 5-Phase MCA Capstone Project Report