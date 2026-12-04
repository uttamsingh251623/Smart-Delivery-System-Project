
import heapq

# Graph to store locations and distances
graph = {}

# List to store deliveries
deliveries = []

# Add location
def add_location():
    name = input("Enter location name: ")

    if name in graph:
        print("Location already exists!")
    else:
        graph[name] = []
        print("Location added successfully!")

# Add road
def add_road():
    a = input("Enter starting location: ")
    b = input("Enter destination: ")

    if a not in graph or b not in graph:
        print("Location not found!")
        return

    distance = float(input("Enter distance in km: "))

    if distance <= 0:
        print("Distance must be positive!")
        return

    graph[a].append((b, distance))
    graph[b].append((a, distance))

    print("Road added successfully!")

# Display graph
def display_graph():
    for location in graph:
        print(location, ":", graph[location])

# Find shortest route using Dijkstra
def shortest_route():
    start = input("Enter starting location: ")
    end = input("Enter destination: ")

    if start not in graph or end not in graph:
        print("Invalid location!")
        return

    distance = {place: float('inf') for place in graph}
    previous = {}

    distance[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current = heapq.heappop(queue)

        if current_distance > distance[current]:
            continue

        for neighbour, cost in graph[current]:
            new_distance = current_distance + cost

            if new_distance < distance[neighbour]:
                distance[neighbour] = new_distance
                previous[neighbour] = current
                heapq.heappush(queue, (new_distance, neighbour))

    if distance[end] == float('inf'):
        print("No route available!")
        return

    path = []
    current = end

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    print("Shortest Route:", " -> ".join(path))
    print("Total Distance:", distance[end], "KM")

# Add delivery
def add_delivery():
    location = input("Enter delivery location: ")

    if location not in graph:
        print("Location not found!")
        return

    priority = int(input("Enter priority (1-5): "))

    if priority < 1 or priority > 5:
        print("Priority must be between 1 and 5!")
        return

    deadline = float(input("Enter deadline in hours: "))

    deliveries.append([location, priority, deadline])

    print("Delivery added successfully!")

# Greedy delivery scheduling
def schedule_delivery():
    if not deliveries:
        print("No deliveries available!")
        return

    deliveries.sort(key=lambda x: (-x[1], x[2]))

    print("\nOptimized Delivery Schedule")

    for i, delivery in enumerate(deliveries, 1):
        print(i, delivery[0],
              "Priority:", delivery[1],
              "Deadline:", delivery[2], "hours")

# Main menu
while True:

    print("\n===== SMART DELIVERY SYSTEM =====")
    print("1. Add Location")
    print("2. Add Road")
    print("3. Display Graph")
    print("4. Find Shortest Route")
    print("5. Add Delivery")
    print("6. Schedule Deliveries")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_location()

    elif choice == "2":
        add_road()

    elif choice == "3":
        display_graph()

    elif choice == "4":
        shortest_route()

    elif choice == "5":
        add_delivery()

    elif choice == "6":
        schedule_delivery()

    elif choice == "0":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
1