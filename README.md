# transcend-sdk

Python SDK for the **TRANSCEND** API — route planning, weather, traffic, tolls, fuel stations, POI, vehicles, and drivers.

## Installation

```bash
pip install transcend-sdk
```

Requires Python 3.10+.

## Quick Start

```python
from transcend_sdk import TranscendClient

client = TranscendClient(api_key="YOUR_API_KEY")

# Calculate a route
route = client.route.calculate(
    origin_lat=40.4168, origin_lon=-3.7038,
    destiny_lat=41.3874, destiny_lon=2.1686,
)
print(f"Distance: {route.distance} m, Duration: {route.duration} s")

# Current weather
weather = client.weather.current(lat=40.42, lon=-3.70)
print(f"{weather.description}, {weather.temperature}°C")

# Nearby fuel stations
stations = client.stations.nearby(lat=40.42, lon=-3.70, radius=5)
for s in stations.stations:
    print(f"{s.name} — {s.price} €/L")

client.close()
```

### Context Manager

```python
with TranscendClient(api_key="KEY") as client:
    brands = client.vehicles.brands()
    for b in brands:
        print(b.name)
```

### Async Usage

```python
import asyncio
from transcend_sdk import TranscendClient

async def main():
    async with TranscendClient(api_key="KEY") as client:
        weather = await client.weather.acurrent(lat=40.42, lon=-3.70)
        print(weather.description)

asyncio.run(main())
```

---

## API Reference

All methods have a sync version and an async version (prefixed with `a`).

### Route — `client.route`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `calculate(origin_lat, origin_lon, destiny_lat, destiny_lon, *, waypoints, vehicle_type, avoid_tolls, date)` | `GET /route/` | Calculate a route |
| `acalculate(...)` | `GET /route/` | Calculate a route (async) |

```bash
# curl equivalent
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/route/?origin_lat=40.42&origin_lon=-3.70&destiny_lat=41.39&destiny_lon=2.17"
```

### Weather — `client.weather`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `current(lat, lon)` | `GET /weather/current` | Current weather |
| `forecast(lat, lon)` | `GET /weather/forecast` | Hourly forecast |
| `alerts(lat, lon)` | `GET /weather/alerts/current` | Active weather alerts |
| `route_weather(polyline, datetime)` | `POST /weather/route` | Weather along a route |
| `acurrent`, `aforecast`, `aalerts`, `aroute_weather` | (async) | Async versions |

```bash
# curl — current weather
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/weather/current?lat=40.42&lon=-3.70"

# curl — route weather
curl -X POST -H "Authorization: Bearer YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"polyline":"_p~iF~ps|U_ulLnnqC_mqNvxq`@"}' \
  "https://back.transcend.cargoffer.com/api/v1/weather/route"
```

### Traffic — `client.traffic`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `nearby(lat, lon, radius)` | `GET /traffic/nearby` | Nearby traffic incidents |
| `along_path(polyline)` | `POST /traffic/getAlongPath` | Incidents along a path |
| `radar_nearby(lat, lon, radius)` | `GET /traffic/radar/nearby` | Nearby speed radars |
| `anearby`, `aalong_path`, `aradar_nearby` | (async) | Async versions |

```bash
# curl — nearby traffic
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/traffic/nearby?lat=40.42&lon=-3.70&radius=10"

# curl — along path
curl -X POST -H "Authorization: Bearer YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"polyline":"_p~iF~ps|U_ulLnnqC"}' \
  "https://back.transcend.cargoffer.com/api/v1/traffic/getAlongPath"
```

### Tolls — `client.tolls`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `calculate(origin, destination, vehicle_category)` | `POST /tolls/calculate` | Calculate toll costs |
| `operators()` | `GET /tolls/operators` | List toll operators |
| `highways()` | `GET /tolls/highways` | List tolled highways |
| `acalculate`, `aoperators`, `ahighways` | (async) | Async versions |

```bash
# curl — calculate tolls
curl -X POST -H "Authorization: Bearer YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"origin":{"lat":40.42,"lon":-3.70},"destination":{"lat":41.39,"lon":2.17},"vehicle_category":"car"}' \
  "https://back.transcend.cargoffer.com/api/v1/tolls/calculate"
```

### Stations — `client.stations`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `nearby(lat, lon, *, radius, fuel_type)` | `GET /stations/nearby` | Nearby fuel stations |
| `best_prices(fuel_type)` | `GET /stations/best-prices` | Best fuel prices |
| `province(province)` | `GET /stations/province` | Stations by province |
| `anearby`, `abest_prices`, `aprovince` | (async) | Async versions |

```bash
# curl — nearby stations
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/stations/nearby?lat=40.42&lon=-3.70&radius=5&fuel_type=diesel"

# curl — best prices
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/stations/best-prices?fuel_type=diesel"
```

### POI — `client.poi`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `nearby(lat, lon, *, type, radius)` | `GET /poi/search/nearby` | Search POIs nearby |
| `city(city, *, type)` | `GET /poi/search/city` | Search POIs by city |
| `anearby`, `acity` | (async) | Async versions |

```bash
# curl — POI nearby
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/poi/search/nearby?lat=40.42&lon=-3.70&type=restaurant&radius=2"

# curl — POI city
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/poi/search/city?city=Madrid&type=parking"
```

### Vehicles — `client.vehicles`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `brands()` | `GET /vehicles/brands` | List vehicle brands |
| `models(brand_id)` | `GET /vehicles/models/:brandId` | List models for a brand |
| `types()` | `GET /vehicles/types` | List vehicle types |
| `abrands`, `amodels`, `atypes` | (async) | Async versions |

```bash
# curl — brands
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/vehicles/brands"

# curl — models for brand
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/vehicles/models/brand123"
```

### Drivers — `client.drivers`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `position(driver_id)` | `GET /drivers/:id/position` | Driver's current position |
| `daily_limits(driver_id)` | `GET /drivers/:id/daily-limits` | Daily driving limits |
| `compliance(driver_id)` | `GET /drivers/:id/compliance` | Driver compliance status |
| `aposition`, `adaily_limits`, `acompliance` | (async) | Async versions |

```bash
# curl — driver position
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/drivers/drv_123/position"

# curl — daily limits
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/drivers/drv_123/daily-limits"
```

### Pay — `client.pay`

| Method | Endpoint | Description |
|--------|----------|-------------|
| `pricing_plans()` | `GET /pay/pricing-plans` | List available plans |
| `create_checkout_session(plan_id, *, success_url, cancel_url)` | `POST /pay/create-checkout-session` | Start a checkout |
| `apricing_plans`, `acreate_checkout_session` | (async) | Async versions |

```bash
# curl — pricing plans
curl -H "Authorization: Bearer YOUR_KEY" \
  "https://back.transcend.cargoffer.com/api/v1/pay/pricing-plans"

# curl — checkout session
curl -X POST -H "Authorization: Bearer YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"plan_id":"plan_pro","success_url":"https://example.com/success","cancel_url":"https://example.com/cancel"}' \
  "https://back.transcend.cargoffer.com/api/v1/pay/create-checkout-session"
```

---

## Models

All response dataclasses are importable from the top-level package:

```python
from transcend_sdk import (
    RouteResponse,
    WeatherCurrent,
    WeatherForecastResponse,
    WeatherAlertsResponse,
    WeatherRouteResponse,
    TrafficNearbyResponse,
    TrafficIncident,
    TrafficRadarItem,
    TollCalculation,
    TollOperator,
    TollHighway,
    FuelStation,
    BestPricesResponse,
    POI,
    POISearchResponse,
    VehicleBrand,
    VehicleModel,
    VehicleType,
    DriverPosition,
    DriverDailyLimit,
    DriverCompliance,
    PricingPlan,
    CheckoutSessionResponse,
)
```

Every response model includes a `raw` field with the original JSON payload.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT
