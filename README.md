# Aircraft Range Map

Live site: https://aircraft-range.pages.dev/

A single-file web tool (`index.html`) that shows, on an OpenStreetMap map, how far an aircraft can fly from any airport, and helps prepare a flight: distance, flight time, feasibility with the chosen payload and reserve, runway estimate, and a one-click link to plan the flight on SimBrief.

- 82 aircraft types, by type so it works with any add-on of the same type: 62 airliners (Airbus, Boeing, Embraer, Bombardier, ATR, De Havilland, McDonnell Douglas, COMAC, Fokker, including freighters and the A350-900ULR) and 20 business jets (Phenom, Citation, Challenger, Global, Falcon, Learjet, Gulfstream, PC-24, HondaJet, Vision Jet).
- Weights (OEW, MZFW, MTOW, max fuel) come from the SimBrief base profiles; range uses a Breguet formula calibrated on the manufacturer's typical range. It is a model, not a real-world or in-sim measurement.
- Great-circle range circle, "how far in X minutes" ring, random flight by duration, routes colour-coded by flight time, shareable links.
- Interface in 13 languages (English default, browser language detected): English, Français, Deutsch, Español, Italiano, Português, Nederlands, Polski, Türkçe, Русский, 中文, 日本語, 한국어.

## Contributing

Suggestions, fixes, new aircraft types and translation corrections are welcome: open an issue or a pull request.

- Everything lives in `index.html` (no build step). Aircraft are in `FLEET_RAW` (id, maker, name, SimBrief code, typical range, Mach, typical pax, OEW, MZFW, MTOW, max fuel, unit, verified flag) and `RWY_REF`.
- UI texts are in the `I18N` object near the top of the script; add a key to `en` first, then to the other languages (missing keys fall back to English).
- The file to deploy must stay named `index.html`.

## Disclaimer and credits

Unofficial fan-made tool for flight simulation only, not for real-world navigation, and not affiliated with Microsoft, Asobo or Navigraph.

Data: map © OpenStreetMap contributors · airports: OurAirports (public domain) · routes: OpenFlights (ODbL, old data, indicative) · flight plans: SimBrief.
