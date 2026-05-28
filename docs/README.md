# TRANSCEND SDK Documentation

Welcome to the TRANSCEND SDK documentation.

## Quick Links

### Getting Started
- [Quick Start Guide](getting-started/quick-start) - Make your first API call
- [Installation](getting-started/installation) - Install the SDK

### Guides
- [Weather Along Route](guides/weather-along-route) - Check weather on your route
- [Calculate Tolls](guides/calculate-tolls) - Estimate toll costs
- [Fuel Stations](guides/fuel-stations) - Find gas stations nearby
- [Driver Compliance](guides/driver-compliance) - Monitor driver hours

### API Reference
- [Overview](api-reference/overview) - All modules and methods

## Code Samples

### Route + Weather

```python
from transcend_sdk import TranscendClient

client = TranscendClient(api_key="KEY")

# Get route
route = client.route.calculate(
    origin_lat=40.42, origin_lon=-3.70,
    destiny_lat=41.39, destiny_lon=2.17,
)

# Weather along route
weather = client.weather.route_weather(route.polyline)

print(f"Distance: {route.distance/1000}km")
print(f"Toll: {tolls.total_cost}€")
```

## Need Help?

- [Open an Issue](https://github.com/cargoffer/transcend-sdk/issues)
- [Discord Community](https://discord.gg/cargoffer)