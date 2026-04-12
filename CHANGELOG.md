# Changelog

## [1.1.1] - 2026-04-11

### Fixed
- **Version Consistency:** Synchronized version metadata across all Python file headers to match the current release.
- **Documentation Cleanup:** Removed redundant status labels and updated internal comments for better readability.

## [1.1.0] - 2026-04-04
### Added
- **Internationalization (i18n):** Full support for English and Spanish interfaces, allowing users to interact with the tool in their preferred language.
- **Dynamic Unit Conversion:** Implementation of a toggle between Metric (km) and Imperial (mi) systems based on language selection.
- **Bilingual Dictionary:** New translation layer for prompts, error messages, and route summaries.

### Changed
- **Enhanced Documentation:** Updated README and internal code comments to reflect the new bilingual capabilities and project structure.
- **Improved UI Prompts:** Refined terminal messages for better clarity during station input and error handling.

## [1.0.0] - 2026-04-02
### Added
- **Shortest Path Engine:** Implementation of Dijkstra's algorithm via NetworkX to calculate the most efficient routes based on real track distances.
- **Interactive Mapping:** Dynamic HTML map generation using Folium, featuring official line colors and geographic coordinates.
- **Station Normalization:** Smart text processing to handle accents, case sensitivity, and common input variations for a seamless search experience.
- **Automated Workflow:** Script automatically opens the generated `route.html` in the default web browser after each calculation.
- **Modular Architecture:** Clean separation of concerns between data utilities, pathfinding logic, and the main CLI interface.
- **Geographic Database:** Integrated datasets for Mexico City Metro stations, including coordinates and inter-station distances.