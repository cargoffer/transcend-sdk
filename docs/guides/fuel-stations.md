# Find Fuel Stations

Discover nearby gas stations with best prices.

## Quick Example

```python
from transcend_sdk import TranscendClient

client = TranscendClient(api_key="YOUR_KEY")

# Find diesel stations within 5km
stations = client.stations.nearby(
    lat=40.42, lon=-3.70,
    radius=5,
    fuel_type="diesel",
)

for s in stations.stations[:5]:
    print(f"{s.name}: {s.price}€/L ({s.brand})")

client.close()
```

## Output

```
Repsol: 1.52€/L (Repsol)
CEPSA: 1.48€/L (CEPSA)
Galp: 1.49€/L (Galp)
```

## Find Best Prices

```python
# Cheapest diesel in area
prices = client.stations.best_prices(fuel_type="diesel")

for price in prices.prices:
    print(f"{price.price}€/L at {price.station.name}")
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| lat | float | Yes | Latitude |
| lon | float | Yes | Longitude |
| radius | int | No | km (default: 5) |
| fuel_type | str | No | diesel, gasoline, electric |

## Fuel Types

| Type | Description |
|----------|-------------|
| `diesel` | Diesel |
| `gasoline_95` | 95-octane |
| `gasolina_98` | 98-octane |
| `electric` | EV charging |

## Sort by Price

```python
stations = client.stations.nearby(...)
# Sort by price
sorted_stations = sorted(stations.stations, key=lambda x: x.price or float('inf'))
```