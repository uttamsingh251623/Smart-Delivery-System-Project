# Project Report: Smart Delivery Route Optimization System

## 1. Introduction
The Smart Delivery Route Optimization System helps a delivery operator represent delivery points and roads, calculate efficient routes, prioritize delivery requests, and inspect the delivery network visually. It demonstrates practical applications of graphs, heaps, hashing, lists, sets, shortest-path algorithms and greedy scheduling.

## 2. Objectives
- Represent locations and roads as a weighted graph.
- Find a shortest route between two locations.
- Prioritize delivery requests using a greedy strategy.
- Visualize the delivery network and selected route.
- Benchmark shortest-path runtime on increasing graph sizes.
- Validate invalid input and disconnected locations.

## 3. Data structures and design
| Structure | Implementation | Use |
|---|---|---|
| Weighted graph | Dictionary of adjacency lists | Stores locations and road distances |
| Min-heap | Python `heapq` | Efficiently selects the next closest vertex |
| Hash table | Python dictionaries | Fast location and delivery lookup |
| List | Python lists | Stores adjacent roads, paths and schedules |
| Set | NetworkX internal graph representation / conceptual visited set | Tracks unique graph nodes and edges |

The application is modular but runs through one menu-driven entry point, `main.py`.

## 4. Algorithms
### Dijkstra's shortest path
The source distance is initialized to zero and all other distances to infinity. A min-heap repeatedly selects the location with the smallest known distance. Better distances are relaxed and predecessor links reconstruct the final route. If the destination remains unreachable, the program reports that no route exists.

### Greedy delivery scheduling
Delivery requests are sorted by descending priority. If two requests have the same priority, the earlier deadline is selected first. Delivery ID provides deterministic tie-breaking.

## 5. Complexity analysis
Let V = number of locations, E = number of roads, and D = number of delivery requests.

| Operation | Time complexity |
|---|---|
| Add location | Expected O(1) |
| Add road | O(degree of source) duplicate check |
| Dijkstra with heap | O((V + E) log V) |
| Greedy scheduling | O(D log D) |
| Display graph | O(V + E) |
| Graph storage | O(V + E) |

Dijkstra is suitable for non-negative road distances. The adjacency-list representation is space-efficient for sparse road networks.

## 6. Testing and validation
| Test | Input / condition | Expected result |
|---|---|---|
| T1 | Add a new location | Location added |
| T2 | Add an existing location | Duplicate-location error |
| T3 | Add a road with positive distance | Road added in both directions |
| T4 | Add road with zero or negative distance | Validation error |
| T5 | Find route between connected locations | Shortest path and distance displayed |
| T6 | Find route between disconnected locations | No route found |
| T7 | Search using unknown location | No route / validation message |
| T8 | Delivery priority outside 1–5 | Validation error |
| T9 | Schedule several deliveries | Highest priority first; deadline tie-break |
| T10 | Enter an invalid menu choice | Friendly error message |
| T11 | Empty delivery schedule | No requests message |
| T12 | Benchmark larger graphs | Runtime table displayed |

## 7. Sample output trace
Using the included sample network:

- Shortest route from Warehouse to Faridabad:
  `Warehouse -> Delhi -> Gurgaon -> Faridabad`
- Total distance:
  `5 + 15 + 10 = 30 km`
- Greedy schedule:
  1. Noida — Priority 5 — Deadline 2 hours
  2. Gurgaon — Priority 4 — Deadline 3 hours
  3. Faridabad — Priority 3 — Deadline 5 hours

## 8. Performance and scalability
The benchmark module generates connected weighted graphs with 10, 50, 100, 250 and 500 vertices, then records Dijkstra runtime. Actual timings depend on the computer and Python environment. Run menu option 8 to capture measured values for the demonstration; do not invent benchmark results in the submitted report.

## 9. Real-world applications
- E-commerce last-mile delivery.
- Courier and parcel distribution.
- Grocery and food delivery.
- Warehouse-to-customer dispatch.
- Service technician visit planning.

## 10. Limitations and future scope
The current greedy rule is a priority-based baseline and does not guarantee a globally optimal multi-vehicle schedule. Future improvements can include vehicle capacity, traffic-aware road weights, delivery time windows, multiple vehicles, live GPS, and a vehicle-routing optimization algorithm.

## 11. Conclusion
The project integrates graph representation, heap-based shortest-path computation, greedy scheduling, visualization and runtime benchmarking in one working application. It demonstrates how DSA concepts can support practical delivery planning.
