# transcend-sdk

Transport & Logistics API SDK for Python — route optimization, weather, traffic, tolls, fuel stations, POI, vehicles, and drivers.

[![PyPI Version](https://img.shields.io/pypi/v/transcend-sdk)](https://pypi.org/project/transcend-sdk/)
[![Python Version](https://img.shields.io/pypi/pyversions/transcend-sdk)](https://pypi.org/project/transcend-sdk/)
[![License](https://img.shields.io/pypi/l/transcend-sdk)](https://opensource.org/licenses/MIT)
[![Downloads](https://img.shields.io/pypi/dm/transcend-sdk)](https://pypi.org/project/transcend-sdk/)

## Why TRANSCEND?

TRANSCEND is the all-in-one API for transport & logistics in Spain and Southern Africa:
- **Route Planning**: Get optimal routes with toll cost estimates
- **Real-time Weather**: Current conditions, forecasts, and alerts
- **Traffic Intelligence**: Incidents, speed radars, path analysis
- **Toll Costs**: Calculate exact toll expenses per route
- **Fuel Stations**: Find best prices nearby
- **POI Search**: Parking, restaurants, rest areas
- **Vehicle Database**: Brands, models, types
- **Driver Compliance**: Hours tracking, legal limits
- **Fleet Telematics**: Real-time driver positions

## Installation

```bash
pip install transcend-sdk
```

For async support and development tools:

```bash
pip install transcend-sdk[dev]
```

Requires Python 3.10+.

## Quick Start

### Basic Usage

```python
from transcend_sdk import TranscendClient

# Initialize with your API key
client = TranscendClient(
    api_key="YOUR_API_KEY",
    # base_url="https://back.transcend.cargoffer.com/api/v1"  # optional, default
)

# Calculate a route from Madrid to Barcelona
route = client.route.calculate(
    origin_lat=40.4168,     # Madrid
    origin_lon=-3.7038,
    destiny_lat=41.3874,     # Barcelona
    destiny_lon=2.1686,
)

print(f"Distance: {route.distance / 1000:.1f} km")
print(f"Duration: {route.duration / 3600:.1f} hours")
print(f"Polyline: {route.polyline[:50]}...")

# Close the connection when done
client.close()
```

### Using Context Manager

```python
from transcend_sdk import TranscendClient

with TranscendClient(api_key="YOUR_API_KEY") as client:
    # Current weather in Madrid
    weather = client.weather.current(lat=40.42, lon=-3.70)
    print(f"{weather.description}, {weather.temperature}°C")
    
    # Tolls calculation
    tolls = client.tolls.calculate(
        origin={"lat": 40.42, "lon": -3.70},
        destination={"lat": 41.39, "lon": 2.17},
        vehicle_category="truck_axle_2",
    )
    print(f"Total toll cost: {tolls.total_cost} €")
```

### Async Usage

```python
import asyncio
from transcend_sdk import TranscendClient

async def main():
    async with TranscendClient(api_key="YOUR_API_KEY") as client:
        # Concurrent API calls
        weather, tolls = await asyncio.gather(
            client.weather.acurrent(lat=40.42, lon=-3.70),
            client.tolls.acalculate(
                origin={"lat": 40.42, "lon": -3.70},
                destination={"lat": 41.39, "lon": 2.17},
                vehicle_category="car",
            ),
        )
        
        print(f"Weather: {weather.description}")
        print(f"Tolls: {tolls.total_cost} €")

asyncio.run(main())
```

## API Modules

All modules are accessible as properties of the `TranscendClient` instance.

### Route — `client.route`

Route planning and optimization.

| Method | Returns | Description |
|--------|---------|-------------|
| `calculate(origin_lat, origin_lon, destiny_lat, destiny_lon, **kwargs)` | `RouteResponse` | Calculate optimal route |
| `acalculate(...)` | `RouteResponse` | Async version |

**Parameters:**
- `origin_lat`, `origin_lon`: Origin coordinates
- `destiny_lat`, `destiny_lon`: Destination coordinates
- `waypoints` (str): Waypoints encoded as polyline
- `vehicle_type` (str): "car", "truck", "motorcycle"
- `avoid_tolls` (bool): Avoid toll roads
- `date` (str): Departure date (ISO 8601)

```python
route = client.route.calculate(
    origin_lat=40.4168, origin_lon=-3.7038,
    destiny_lat=41.3874, destiny_lon=2.1686,
    avoid_tolls=True,
)
```

### Weather — `client.weather`

Weather data and forecasts.

| Method | Returns | Description |
|--------|---------|-------------|
| `current(lat, lon)` | `WeatherCurrent` | Current conditions |
| `forecast(lat, lon)` | `WeatherForecastResponse` | Hourly forecast |
| `alerts(lat, lon)` | `WeatherAlertsResponse` | Active alerts |
| `route_weather(polyline, datetime)` | `WeatherRouteResponse` | Weather along route |

```python
# Current weather
weather = client.weather.current(lat=40.42, lon=-3.70)
print(f"{weather.temperature}°C, {weather.humidity}% humidity")
print(f"Wind: {weather.wind_speed} km/h {weather.description}")

# Forecast for 24 hours
forecast = client.weather.forecast(lat=40.42, lon=-3.70)
for hour in forecast.hourly[:24]:
    print(f"{hour.datetime}: {hour.temperature}°C")
```

### Traffic — `client.traffic`

Traffic incidents and intelligence.

| Method | Returns | Description |
|--------|---------|-------------|
| `nearby(lat, lon, radius)` | `TrafficNearbyResponse` | Nearby incidents |
| `along_path(polyline)` | `TrafficAlongPathResponse` | Incidents on route |
| `radar_nearby(lat, lon, radius)` | `TrafficRadarResponse` | Speed radars |

```python
incidents = client.traffic.nearby(lat=40.42, lon=-3.70, radius=10)
for incident in incidents.incidents:
    print(f"[{incident.severity}] {incident.type}: {incident.description}")
```

### Tolls — `client.tolls`

Toll cost calculations.

| Method | Returns | Description |
|--------|---------|-------------|
| `calculate(origin, destination, vehicle_category)` | `TollCalculation` | Total toll cost |
| `operators()` | `list[TollOperator]` | Available operators |
| `highways()` | `list[TollHighway]` | Toll highways |

```python
tolls = client.tolls.calculate(
    origin={"lat": 40.42, "lon": -3.70},
    destination={"lat": 41.39, "lon": 2.17},
    vehicle_category="truck_axle_2",
)

print(f"Total: {tolls.total_cost} {tolls.currency}")
for toll in tolls.tolls:
    print(f"  {toll.name}: {toll.price} €")
```

### Stations — `client.stations`

Fuel station search and pricing.

| Method | Returns | Description |
|--------|---------|-------------|
| `nearby(lat, lon, *, radius, fuel_type)` | `StationsNearbyResponse` | Nearby stations |
| `best_prices(fuel_type)` | `BestPricesResponse` | Best prices |
| `province(province)` | `StationsProvinceResponse` | Stations by province |

```python
stations = client.stations.nearby(
    lat=40.42, lon=-3.70,
    radius=5,
    fuel_type="diesel",
)

for s in stations.stations:
    print(f"{s.name}: {s.price} €/L @ {s.address}")
```

### POI — `client.poi`

Points of interest search.

| Method | Returns | Description |
|--------|---------|-------------|
| `nearby(lat, lon, *, type, radius)` | `POISearchResponse` | Nearby POIs |
| `city(city, *, type)` | `POISearchResponse` | POIs by city |

```python
# Find truck stops near highway
pois = client.poi.nearby(
    lat=40.42, lon=-3.70,
    type="rest_area",
    radius=20,
)
```

### Vehicles — `client.vehicles`

Vehicle database.

| Method | Returns | Description |
|--------|---------|-------------|
| `brands()` | `list[VehicleBrand]` | All brands |
| `models(brand_id)` | `list[VehicleModel]` | Models for brand |
| `types()` | `list[VehicleType]` | Vehicle types |

```python
brands = client.vehicles.brands()
for brand in brands[:10]:
    print(f"{brand.id}: {brand.name}")
```

### Drivers — `client.drivers`

Driver telematics and compliance.

| Method | Returns | Description |
|--------|---------|-------------|
| `position(driver_id)` | `DriverPosition` | Current position |
| `daily_limits(driver_id)` | `DriverDailyLimit` | Hours remaining |
| `compliance(driver_id)` | `DriverCompliance` | Legal compliance |

```python
compliance = client.drivers.compliance("drv_123")
print(f"Compliant: {compliance.compliant}")
for violation in compliance.violations:
    print(f"  - {violation}")
```

### Pay — `client.pay`

Billing and subscriptions.

| Method | Returns | Description |
|--------|---------|-------------|
| `pricing_plans()` | `list[PricingPlan]` | Available plans |
| `create_checkout_session(plan_id, *, success_url, cancel_url)` | `CheckoutSessionResponse` | Checkout link |

```python
plans = client.pay.pricing_plans()
for plan in plans:
    print(f"{plan.name}: {plan.price}/{plan.interval}")
```

## Response Models

All response types are exposed at package level:

```python
from transcend_sdk import (
    # Route
    RouteResponse,
    
    # Weather
    WeatherCurrent,
    WeatherForecastResponse,
    WeatherForecastHour,
    WeatherAlert,
    
    # Traffic
    TrafficIncident,
    TrafficRadarItem,
    
    # Tolls
    TollCalculation,
    TollLocation,
    TollOperator,
    TollHighway,
    
    # Stations
    FuelStation,
    BestPrice,
    
    # POI
    POI,
    
    # Vehicles
    VehicleBrand,
    VehicleModel,
    VehicleType,
    
    # Drivers
    DriverPosition,
    DriverDailyLimit,
    DriverCompliance,
    
    # Pay
    PricingPlan,
    CheckoutSessionResponse,
)
```

Each model includes:
- Typed attributes for the response data
- `raw`: Original JSON response for flexibility

```python
route = client.route.calculate(...)
print(route.distance)           # 523000 (typed)
print(route.raw["distance"])   # 523000 (raw)
```

## Configuration

### Environment Variables

```bash
export TRANSCEND_API_KEY="your_api_key_here"
export TRANSCEND_BASE_URL="https://back.transcend.cargoffer.com/api/v1"
```

Then initialize without arguments:

```python
from transcend_sdk import TranscendClient
client = TranscendClient()  # Reads from env
```

### Custom Base URL

```python
client = TranscendClient(
    api_key="KEY",
    base_url="https://staging.example.com/api/v1",
)
```

## Error Handling

```python
from transcend_sdk import TranscendClient
from httpx import HTTPStatusError

client = TranscendClient(api_key="KEY")

try:
    route = client.route.calculate(...)
except HTTPStatusError as e:
    print(f"API error: {e.response.status_code}")
    print(e.response.json())
finally:
    client.close()
```

## Development

Clone and install locally:

```bash
git clone https://github.com/cargoffer/transcend-sdk.git
cd transcend-sdk
pip install -e ".[dev]"
```

Run tests:

```bash
pytest
```

Lint:

```bash
ruff check src/
```

Format:

```bash
ruff format src/
```

## Resources

- **Documentation**: https://docs.transcend.cargoffer.com
- **API Reference**: https://api.transcend.cargoffer.com
- **Support**: https://github.com/cargoffer/transcend-sdk/issues
- **PyPI**: https://pypi.org/project/transcend-sdk/

## License

MIT License - see [LICENSE](LICENSE) for details.

## Related

- [transcend-mcp-server](https://github.com/cargoffer/transcend-mcp-server) - Model Context Protocol server
- [TRANSCEND Website](https://transcend.cargoffer.com) - Full platform