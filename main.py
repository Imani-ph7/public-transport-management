
from graph import WeightedGraph

graph = WeightedGraph()

# Add stations
graph.add_station("College Bus Stop")
graph.add_station("Main Bus Stand")
graph.add_station("Railway Station")
graph.add_station("Metro Station")

# Add routes (distance in km)
graph.add_route(0, 1, 5)
graph.add_route(0, 2, 3)
graph.add_route(1, 3, 4)
graph.add_route(2, 3, 6)

# Display the network
graph.display_stations()
graph.display_matrix()
# Test BFS
graph.bfs(0, 3)