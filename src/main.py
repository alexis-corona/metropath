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

# Supported languages for internationalization (i18n)
LANGUAGES = {
    "1": { # Spanish
        "title": "\n--- Buscador de Rutas del Metro de la Ciudad de México ---",
        "exit_msg": "Escribe 'salir' en cualquier momento para terminar.",
        "origin_prompt": "Ingresa la estación de origen: ",
        "dest_prompt": "Ingresa la estación de destino: ",
        "exit_word": "salir",
        "not_found": "La estación '{}' no fue encontrada.",
        "check_spelling": "Por favor revisa la ortografía e intenta de nuevo.",
        "route_found": "\nRuta encontrada:",
        "num_stations": "Número de estaciones",
        "distance": "Distancia total",
        "map_updated": "\nEl mapa interactivo ha sido actualizado: route.html",
        "no_path": "No existe una ruta entre {} y {}.",
        "unit": "km",
        "conv_factor": 0.001,
        "format": ",.2f"
    },
    "2": { # English
        "title": "\n--- Mexico City Metro Route Finder ---",
        "exit_msg": "Type 'exit' at any time to quit.",
        "origin_prompt": "Enter origin station: ",
        "dest_prompt": "Enter destination station: ",
        "exit_word": "exit",
        "not_found": "Station '{}' was not found.",
        "check_spelling": "Please check the spelling and try again.",
        "route_found": "\nRoute found:",
        "num_stations": "Number of stations",
        "distance": "Total distance",
        "map_updated": "\nThe interactive map has been updated: route.html",
        "no_path": "No route exists between {} and {}.",
        "unit": "mi",
        "conv_factor": 0.000621371,
        "format": ",.2f"
    }
}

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

    # 1. Language selection and validation
    while True:
        print("\nSelect Language / Selecciona el idioma:")
        print("1. Español")
        print("2. English")
        choice = input("> ").strip()
        
        if choice in LANGUAGES:
            texts = LANGUAGES[choice]
            break
        print("Invalid option / Opción inválida.")

    print(texts["title"])
    
    # 2. Main route finding loop
    while True:
        print(f"\n{texts['exit_msg']}")
        raw_origin = input(texts["origin_prompt"])
        if raw_origin.lower() == texts["exit_word"]: break
        
        raw_destination = input(texts["dest_prompt"])
        if raw_destination.lower() == texts["exit_word"]: break
        
        start_node = normalize_text(raw_origin)
        end_node = normalize_text(raw_destination)
        
        if start_node not in coords or end_node not in coords:
            if start_node not in coords:
                print(texts["not_found"].format(raw_origin))
            if end_node not in coords:
                print(texts["not_found"].format(raw_destination))
            print(texts["check_spelling"])
            continue

        try:
            # Dijkstra calculation
            optimal_path = nx.shortest_path(graph, source=start_node, target=end_node, weight='weight')
            total_distance = nx.shortest_path_length(graph, source=start_node, target=end_node, weight='weight')
            path_names = [coords[n]['station'] for n in optimal_path]
            
            print(texts["route_found"])
            print(f"{texts['num_stations']}: {len(path_names)}")
            display_distance = total_distance * texts["conv_factor"]
            print(f"{texts['distance']}: {display_distance:,.2f} {texts['unit']}")
            print(" -> ".join(path_names))
            
            generate_map(graph, coords, path=optimal_path)
            print(texts["map_updated"])
            
        except nx.NetworkXNoPath:
            print(texts["no_path"].format(raw_origin, raw_destination))
        except Exception as e:
            print(f"Error: {e}")