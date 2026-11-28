import streamlit as st
from graph import WeightedGraph
import matplotlib.pyplot as plt
import math


st.set_page_config(
    page_title="Public Transport Connectivity System",
    page_icon="🚌",
    layout="wide"
)


st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #dbeafe, #ede9fe);
}
h1, h2, h3 {
    color: #1e3a8a;
}
.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# Initialize graph
if "graph" not in st.session_state:

    graph = WeightedGraph()

    graph.add_station("College Bus Stop")
    graph.add_station("Main Bus Stand")
    graph.add_station("Railway Station")
    graph.add_station("Metro Station")

    graph.add_route(0, 1, 5, 15)
    graph.add_route(0, 2, 3, 10)
    graph.add_route(1, 3, 4, 12)
    graph.add_route(2, 3, 6, 20)

    st.session_state.graph = graph


graph = st.session_state.graph


# Support older graph sessions
if not hasattr(graph, "fare_matrix"):

    graph.fare_matrix = []

    for row in graph.adjacency_matrix:
        graph.fare_matrix.append([
            distance * 2 if distance > 0 else 0
            for distance in row
        ])


# Display complete route details
def show_route_details(path, graph):

    total_distance = 0
    total_fare = 0

    route_data = []

    for i in range(len(path) - 1):

        first = path[i]
        second = path[i + 1]

        distance = graph.adjacency_matrix[first][second]
        fare = graph.fare_matrix[first][second]

        total_distance += distance
        total_fare += fare

        route_data.append({
            "From Station": graph.stations[first],
            "To Station": graph.stations[second],
            "Distance (km)": distance,
            "Ticket Fare (₹)": fare
        })

    st.subheader("Route Details")

    if route_data:
        st.table(route_data)

    st.subheader("Journey Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Connections", len(path) - 1)
    col2.metric("Total Distance", f"{total_distance} km")
    col3.metric("Total Ticket Fare", f"₹{total_fare}")

    st.success(
        "Journey route: " +
        " → ".join(graph.stations[i] for i in path)
    )


# Draw network graph
def draw_network_graph(graph):

    stations = graph.stations
    matrix = graph.adjacency_matrix

    n = len(stations)

    if n == 0:
        st.info("No stations available.")
        return

    positions = {}

    for i in range(n):

        angle = 2 * math.pi * i / n

        positions[i] = (
            math.cos(angle),
            math.sin(angle)
        )

    fig, ax = plt.subplots(figsize=(10, 7))

    for i in range(n):

        for j in range(i + 1, n):

            if matrix[i][j] > 0:

                x1, y1 = positions[i]
                x2, y2 = positions[j]

                ax.plot([x1, x2], [y1, y2], linewidth=2)

                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2
                ax.plot([x1, x2], [y1, y2], linewidth=2)

                # Calculate middle position
                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2

                # Distance label position
                dx = x2 - x1
                dy = y2 - y1

                length = math.sqrt(dx**2 + dy**2)

                if length > 0:
                    offset = 0.12
                    label_x = mid_x - (dy / length) * offset
                    label_y = mid_y + (dx / length) * offset

                    # Display distance on route
                    ax.text(
                        label_x,
                        label_y,
                        f"{matrix[i][j]} km",
                        fontsize=10,
                        fontweight="bold",
                        color="black",
                        ha="center",
                        va="center",
                        bbox=dict(
                            facecolor="white",
                            edgecolor="black",
                            alpha=1.0,
                            pad=3
                        ),
                        zorder=5
                    )

              # Move distance labels to avoid overlapping
  

    for i, station in enumerate(stations):

        x, y = positions[i]

        ax.scatter(x, y, s=1000)

        # Display station name in dark colour
        ax.annotate(
            station,
            xy=(x, y),
            xytext=(0, -40),
            textcoords="offset points",
            ha="center",
            va="top",
            fontsize=11,
            fontweight="bold",
            color="black",
            bbox=dict(
                facecolor="white",
                edgecolor="black",
                boxstyle="round,pad=0.5",
                alpha=1.0
            ),
            zorder=10
        )

    ax.set_title("Public Transport Network")
    ax.axis("off")

    st.pyplot(fig)
    plt.close(fig)


# Heading
st.title("🚌 Public Transport Connectivity System")

st.write(
    "Find routes, calculate shortest distances, "
    "compare ticket fares and explore station connectivity."
)


# Sidebar
menu = st.sidebar.radio(
    "Select Menu",
    [
        "Home",
        "Find Route",
        "Check Connectivity",
        "Add Station",
        "Connect Stations",
        "Visual Network Graph",
        "About"
    ]
)


# HOME
if menu == "Home":

    st.header("Welcome to Public Transport System")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Stations", len(graph.stations))

    total_routes = sum(
        1
        for i in range(len(graph.stations))
        for j in range(i + 1, len(graph.stations))
        if graph.adjacency_matrix[i][j] > 0
    )

    col2.metric("Total Routes", total_routes)
    col3.metric("Algorithms", "4")

    st.subheader("Available Features")

    st.write("1. Minimum-stop routes using BFS.")
    st.write("2. Network connectivity using DFS.")
    st.write("3. Shortest distance using Dijkstra.")
    st.write("4. Lowest ticket fare using Dijkstra.")
    st.write("5. Add stations and routes.")
    st.write("6. Visualize the transport network.")
    st.write("7. View complete route details.")


# FIND ROUTE
elif menu == "Find Route":

    st.header("Find Your Route")

    if len(graph.stations) < 2:

        st.warning("Add at least two stations.")

    else:

        start_station = st.selectbox(
            "Starting Station",
            graph.stations,
            key="route_start"
        )

        destination_station = st.selectbox(
            "Destination Station",
            graph.stations,
            key="route_destination"
        )

        algorithm = st.selectbox(
            "Select Route Type",
            [
                "Minimum Stops (BFS)",
                "Shortest Distance",
                "Lowest Fare"
            ]
        )

        if st.button("Find Route"):

            start = graph.stations.index(start_station)
            destination = graph.stations.index(destination_station)

            if start == destination:

                st.info("You are already at the destination.")

            elif algorithm == "Minimum Stops (BFS)":

                result = graph.bfs(start, destination)

                if result:

                    st.success("Route Found!")
                    show_route_details(result, graph)

                else:

                    st.error("No route found.")

            elif algorithm == "Shortest Distance":

                result = graph.dijkstra(start, destination)

                if result:

                    path, distance = result

                    st.success("Shortest Route Found!")

                    st.metric(
                        "Shortest Distance",
                        f"{distance} km"
                    )

                    show_route_details(path, graph)

                else:

                    st.error("No route found.")

            elif algorithm == "Lowest Fare":

                result = graph.lowest_fare(start, destination)

                if result:

                    path, fare = result

                    st.success("Cheapest Route Found!")

                    st.metric(
                        "Lowest Ticket Fare",
                        f"₹{fare}"
                    )

                    show_route_details(path, graph)

                else:

                    st.error("No route found.")


# CHECK CONNECTIVITY
elif menu == "Check Connectivity":

    st.header("Check Network Connectivity")

    if graph.stations:

        start_station = st.selectbox(
            "Choose Starting Station",
            graph.stations
        )

        if st.button("Check Connectivity"):

            start = graph.stations.index(start_station)

            result = graph.dfs(start)

            if len(result) == len(graph.stations):

                st.success("All stations are connected!")

            else:

                st.warning("Some stations are disconnected.")

                disconnected = [
                    graph.stations[i]
                    for i in range(len(graph.stations))
                    if i not in result
                ]

                st.write("Disconnected stations:", disconnected)


# ADD STATION
elif menu == "Add Station":

    st.header("Add New Station")

    new_station = st.text_input("Enter Station Name")

    if st.button("Add Station"):

        new_station = new_station.strip()

        if not new_station:

            st.warning("Please enter a station name.")

        elif new_station in graph.stations:

            st.warning("Station already exists.")

        else:

            graph.add_station(new_station)

            st.success(f"{new_station} added successfully!")

            st.info("Now connect this station using Connect Stations.")


# CONNECT STATIONS
elif menu == "Connect Stations":

    st.header("Connect Two Stations")

    if len(graph.stations) < 2:

        st.warning("Add at least two stations first.")

    else:

        station1 = st.selectbox(
            "Select First Station",
            graph.stations,
            key="connect_station1"
        )

        station2 = st.selectbox(
            "Select Second Station",
            graph.stations,
            key="connect_station2"
        )

        distance = st.number_input(
            "Enter Distance (km)",
            min_value=0.1,
            value=5.0
        )

        fare = st.number_input(
            "Enter Ticket Fare (₹)",
            min_value=0,
            value=10,
            step=5
        )

        if st.button("Connect Stations"):

            index1 = graph.stations.index(station1)
            index2 = graph.stations.index(station2)

            if index1 == index2:

                st.error("Please select two different stations.")

            else:

                graph.add_route(
                    index1,
                    index2,
                    distance,
                    fare
                )

                st.success("Stations connected successfully!")

                st.write(f"Distance: {distance} km")
                st.write(f"Ticket Fare: ₹{fare}")


# VISUAL NETWORK GRAPH
elif menu == "Visual Network Graph":

    st.header("Public Transport Network Graph")

    draw_network_graph(graph)
    


# ABOUT
elif menu == "About":

    st.header("About This Project")

    st.write("""
    Public Transport Connectivity and Route Information System

    Data Structures:
    - Weighted Graph
    - Adjacency Matrix
    - Queue
    - Min Heap

    Algorithms:
    - Breadth First Search (BFS)
    - Depth First Search (DFS)
    - Dijkstra Shortest Distance
    - Dijkstra Lowest Fare
    """)

    st.write("Additional Feature: Detailed Route Information")