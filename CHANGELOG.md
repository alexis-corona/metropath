# Changelog

## [1.0.0] - 2026-04-02
### Added
- **Shortest Path Engine:** Implementation of Dijkstra's algorithm via NetworkX to calculate the most efficient routes based on real track distances.
- **Interactive Mapping:** Dynamic HTML map generation using Folium, featuring official line colors and geographic coordinates.
- **Station Normalization:** Smart text processing to handle accents, case sensitivity, and common input variations for a seamless search experience.
- **Automated Workflow:** Script automatically opens the generated `route.html` in the default web browser after each calculation.
- **Modular Architecture:** Clean separation of concerns between data utilities, pathfinding logic, and the main CLI interface.
- **Geographic Database:** Integrated datasets for Mexico City Metro stations, including coordinates and inter-station distances.