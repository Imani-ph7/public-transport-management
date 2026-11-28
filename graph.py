from min_heap import MinHeap
from custom_queue import CustomQueue


class WeightedGraph:

    def __init__(self):
        self.stations = []
        self.adjacency_matrix = []
        self.fare_matrix = []

    # Add a new station
    def add_station(self, station_name):

        if station_name in self.stations:
            return

        self.stations.append(station_name)

        for row in self.adjacency_matrix:
            row.append(0)

        self.adjacency_matrix.append(
            [0] * len(self.stations)
        )

        for row in self.fare_matrix:
            row.append(0)

        self.fare_matrix.append(
            [0] * len(self.stations)
        )

    # Connect two stations
    def add_route(self, station1, station2, distance, fare=0):

        if not (0 <= station1 < len(self.stations)):
            raise ValueError("Invalid first station")

        if not (0 <= station2 < len(self.stations)):
            raise ValueError("Invalid second station")

        if station1 == station2:
            raise ValueError("Stations must be different")

        if distance <= 0:
            raise ValueError("Distance must be positive")

        if fare < 0:
            raise ValueError("Fare cannot be negative")

        self.adjacency_matrix[station1][station2] = distance
        self.adjacency_matrix[station2][station1] = distance

        self.fare_matrix[station1][station2] = fare
        self.fare_matrix[station2][station1] = fare

    # Breadth First Search
    def bfs(self, start, destination):

        visited = [False] * len(self.stations)
        parent = [-1] * len(self.stations)

        queue = CustomQueue()

        visited[start] = True
        queue.enqueue(start)

        while not queue.is_empty():

            current = queue.dequeue()

            if current == destination:
                break

            for neighbour in range(len(self.stations)):

                if (
                    self.adjacency_matrix[current][neighbour] > 0
                    and not visited[neighbour]
                ):

                    visited[neighbour] = True
                    parent[neighbour] = current
                    queue.enqueue(neighbour)

        if not visited[destination]:
            return None

        path = []
        current = destination

        while current != -1:
            path.append(current)
            current = parent[current]

        path.reverse()

        return path

    # Depth First Search
    def dfs(self, start):

        visited = [False] * len(self.stations)
        result = []

        def dfs_visit(node):

            visited[node] = True
            result.append(node)

            for neighbour in range(len(self.stations)):

                if (
                    self.adjacency_matrix[node][neighbour] > 0
                    and not visited[neighbour]
                ):

                    dfs_visit(neighbour)

        dfs_visit(start)

        return result

    # Dijkstra - Shortest Distance
    def dijkstra(self, start, destination):

        n = len(self.stations)

        distances = [float('inf')] * n
        parent = [-1] * n

        distances[start] = 0

        min_heap = MinHeap()
        min_heap.push((0, start))

        while not min_heap.is_empty():

            current_distance, current = min_heap.pop()

            if current_distance > distances[current]:
                continue

            if current == destination:
                break

            for neighbour in range(n):

                distance = self.adjacency_matrix[current][neighbour]

                if distance > 0:

                    new_distance = current_distance + distance

                    if new_distance < distances[neighbour]:

                        distances[neighbour] = new_distance
                        parent[neighbour] = current

                        min_heap.push((new_distance, neighbour))

        if distances[destination] == float('inf'):
            return None

        path = []
        current = destination

        while current != -1:
            path.append(current)
            current = parent[current]

        path.reverse()

        return path, distances[destination]

    # Dijkstra - Lowest Ticket Fare
    def lowest_fare(self, start, destination):

        n = len(self.stations)

        fares = [float('inf')] * n
        parent = [-1] * n

        fares[start] = 0

        min_heap = MinHeap()
        min_heap.push((0, start))

        while not min_heap.is_empty():

            current_fare, current = min_heap.pop()

            if current_fare > fares[current]:
                continue

            if current == destination:
                break

            for neighbour in range(n):

                fare = self.fare_matrix[current][neighbour]

                if self.adjacency_matrix[current][neighbour] > 0:

                    new_fare = current_fare + fare

                    if new_fare < fares[neighbour]:

                        fares[neighbour] = new_fare
                        parent[neighbour] = current

                        min_heap.push((new_fare, neighbour))

        if fares[destination] == float('inf'):
            return None

        path = []
        current = destination

        while current != -1:
            path.append(current)
            current = parent[current]

        path.reverse()

        return path, fares[destination]

    # Display stations
    def display_stations(self):

        for index, station in enumerate(self.stations):
            print(index, station)

    # Display graph
    def display_graph(self):

        for row in self.adjacency_matrix:
            print(row)