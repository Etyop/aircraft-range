# Aircraft Range Map

Live site: https://aircraft-range.pages.dev/

A single-file web tool (`index.html`) that shows, on an OpenStreetMap map, how far an aircraft can fly from any airport, and helps prepare a flight: distance, flight time, feasibility with the chosen payload and reserve, runway estimate, and a one-click link to plan the flight on SimBrief.

- 95 aircraft types, by type so it works with any add-on of the same type: 62 airliners (Airbus, Boeing, Embraer, Bombardier, ATR, De Havilland, McDonnell Douglas, COMAC, Fokker, including freighters and the A350-900ULR), 20 business jets (Phenom, Citation, Challenger, Global, Falcon, Learjet, Gulfstream, PC-24, HondaJet, Vision Jet) and 13 general-aviation aircraft (Cessna 172/182/208, Piper PA-24 Comanche, Piper J-3 Cub and PA-18 Super Cub, CubCrafters XCub and NXCub, Cirrus SR22, Diamond DA62, Beechcraft Baron 58, TBM 900, Pilatus PC-12). The Cubs have no SimBrief profile, so their figures are approximate manufacturer values and the "Plan on SimBrief" button is disabled for them.
- Weights (OEW, MZFW, MTOW, max fuel) come from the SimBrief base profiles; range uses a Breguet formula calibrated on the manufacturer's typical range. It is a model, not a real-world or in-sim measurement.
- Great-circle range circle, "how far in X minutes" ring, random flight by duration, routes colour-coded by flight time, shareable links.
- Multi-leg trips: points A, B, C, D… ("Add stop", click an airport on the map to fill the selected line), and a "Plan legs" button that adds stops automatically so every leg stays within the aircraft's range or your maximum duration. You can enter a list of preferred ICAO codes (for example airports where you have custom scenery): the planner favours them when they are near the route and falls back to other airports otherwise.
- General-aviation mode (VFR): when a light aircraft is selected, ~38,000 more aerodromes and airstrips from OurAirports are loaded on demand (`aerodromes.json`), with runway length and paved/unpaved information, and ideas for nearby aerodromes. Wind and VFR reserve in minutes are not modelled.
- Interface in 13 languages (English default, browser language detected): English, Français, Deutsch, Español, Italiano, Português, Nederlands, Polski, Türkçe, Русский, 中文, 日本語, 한국어.

## Contributing

Suggestions, fixes, new aircraft types and translation corrections are welcome: open an issue or a pull request.

- Everything lives in `index.html` (no build step). Aircraft are in `FLEET_RAW` (id, maker, name, SimBrief code, typical range, Mach, typical pax, OEW, MZFW, MTOW, max fuel, unit, verified flag, and for light aircraft the cruise speed in knots) and `RWY_REF`.
- `aerodromes.json` (general-aviation aerodromes) is generated from OurAirports data with `tools/build_aerodromes.py`.
- UI texts are in the `I18N` object near the top of the script; add a key to `en` first, then to the other languages (missing keys fall back to English).
- The file to deploy must stay named `index.html`.

## Disclaimer and credits

Unofficial fan-made tool for flight simulation only, not for real-world navigation, and not affiliated with Microsoft, Asobo or Navigraph.

Data: map © OpenStreetMap contributors · airports: OurAirports (public domain) · routes: OpenFlights (ODbL, old data, indicative) · flight plans: SimBrief.
