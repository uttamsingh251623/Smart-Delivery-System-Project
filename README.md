# Smart Delivery Route Optimization System

## Overview
A connected, menu-driven Python application that models delivery locations as a weighted graph, finds shortest routes using Dijkstra's algorithm, schedules deliveries using a greedy strategy, visualizes the network, and benchmarks algorithm runtime.

## Requirements
- Python 3.9 or newer
- matplotlib
- networkx

## Installation and execution
1. Extract the project ZIP.
2. Open a terminal in the `SmartDeliverySystem` folder.
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python main.py
   ```
   On some Windows systems use `py main.py`.

## Menu
1. Add delivery location
2. Add road (distance in kilometres)
3. Display graph
4. Find shortest route
5. Add delivery request
6. Generate greedy schedule
7. Save a network image (and highlight the most recently calculated route)
8. Run benchmark
9. Save data
0. Save and exit

## Sample dataset
The included `data/locations.json` contains Warehouse, Delhi, Noida, Gurgaon, Faridabad and Ghaziabad, plus sample delivery requests. On first run, the application loads this data automatically.

## Algorithms
- Dijkstra: shortest path in a weighted graph using a min-heap.
- Greedy scheduling: highest priority first; ties are broken by earliest deadline, then delivery ID.

## Complexity
Let V be the number of locations and E the number of roads.
- Graph storage: O(V + E) space.
- Dijkstra with adjacency list and binary min-heap: O((V + E) log V) time; O(V + E) graph space and O(V) auxiliary space.
- Greedy scheduling: O(D log D) time for D delivery requests; O(D) output space.
- Add location: expected O(1) dictionary insertion.
- Add road: O(deg(u)) in this implementation to check for duplicates, then O(1) append.

## Important scheduling assumption
The greedy scheduler ranks deliveries by priority and deadline. It does not yet model vehicle capacity, service time, traffic, or time-window feasibility. The route calculator can be used to calculate travel distance to each destination. State this limitation in the report.

## Test cases
See `PROJECT_REPORT.md` for the test plan and expected behavior.

## Output
The visualization is saved as `output/delivery_network.png`.
