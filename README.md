# Metropath

Metropath is a Python-based command-line tool designed to find the most efficient routes within the Mexico City Metro network. Using Dijkstra's algorithm and interactive mapping, it helps users visualize the shortest path between any two stations.

## Features

- **Shortest Path Calculation:** Uses Dijkstra's algorithm via NetworkX to find the quickest route based on real track distance.
- **Interactive Map Generation:** Automatically creates an HTML map using Folium, highlighting the calculated route with official line colors.
- **Internationalization (i18n):** Full support for English and Spanish interfaces, including dynamic unit conversion between Metric (km) and Imperial (miles) systems.
- **Station Normalization:** Smart text processing that handles accents and case sensitivity for easy station searching.
- **Modular Architecture:** Clean separation between data processing and application logic.

## Project Structure

- `src/`: Directory containing the source code.
    - `main.py`: The entry point of the application. Handles user interaction and map rendering.
    - `data_utils.py`: Contains helper functions for data loading and text normalization.
    - `route.html`: The generated map (updated after each search).
- `data/`: Directory containing the database.
    - `stations_coordinates.csv`: Geographic coordinates (latitude/longitude) for each station.
    - `connections.csv`: Network edges and distances between connected stations.
- `requirements.txt`: List of Python dependencies (pandas, networkx, folium).

## How to Use

1. **Clone the Repository:** 
   ```bash
   git clone https://github.com/alexis-corona/metropath.git
   cd metropath
   ```

2. **Set Up a Virtual Environment (Recommended):** 
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Program:**
   Execute the script from the root directory:
   ```bash
   python3 src/main.py
   ```

5. **Find a Route:**
   - Enter the **origin** station name (e.g., "Universidad").
   - Enter the **destination** station name (e.g., "Bellas Artes").

6. **View the Results:**
   - The terminal will display the number of stations, total distance, and the step-by-step route.
   - An interactive map named `route.html` will be generated and **automatically opened** in your default web browser.

7. **Exit:** Type `exit` at any time to close the application.

---
Developed by [Alexis Corona](https://github.com/alexis-corona).