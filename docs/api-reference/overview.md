# API Reference Overview

All modules are properties of the `TranscendClient` class.

## Initialization

```python
from transcend_sdk import TranscendClient

# With API key
client = TranscendClient(api_key="KEY")

# From environment
client = TranscendClient()

# Custom base URL
client = TranscendClient(api_key="KEY", base_url="https://custom.api.com/v1")
```

## Client Methods

| Method | Description |
|--------|-------------|
| `close()` | Close HTTP connection |
| `.__enter__()` | Context manager entry |
| `.__exit__()` | Context manager exit |

## Modules

### route
```python
client.route.calculate(origin_lat, origin_lon, destiny_lat, destiny_lon, **kwargs)
```

### weather
```python
client.weather.current(lat, lon)
client.weather.forecast(lat, lon)
client.weather.alerts(lat, lon)
client.weather.route_weather(polyline, datetime)
```

### traffic
```python
client.traffic.nearby(lat, lon, radius)
client.traffic.along_path(polyline)
client.traffic.radar_nearby(lat, lon, radius)
```

### tolls
```python
client.tolls.calculate(origin, destination, vehicle_category)
client.tolls.operators()
client.tolls.highways()
```

### stations
```python
client.stations.nearby(lat, lon, radius, fuel_type)
client.stations.best_prices(fuel_type)
client.stations.province(province)
```

### poi
```python
client.poi.nearby(lat, lon, type, radius)
client.poi.city(city, type)
```

### vehicles
```python
client.vehicles.brands()
client.vehicles.models(brand_id)
client.vehicles.types()
```

### drivers
```python
client.drivers.position(driver_id)
client.drivers.daily_limits(driver_id)
client.drivers.compliance(driver_id)
```

### pay
```python
client.pay.pricing_plans()
client.pay.create_checkout_session(plan_id, success_url, cancel_url)
```

## Error Handling

```python
from httpx import HTTPStatusError

try:
    route = client.route.calculate(...)
except HTTPStatusError as e:
    print(f"Error: {e.response.status_code}")
    print(e.response.json())
finally:
    client.close()
```