"""
 * Description:
 * This is the entry point for Metropath. It handles the user interface,
 * calculates the shortest path between stations using Dijkstra's algorithm,
 * and generates the interactive Folium map with the resulting route.
 *
 * Author: Alexis Corona
 * Version: 1.0.0 (stable)
 """

import networkx as nx
import folium
import os
import webbrowser
from folium.features import DivIcon
# Importing our custom logic from data_utils.py
from data_utils import load_data, normalize_text

# Official Mexico City Metro line colors for map rendering
LINE_COLORS = {
    '1': '#F54A91', '2': '#00549F', '3': '#B5B521', '4': '#6AB6A1',
    '5': '#FFD300', '6': '#D1212E', '7': '#FF7500', '8': '#007A33',
    '9': '#613220', 'A': '#9B2242', 'B': '#00953A', '12': '#C19D53'
}

def generate_map(G, coords_info, path=None):
    """Generates an interactive Folium map with the metro network and calculated route."""
    # Center map on Mexico City
    m = folium.Map(location=[19.4326, -99.1332], zoom_start=13, tiles="cartodbpositron")
    
    # 1. Draw all network connections
    for u, v, data in G.edges(data=True):
        points = [(coords_info[u]['latitude'], coords_info[u]['longitude']),
                  (coords_info[v]['latitude'], coords_info[v]['longitude'])]
        segment_color = LINE_COLORS.get(data['line'], '#808080')
        folium.PolyLine(points, color=segment_color, weight=4, opacity=0.7).add_to(m)

    # 2. Draw stations and static labels
    for node, data in coords_info.items():
        if node in G:
            folium.CircleMarker(
                location=[data['latitude'], data['longitude']],
                radius=3,
                color='black',
                weight=1,
                fill=True,
                fill_color='white',
                fill_opacity=1,
                interactive=False 
            ).add_to(m)

            folium.map.Marker(
                [data['latitude'], data['longitude']],
                icon=DivIcon(
                    icon_size=(150,36),
                    icon_anchor=(0, 0),
                    html=f'<div style="font-size: 7pt; color: black; font-weight: bold; font-family: sans-serif; text-shadow: 1px 1px 2px white;">{data["station"]}</div>',
                )
            ).add_to(m)

    # 3. Highlight the calculated route
    if path:
        path_points = [(coords_info[n]['latitude'], coords_info[n]['longitude']) for n in path]
        folium.PolyLine(path_points, color="black", weight=8, opacity=0.3).add_to(m)
        folium.PolyLine(path_points, color="red", weight=5, opacity=1).add_to(m)
        
        # Start (Green) and End (Red) markers
        folium.Marker(path_points[0], icon=folium.Icon(color='green', icon='play')).add_to(m)
        folium.Marker(path_points[-1], icon=folium.Icon(color='red', icon='stop')).add_to(m)

    file_name = "route.html"
    m.save("route.html")
    print("Map generated successfully.")

    full_path = os.path.abspath(file_name)
    webbrowser.open(f"file://{full_path}")

if __name__ == "__main__":
    # Load data using the utility function
    graph, coords = load_data()
    
    print("\n--- Mexico City Metro Route Finder ---")
    
    while True:
        print("\nType 'exit' at any time to quit.")
        raw_origin = input("Enter ORIGIN station: ")
        if raw_origin.lower() == 'exit': break
        
        raw_destination = input("Enter DESTINATION station: ")
        if raw_destination.lower() == 'exit': break
        
        start_node = normalize_text(raw_origin)
        end_node = normalize_text(raw_destination)
        
        if start_node not in coords or end_node not in coords:
            if start_node not in coords:
                print(f"Station '{raw_origin}' was not found.")
            if end_node not in coords:
                print(f"Station '{raw_destination}' was not found.")
            print("Please check the spelling and try again.")
            continue

        try:
            # Dijkstra calculation
            optimal_path = nx.shortest_path(graph, source=start_node, target=end_node, weight='weight')
            total_distance = nx.shortest_path_length(graph, source=start_node, target=end_node, weight='weight')
            path_names = [coords[n]['station'] for n in optimal_path]
            
            print(f"\nRoute Found:")
            print(f"Number of stations: {len(path_names)}")
            print(f"Total distance: {total_distance:,.2f} meters")
            print(" -> ".join(path_names))
            
            generate_map(graph, coords, path=optimal_path)
            print(f"\nThe interactive map has been updated: route.html")
            
        except nx.NetworkXNoPath:
            print(f"No connection exists between {raw_origin} and {raw_destination}.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")