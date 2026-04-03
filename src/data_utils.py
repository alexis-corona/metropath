"""
 * Description:
 * This module contains utility functions for the Metropath project.
 * It manages the loading of CSV data from the 'data' directory and
 * handles text normalization (removing accents and case sensitivity)
 * to ensure robust station name matching.
 *
 * Author: Alexis Corona
 * Version: 1.0.0 (stable)
 """

import os
import pandas as pd
import networkx as nx
import unicodedata

# Dynamic Path Configuration
# Get the absolute path of the current file (src/data_utils.py)
# First dirname gets 'src', second gets the project root 'metropath'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')

def normalize_text(text):
    """Cleans accents and standardizes to lowercase for safe comparisons."""
    if pd.isna(text): return ""
    text = str(text).strip()
    text = unicodedata.normalize('NFD', text)
    text = "".join([c for c in text if unicodedata.category(c) != 'Mn'])
    return text.lower()

def load_data():
    """Loads station coordinates and network connections into a Graph."""
    
    # 1. Define absolute paths for CSV files
    coords_path = os.path.join(DATA_DIR, 'stations_coordinates.csv')
    connections_path = os.path.join(DATA_DIR, 'connections.csv')

    # 2. Load coordinates
    coords_df = pd.read_csv(coords_path)
    coords_info = {}
    for _, row in coords_df.iterrows():
        norm_name = normalize_text(row['station'])
        coords_info[norm_name] = {
            'latitude': row['latitude'],
            'longitude': row['longitude'],
            'station': row['station']
        }
    
    # 3. Load connections
    connections_df = pd.read_csv(connections_path)
    
    # 4. Create the NetworkX Graph
    G = nx.Graph()
    for _, row in connections_df.iterrows():
        u = normalize_text(row['origin'])
        v = normalize_text(row['destination'])
        distance = row['distance']
        line = str(row['line'])
        
        if u in coords_info and v in coords_info:
            G.add_edge(u, v, weight=distance, line=line)
        else:
            missing = u if u not in coords_info else v
            print(f"Coordinates not found for: {missing}")
            
    return G, coords_info