# Data Sources and Provenance

| Source | Status | Coverage | Update | Data type | Credentials |
|---|---|---|---|---|---|
| AquaPulse neighborhood dataset | Available demo | Five sample neighborhoods | Static | Simulated | None |
| Open-Meteo Weather API | Live external request | Coordinate-level | Current forecast/model | Forecast/model estimate | None currently |
| Open-Meteo Air Quality API | Live external request | Coordinate-level | Hourly/model | Environmental estimate | None currently |
| OpenStreetMap Nominatim | Reverse-geocoding request | Coordinate-level | On request | Contextual location name | No key; usage policy applies |
| Municipal supply records | Not connected | Local utility | Unknown | Must be measured | Municipal integration |
| India-WRIS | Not connected | India | Source dependent | Historical/official where authorized | Integration or download access may apply |
| CGWB groundwater | Not connected | India monitoring network | Periodic | Official measured data | Source/download terms apply |

No display should infer water availability or groundwater from GPS coordinates, weather, or AQI. When verified local data is unavailable, the UI states that it is unavailable.
