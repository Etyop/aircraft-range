# Aircraft Range Map (MSFS 2024)

Live site: https://aircraft-range.pages.dev/

A single-file web tool (`index.html`) that shows, on an OpenStreetMap map, how far an aircraft can fly from any airport, and helps prepare a flight: distance, flight time, feasibility with the chosen payload and reserve, runway estimate, and a one-click link to plan the flight on SimBrief.

- 44 airliner types (Airbus, Boeing, Embraer, Bombardier, ATR, De Havilland, McDonnell Douglas), valid for every add-on of the same type (PMDG, Fenix, iniBuilds, FlyByWire, Toliss, X-Plane…).
- Weights (OEW, MZFW, MTOW, max fuel) come from the SimBrief base profiles; range uses a Breguet formula calibrated on the manufacturer's typical range. It is a model, not a measurement from the sim.
- Great-circle range circle, "how far in X minutes" ring, random flight by duration, routes colour-coded by flight time, shareable links.
- Interface in 13 languages (English default, browser language detected): English, Français, Deutsch, Español, Italiano, Português, Nederlands, Polski, Türkçe, Русский, 中文, 日本語, 한국어.

Unofficial fan-made tool for flight simulation only, not for real-world navigation, and not affiliated with Microsoft, Asobo or Navigraph.

Data: map © OpenStreetMap contributors · airports: OurAirports (public domain) · routes: OpenFlights (ODbL, old data, indicative) · flight plans: SimBrief.

The file to deploy must stay named `index.html`.
